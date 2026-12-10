import SwiftUI
import Combine
import UniformTypeIdentifiers
import AVFoundation
import ImageIO

/// Which Apple II output mode(s) to include on the exported disk.
/// Six combinations: TEXT 40 / 80 / both, and color LORES 40 / DLORES 80 /
/// both. Each frame in TEXT mode is 1 KB (40-col) or 2 KB (80-col) of
/// screen-page-1 bytes; each LORES frame is the same size (LORES reuses
/// text page 1).
enum VideoColMode: String, CaseIterable, Identifiable {
    case col40     = "40-col TEXT"
    case col80     = "80-col TEXT"
    case both      = "Both TEXT (40 + 80)"
    case lores40   = "40-col LORES (color)"
    case dlores80  = "80-col DLORES (color)"
    case bothLores = "Both LORES (40 + 80)"

    var id: String { rawValue }

    var includes40:        Bool { self == .col40     || self == .both }
    var includes80:        Bool { self == .col80     || self == .both }
    var includesLores40:   Bool { self == .lores40   || self == .bothLores }
    var includesDlores80:  Bool { self == .dlores80  || self == .bothLores }

    /// True if any LORES variant is active (used to swap the preview
    /// canvas and hide the character-ramp UI).
    var isLores: Bool { includesLores40 || includesDlores80 }

    /// Total bytes-per-frame against the disk-capacity calculation.
    /// LORES uses the same 1 KB / 2 KB sizes as TEXT (same memory page).
    var bytesPerFrame: Int {
        var total = 0
        if includes40        { total += 1024 }
        if includes80        { total += 2048 }
        if includesLores40   { total += 1024 }
        if includesDlores80  { total += 2048 }
        return total
    }
}

/// Drives the video-converter window: video loading, frame extraction,
/// per-frame ASCII conversion, preview scrubbing, and disk export.
@MainActor
final class VideoConverterViewModel: ObservableObject {

    // MARK: - Inputs

    @Published var videoURL:        URL?
    @Published var videoName:       String  = ""
    @Published var videoDuration:   Double  = 0      // seconds

    @Published var targetFPS:       Double  = 4      // 1, 2, 4, 6, 8
    @Published var diskFormat:      DiskImageFormat = .po140
    @Published var colMode:         VideoColMode    = .both

    @Published var settings:        ConversionSettings = {
        var s = ConversionSettings()
        s.platform = .appleII40
        return s
    }()
    @Published var useCustomRamp:   Bool    = false
    @Published var customRampText:  String  = " .:-=+*#%@"

    @Published var previewFrameIndex: Int = 0
    @Published var previewUses80:    Bool = false    // toggle between 40/80 preview
    @Published var isPlaying:        Bool = false    // in-app preview playback

    // MARK: - Outputs / state

    /// Extracted source frames, JPEG-encoded (see `FrameStore`) — about
    /// 30× smaller than keeping decoded images. Kept so setting changes
    /// can re-convert without re-reading the movie.
    @Published var rawFrames:       [Data]             = []
    @Published var frames40:        [ASCIIResult]      = []  // text 40-col
    @Published var frames80:        [ASCIIResult]      = []  // text 80-col
    @Published var framesLo:        [LoresFrameResult] = []  // LORES 40
    @Published var framesDl:        [LoresFrameResult] = []  // DLORES 80

    @Published var isExtracting:    Bool   = false
    @Published var isConverting:    Bool   = false
    @Published var isExporting:     Bool   = false
    @Published var progress:        Double = 0     // 0–1
    @Published var statusMessage:   String = ""
    @Published var errorMessage:    String?

    /// True if the last extraction stopped at the disk capacity in force
    /// at the time rather than at the end of the movie.
    @Published private(set) var extractionHitDiskLimit = false

    // MARK: - Computed

    /// True when the last extraction was cut off by the disk capacity and
    /// the selected disk + mode now hold more (e.g. after switching to a
    /// bigger disk) — the user can Re-extract to fill the disk.
    var canExtractMore: Bool {
        extractionHitDiskLimit && !rawFrames.isEmpty && rawFrames.count < maxFrames
    }

    /// True while any background job owns the frame buffers. New loads,
    /// re-extracts and exports are refused until it clears.
    var isBusy: Bool { isExtracting || isConverting || isExporting }

    /// Frames the chosen disk format can hold for the selected mode(s).
    var maxFrames: Int {
        VideoDiskExporter.maxFrames(format: diskFormat,
                                    has40: colMode.includes40,
                                    has80: colMode.includes80,
                                    hasLo: colMode.includesLores40,
                                    hasDl: colMode.includesDlores80)
    }

    /// Frames we'll actually export (whichever is smaller).
    var frameCount: Int {
        min(rawFrames.count, maxFrames)
    }

    /// Estimated playback duration in seconds.
    var estimatedDuration: Double {
        guard targetFPS > 0 else { return 0 }
        return Double(frameCount) / targetFPS
    }

    /// Frames-by-bytes approximation for the disk-usage readout.
    var diskUsageBytes: Int {
        frameCount * colMode.bytesPerFrame
    }

    var effectiveRamp: CharacterRamp {
        if useCustomRamp {
            let chars = Array(customRampText).filter { !$0.isNewline }
            return CharacterRamp(id: "custom", displayName: "Custom",
                                 characters: chars.isEmpty ? [" "] : chars)
        }
        return settings.ramp
    }

    /// Discriminated result of `previewFrame` — either a text grid or a
    /// LORES color grid, depending on which output mode is active.
    enum PreviewFrame {
        case text(ASCIIResult)
        case lores(LoresFrameResult)
    }

    /// Frame to render in the preview pane. Picks text or LORES based
    /// on `colMode`; within that, the 40 ↔ 80 toggle (`previewUses80`)
    /// picks which sub-mode to show.
    var previewFrame: PreviewFrame? {
        if colMode.isLores {
            let list = previewUses80 ? framesDl : framesLo
            guard !list.isEmpty else { return nil }
            let idx = min(max(0, previewFrameIndex), list.count - 1)
            return .lores(list[idx])
        } else {
            let list = previewUses80 ? frames80 : frames40
            guard !list.isEmpty else { return nil }
            let idx = min(max(0, previewFrameIndex), list.count - 1)
            return .text(list[idx])
        }
    }

    /// The settings to pass to ASCIICanvas — same as `settings` but
    /// platform reflects the preview toggle so the canvas uses the
    /// right font / cell math for whatever it's drawing.
    var previewSettings: ConversionSettings {
        var s = settings
        s.platform = previewUses80 ? .appleII80 : .appleII40
        return s
    }

    // MARK: - Reactive plumbing

    private var cancellables = Set<AnyCancellable>()
    private var reconvertTask: Task<Void, Never>?
    /// Bumped for every re-convert; a pass only publishes results if it
    /// is still the latest one.
    private var reconvertGeneration = 0
    private var processingTask: Task<Void, Never>?
    private var playbackTask: Task<Void, Never>?
    /// Set when settings change while frames are still being extracted;
    /// the finished frames are re-converted once extraction ends.
    private var reconvertPending = false

    init() {
        // Debounced re-convert on any settings change once frames are loaded.
        $settings
            .debounce(for: .milliseconds(150), scheduler: RunLoop.main)
            .dropFirst()
            .sink { [weak self] _ in self?.reconvertExistingFrames() }
            .store(in: &cancellables)

        $useCustomRamp
            .dropFirst()
            .sink { [weak self] _ in self?.reconvertExistingFrames() }
            .store(in: &cancellables)

        $customRampText
            .debounce(for: .milliseconds(300), scheduler: RunLoop.main)
            .dropFirst()
            .sink { [weak self] _ in
                guard let self else { return }
                if self.useCustomRamp { self.reconvertExistingFrames() }
            }
            .store(in: &cancellables)

        $colMode
            .dropFirst()
            .sink { [weak self] mode in
                guard let self else { return }
                // Snap the preview 40/80 toggle to whichever side is on
                // disk for this mode — works for both TEXT and LORES.
                let has40Side = mode.includes40 || mode.includesLores40
                let has80Side = mode.includes80 || mode.includesDlores80
                if !has80Side { self.previewUses80 = false }
                if !has40Side { self.previewUses80 = true  }
                // **Pass the new mode explicitly.** `@Published` publishes
                // in willSet, so inside this sink `self.colMode` is still
                // the OLD value. Reading it inside reconvert would produce
                // frames for the wrong mode and leave the new one empty.
                self.reconvertExistingFrames(overrideMode: mode)
            }
            .store(in: &cancellables)
    }

    // MARK: - Video loading

    /// Show the open panel and load the chosen file. Restricted to MP4
    /// and MOV containers — everything else (MKV, WebM, FLV, etc.) is
    /// greyed out, since AVFoundation on macOS can't reliably decode
    /// those without third-party codecs.
    func openVideoFilePicker() {
        guard !isBusy else { return }
        let panel = NSOpenPanel()
        panel.allowedContentTypes     = [.mpeg4Movie, .quickTimeMovie]
        panel.allowsMultipleSelection = false
        panel.canChooseDirectories    = false
        panel.message                 = "Choose an MP4 or MOV file."
        panel.begin { [weak self] response in
            guard response == .OK, let url = panel.url else { return }
            Task { @MainActor in await self?.loadVideo(from: url) }
        }
    }

    /// Drop-handler version: accept the first .fileURL provider.
    func loadDroppedProviders(_ providers: [NSItemProvider]) {
        guard !isBusy, let p = providers.first else { return }
        if p.hasItemConformingToTypeIdentifier(UTType.fileURL.identifier) {
            p.loadItem(forTypeIdentifier: UTType.fileURL.identifier) { [weak self] item, _ in
                let url: URL? = {
                    if let u = item as? URL { return u }
                    if let d = item as? Data { return URL(dataRepresentation: d, relativeTo: nil) }
                    if let s = item as? String { return URL(string: s) }
                    return nil
                }()
                guard let url else { return }
                Task { @MainActor in await self?.loadVideo(from: url) }
            }
        }
    }

    func loadVideo(from url: URL) async {
        guard !isBusy else { return }
        AppDebugLog.shared.clear()
        videoURL  = url
        videoName = url.deletingPathExtension().lastPathComponent

        do {
            videoDuration = try await VideoFrameExtractor.duration(of: url)
            statusMessage = "Loaded: \(videoName) — \(formatDuration(videoDuration))"
            rawFrames     = []
            frames40      = []
            frames80      = []
            framesLo      = []
            framesDl      = []
            extractionHitDiskLimit = false
            previewFrameIndex = 0
            // Kick off extraction + conversion automatically.
            startProcessing()
        } catch {
            errorMessage = "Could not load video: \(error.localizedDescription)"
        }
    }

    // MARK: - Processing pipeline

    /// Start (or restart) frame extraction in a task the Stop button and
    /// window close can cancel.
    func startProcessing() {
        guard videoURL != nil, !isBusy else { return }
        processingTask = Task { [weak self] in
            await self?.processFrames()
        }
    }

    /// Stop a running extraction (frames extracted so far are kept) and
    /// any re-conversion. Called by the Stop button and on window close.
    func cancelProcessing() {
        processingTask?.cancel()
        if reconvertTask != nil, !isExtracting {
            reconvertTask?.cancel()
            reconvertTask = nil
            reconvertGeneration += 1
            if isConverting {
                isConverting  = false
                statusMessage = "Stopped · settings not applied to every frame"
            }
        }
    }

    /// Stream frames from the loaded video and convert each one as it
    /// arrives. Each source frame is stored JPEG-encoded in `rawFrames`
    /// (for later re-conversion) and converted from that same decoded
    /// copy, so re-converting with unchanged settings gives identical
    /// results.
    ///
    /// Extraction stops at the selected disk's capacity for the selected
    /// mode(s): frames past it would never be exported. If the user later
    /// picks a bigger disk, Disk Info offers Re-extract (`canExtractMore`).
    private func processFrames() async {
        guard let url = videoURL, !isExtracting, !isConverting, !isExporting else { return }

        // Stop any preview playback before we wipe the frame arrays.
        stopPlayback()
        reconvertTask?.cancel()
        reconvertPending = false

        isExtracting  = true
        isConverting  = true
        progress      = 0
        statusMessage = "Extracting frames…"

        let fps      = targetFPS
        let ramp     = effectiveRamp
        var s40      = settings; s40.platform = .appleII40
        var s80      = settings; s80.platform = .appleII80
        let want40   = colMode.includes40
        let want80   = colMode.includes80
        let wantLo   = colMode.includesLores40
        let wantDl   = colMode.includesDlores80
        let snapshot = settings   // for LORES (platform agnostic; uses Apple II screen rect)

        rawFrames         = []
        frames40          = []
        frames80          = []
        framesLo          = []
        framesDl          = []
        previewFrameIndex = 0

        var newRaw: [Data]             = []
        var new40:  [ASCIIResult]      = []
        var new80:  [ASCIIResult]      = []
        var newLo:  [LoresFrameResult] = []
        var newDl:  [LoresFrameResult] = []

        // Frames in the source at this fps, and how many of them we take:
        // no more than the selected disk can hold.
        let available     = VideoFrameExtractor.frameCount(duration: videoDuration, fps: fps)
        let extractionCap = min(available, max(1, maxFrames))
        extractionHitDiskLimit = false

        statusMessage = "Processing \(extractionCap) frames…"

        do {
            let stream = VideoFrameExtractor.streamFrames(
                from: url,
                fps: fps,
                maxFrames: extractionCap,
                durationOverride: videoDuration
            )
            for try await chunk in stream {
                if Task.isCancelled { break }

                // Encoding + conversion run OFF the main actor. Tries the
                // Metal GPU path first (text + LORES); falls back to CPU
                // per-mode if Metal isn't available.
                let img = chunk.image
                let conv: (raw: Data?, t40: ASCIIResult?, t80: ASCIIResult?,
                           lo: LoresFrameResult?, dl: LoresFrameResult?) =
                    await Task.detached(priority: .userInitiated) {
                    guard let raw = FrameStore.encode(img),
                          let decoded = FrameStore.decode(raw) else {
                        return (nil, nil, nil, nil, nil)
                    }
                    let c = Self.convertFrame(decoded,
                                              want40: want40, want80: want80,
                                              wantLo: wantLo, wantDl: wantDl,
                                              s40: s40, s80: s80,
                                              snapshot: snapshot, ramp: ramp)
                    return (raw, c.t40, c.t80, c.lo, c.dl)
                }.value

                guard let raw = conv.raw else { continue }
                newRaw.append(raw)
                if let r = conv.t40 { new40.append(r) }
                if let r = conv.t80 { new80.append(r) }
                if let r = conv.lo  { newLo.append(r) }
                if let r = conv.dl  { newDl.append(r) }

                let done = chunk.index + 1
                progress = Double(done) / Double(chunk.total)
                statusMessage = "Processing frame \(done) / \(chunk.total)…"

                // Publish partial results every 25 frames so the preview
                // can scrub through what's been processed so far.
                if done % 25 == 0 || done == chunk.total {
                    rawFrames = newRaw
                    frames40  = new40
                    frames80  = new80
                    framesLo  = newLo
                    framesDl  = newDl
                }
            }
        } catch {
            errorMessage  = error.localizedDescription
        }

        let cancelled = Task.isCancelled
        extractionHitDiskLimit = !cancelled && extractionCap < available
        rawFrames     = newRaw
        frames40      = new40
        frames80      = new80
        framesLo      = newLo
        framesDl      = newDl
        isExtracting  = false
        isConverting  = false
        progress      = 1.0
        processingTask = nil

        let count = newRaw.count
        let playback = "\(String(format: "%.1f", estimatedDuration)) s playback"
        if cancelled {
            statusMessage = "Stopped · \(count) frame\(count == 1 ? "" : "s") · \(playback)"
        } else if count < extractionCap {
            statusMessage = "Ready · \(count) / \(extractionCap) frames (lost \(extractionCap - count)) · \(playback)"
        } else {
            statusMessage = "Ready · \(count) frame\(count == 1 ? "" : "s") · \(playback)"
        }
        previewFrameIndex = 0

        if reconvertPending {
            reconvertPending = false
            reconvertExistingFrames()
        }
    }

    /// Convert one decoded source frame into every grid the mode needs.
    /// Metal first, CPU fallback per grid. Safe to call off the main actor.
    nonisolated private static func convertFrame(
        _ img: NSImage,
        want40: Bool, want80: Bool, wantLo: Bool, wantDl: Bool,
        s40: ConversionSettings, s80: ConversionSettings,
        snapshot: ConversionSettings, ramp: CharacterRamp
    ) -> (t40: ASCIIResult?, t80: ASCIIResult?, lo: LoresFrameResult?, dl: LoresFrameResult?) {
        let metal = MetalASCIIConverter.shared
        var t40: ASCIIResult?      = nil
        var t80: ASCIIResult?      = nil
        var lo:  LoresFrameResult? = nil
        var dl:  LoresFrameResult? = nil

        if want40 || want80 {
            if let m = metal {
                (t40, t80) = m.convertBoth(image: img,
                                           settings40: want40 ? s40 : nil,
                                           settings80: want80 ? s80 : nil,
                                           customRamp: ramp)
            }
            if want40, t40 == nil {
                t40 = ASCIIConverter.convert(image: img, settings: s40, customRamp: ramp)
            }
            if want80, t80 == nil {
                t80 = ASCIIConverter.convert(image: img, settings: s80, customRamp: ramp)
            }
        }
        if wantLo || wantDl {
            if let m = metal {
                (lo, dl) = m.convertLores(image: img, lores40: wantLo,
                                          dlores80: wantDl, settings: snapshot)
            }
            if wantLo, lo == nil {
                lo = LoresConverter.convert(image: img, cols: 40, settings: snapshot)
            }
            if wantDl, dl == nil {
                dl = LoresConverter.convert(image: img, cols: 80, settings: snapshot)
            }
        }
        return (t40, t80, lo, dl)
    }

    /// Re-run conversion on the already-extracted `rawFrames` without
    /// touching AVFoundation. Triggered when settings change. Produces
    /// both text and LORES grids as needed by the active mode.
    ///
    /// The work runs in a detached task that is itself stored in
    /// `reconvertTask`, so a newer settings change really cancels it
    /// (cancelling an outer Task does not reach a `Task.detached` inside
    /// it). A pass that has been superseded never touches shared state.
    ///
    /// `overrideMode` — pass the new mode explicitly when called from
    /// the `$colMode` sink. Combine's `@Published` publishes in willSet,
    /// so reading `self.colMode` inside that sink yields the *old* value;
    /// the override is the only reliable way to know what mode the user
    /// actually wants right now.
    private func reconvertExistingFrames(overrideMode: VideoColMode? = nil) {
        // Mid-extraction `rawFrames` is only partial; redo the conversion
        // once it's complete so the new settings apply to every frame.
        if isExtracting { reconvertPending = true; return }
        guard !rawFrames.isEmpty else { return }
        reconvertTask?.cancel()
        reconvertGeneration += 1
        let generation = reconvertGeneration

        let mode     = overrideMode ?? colMode
        let raw      = rawFrames
        let ramp     = effectiveRamp
        var s40      = settings; s40.platform = .appleII40
        var s80      = settings; s80.platform = .appleII80
        let snapshot = settings
        let want40   = mode.includes40
        let want80   = mode.includes80
        let wantLo   = mode.includesLores40
        let wantDl   = mode.includesDlores80

        isConverting  = true
        progress      = 0
        statusMessage = "Re-converting \(raw.count) frame\(raw.count == 1 ? "" : "s")…"

        // Report progress about every 1% rather than per frame.
        let progressStep = max(1, raw.count / 100)

        reconvertTask = Task.detached(priority: .userInitiated) { [self] in
            var out40: [ASCIIResult]      = []
            var out80: [ASCIIResult]      = []
            var outLo: [LoresFrameResult] = []
            var outDl: [LoresFrameResult] = []

            for (i, data) in raw.enumerated() {
                if Task.isCancelled { return }
                guard let img = FrameStore.decode(data) else { continue }
                let c = Self.convertFrame(img,
                                          want40: want40, want80: want80,
                                          wantLo: wantLo, wantDl: wantDl,
                                          s40: s40, s80: s80,
                                          snapshot: snapshot, ramp: ramp)
                if let r = c.t40 { out40.append(r) }
                if let r = c.t80 { out80.append(r) }
                if let r = c.lo  { outLo.append(r) }
                if let r = c.dl  { outDl.append(r) }

                if (i + 1) % progressStep == 0 {
                    let p = Double(i + 1) / Double(raw.count)
                    await MainActor.run {
                        guard !Task.isCancelled,
                              self.reconvertGeneration == generation else { return }
                        self.progress = p
                    }
                }
            }

            let r40 = out40, r80 = out80, rLo = outLo, rDl = outDl
            await MainActor.run {
                // `cancel()` and generation bumps happen on the main actor,
                // so this check can't race with a newer pass.
                guard !Task.isCancelled,
                      self.reconvertGeneration == generation else { return }
                self.frames40 = r40
                self.frames80 = r80
                self.framesLo = rLo
                self.framesDl = rDl
                self.isConverting  = false
                self.progress      = 1.0
                self.statusMessage = "Ready · \(self.frameCount) frame\(self.frameCount == 1 ? "" : "s")"
            }
        }
    }

    // MARK: - Export

    func exportDisk() {
        guard !rawFrames.isEmpty else {
            errorMessage = "Load and process a video first."
            return
        }
        guard !isExtracting, !isConverting, !isExporting else { return }
        let panel = NSSavePanel()
        let ext   = diskFormat.fileExtension
        panel.allowedContentTypes = [UTType(filenameExtension: ext) ?? .data]
        panel.nameFieldStringValue = "\(videoName.isEmpty ? "video" : videoName).\(ext)"

        // Trim each list to the disk capacity before exporting.
        let cap = frameCount
        let f40:  [ASCIIResult]?      = colMode.includes40
            ? Array(frames40.prefix(cap)) : nil
        let f80:  [ASCIIResult]?      = colMode.includes80
            ? Array(frames80.prefix(cap)) : nil
        let fLo:  [LoresFrameResult]? = colMode.includesLores40
            ? Array(framesLo.prefix(cap)) : nil
        let fDl:  [LoresFrameResult]? = colMode.includesDlores80
            ? Array(framesDl.prefix(cap)) : nil
        let fps  = targetFPS
        let fmt  = diskFormat

        panel.begin { [weak self] response in
            guard response == .OK, let url = panel.url, let self else { return }
            Task { @MainActor in
                self.isExporting  = true
                self.statusMessage = "Writing disk image…"
                do {
                    try await VideoDiskExporter.export(
                        frames40: f40, frames80: f80,
                        framesLores: fLo, framesDlores: fDl,
                        fps: fps, format: fmt, to: url
                    )
                    self.statusMessage = "Exported: \(url.lastPathComponent)"
                } catch {
                    self.errorMessage = error.localizedDescription
                    self.statusMessage = ""
                }
                self.isExporting = false
            }
        }
    }

    // MARK: - In-app playback

    /// Start advancing `previewFrameIndex` at `targetFPS`, looping at the
    /// end. Uses a single async Task with `Task.sleep` rather than a Timer
    /// so everything stays main-actor isolated and cancellation is clean.
    /// Returns the count of frames in the currently-visible preview
    /// list, picking between text/LORES + 40/80 sides based on the VM
    /// state — single source of truth for playback and scrubbing.
    private var visibleFrameCount: Int {
        if colMode.isLores {
            return (previewUses80 ? framesDl : framesLo).count
        } else {
            return (previewUses80 ? frames80 : frames40).count
        }
    }

    func startPlayback() {
        let count = visibleFrameCount
        guard count > 0, targetFPS > 0 else { return }

        // If we're at the end, restart from 0.
        if previewFrameIndex >= count - 1 { previewFrameIndex = 0 }

        playbackTask?.cancel()
        isPlaying = true

        let interval = max(0.0, 1.0 / targetFPS)
        let nanos    = UInt64(interval * 1_000_000_000)

        playbackTask = Task { @MainActor [weak self] in
            while !Task.isCancelled, self?.isPlaying == true {
                try? await Task.sleep(nanoseconds: nanos)
                if Task.isCancelled { break }
                guard let self else { return }
                let n = self.visibleFrameCount
                guard n > 0 else { self.stopPlayback(); return }
                let next = self.previewFrameIndex + 1
                self.previewFrameIndex = next >= n ? 0 : next
            }
        }
    }

    func stopPlayback() {
        playbackTask?.cancel()
        playbackTask = nil
        isPlaying = false
    }

    func togglePlayback() {
        if isPlaying { stopPlayback() } else { startPlayback() }
    }

    // MARK: - Helpers

    private func formatDuration(_ s: Double) -> String {
        let total = Int(s.rounded())
        let m = total / 60
        let sec = total % 60
        return String(format: "%d:%02d", m, sec)
    }
}

/// Compact storage for extracted source frames: JPEG at high quality is
/// ~10 KB for a 320 px frame versus ~300 KB decoded.
enum FrameStore {
    static func encode(_ image: NSImage) -> Data? {
        guard let cg = image.cgImage(forProposedRect: nil, context: nil, hints: nil) else { return nil }
        let out = NSMutableData()
        guard let dest = CGImageDestinationCreateWithData(out, UTType.jpeg.identifier as CFString, 1, nil)
        else { return nil }
        CGImageDestinationAddImage(dest, cg, [kCGImageDestinationLossyCompressionQuality: 0.9] as CFDictionary)
        guard CGImageDestinationFinalize(dest) else { return nil }
        return out as Data
    }

    static func decode(_ data: Data) -> NSImage? {
        guard let src = CGImageSourceCreateWithData(data as CFData, nil),
              let cg  = CGImageSourceCreateImageAtIndex(src, 0, nil) else { return nil }
        return NSImage(cgImage: cg, size: NSSize(width: cg.width, height: cg.height))
    }
}
