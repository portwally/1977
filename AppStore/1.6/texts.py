# App Store texts for 1977 1.6. Keys per locale:
#   subtitle (<= 30), promo (<= 170), keywords (<= 100), whatsNew, description.
# en-US: whatsNew, description and promo are live; the English keywords
# below were NOT uploaded (the live ones are unchanged).

TEXTS = {}

TEXTS["en-US"] = dict(
subtitle="Retro text-mode ASCII art",
promo="ASCII art for 13 classic computers: Apple II, PET, C64, C128, VIC-20, Atari 8-bit, Atari ST, ZX Spectrum, Amiga, MS-DOS, Amstrad CPC, CoCo, MSX. Plus movies to Apple II.",
keywords="ASCII,art,retro,Apple II,Commodore,C64,Atari,Spectrum,Amiga,MS-DOS,MSX,PETSCII,video,disk",
whatsNew="""What's new in 1977 1.6

Movie to Apple II
• Extraction now stops when your chosen disk is full, so even long movies are ready quickly. Switch to a bigger disk and click Re-extract to fill it.
• New Stop button while frames are being extracted. The frames extracted so far are kept.
• Uses far less memory, and moving a slider no longer slows the app down.
• Video frames now look much closer to the image converter's output.
• Exported video players no longer beep or show an "A" in the corner when they start.

Images
• The crop tool has its own button in the sidebar, between Adjustments and Flip.
• Switching computers reshapes the crop box to the new screen.
• Character ramps now use their brightest character too, for a fuller range of tones.
• Apple II disks with 48-row art: the fast loaders now show the whole picture.

Also
• Toolbar button names are no longer cut off.
• The Help window now explains the movie converter.
• A failed disk export no longer leaves a broken file behind.""",
description="""1977 turns any photo into authentic text-mode ASCII art the way it would have looked on a real classic computer — in the original font, the original screen aspect and the original colour palette. And it turns movies into bootable Apple II disks.

CHOOSE A PLATFORM

• Apple II (40-col / 80-col)
• Commodore PET, 64, 128 (80-col), VIC-20
• Atari 8-bit, Atari ST
• ZX Spectrum
• Amiga
• MS-DOS (CGA)
• Amstrad CPC
• TRS-80 Color Computer
• MSX (40-col / 32-col)

Each platform uses its own bundled font and its real hardware palette. Phosphor systems (Apple II, PET) offer green, amber or white; colour systems get foreground and background pickers with the actual hardware colours.

MOVIE TO APPLE II

• Turn an MP4 or MOV into a bootable Apple II disk that plays the video on real hardware or in an emulator.
• 40- or 80-column text, 40-column LORES colour or 80-column Double-LORES colour. Put several modes on one disk and pick from a menu at boot.
• 140 KB or 800 KB floppy, or 32 MB hard disk (.2mg / .hdv); 1 to 8 frames per second.

KEY FEATURES

• Live crop tool — drag, resize (locked to the screen's shape), pinch to zoom; the art updates as you drag.
• Character picker — every glyph of the platform's font in a grid. Build your own ramp from blocks, PETSCII, MouseText, box drawing and more.
• Built-in ramps: Apple II Classic, Apple II Blocks, Standard ASCII, Simple, Dense, PETSCII Blocks, Symbols and Lines, CP437 Blocks — plus your own.
• Brightness, contrast, invert, horizontal and vertical flip — all live.
• Optional retro themes for the app window (Apple II, Apple IIgs, C64, VIC-20, MS-DOS).
• Drag and drop PNG, JPEG, TIFF, GIF, BMP or HEIC.

EXPORT

• PNG at 1×, 2× or 4× the native resolution, in your chosen font and colours.
• Apple II ProDOS disk image (.po) — bootable, with a menu that shows the art on a real Apple II or in any emulator.
• Apple II text (CR line endings), Mac text and Applesoft BASIC program (.bas).

Named for the year the Apple II shipped. Native macOS app, written in SwiftUI.""",
)

TEXTS["de-DE"] = dict(
subtitle="Retro-ASCII-Art im Textmodus",
promo="Verwandelt Bilder in authentische ASCII-Art im Textmodus von 13 klassischen Computern – und Filme in bootfähige Apple-II-Videodisketten.",
keywords="ASCII,Kunst,Retro,Apple II,Commodore,C64,Atari,Spectrum,Amiga,MS-DOS,MSX,PETSCII,Video,Diskette",
whatsNew="""Neu in 1977 1.6

Film zu Apple II
• Die Extraktion endet jetzt, sobald die gewählte Diskette voll ist – auch lange Filme sind so schnell fertig. Bei einer größeren Diskette füllt „Re-extract“ sie auf.
• Neue Taste „Stop“ während der Extraktion. Die bis dahin extrahierten Bilder bleiben erhalten.
• Braucht viel weniger Speicher, und Schieberegler bremsen die App nicht mehr aus.
• Videobilder sehen jetzt dem Ergebnis des Bildkonverters viel ähnlicher.
• Exportierte Videoplayer piepen beim Start nicht mehr und zeigen kein „A“ mehr in der Ecke.

Bilder
• Das Zuschneidewerkzeug hat eine eigene Taste in der Seitenleiste, zwischen „Adjustments“ und „Flip“.
• Beim Wechsel des Computers passt sich der Zuschnitt an den neuen Bildschirm an.
• Zeichenrampen nutzen jetzt auch ihr hellstes Zeichen – für mehr Tonwerte.
• Apple-II-Disketten mit 48 Zeilen: Die schnellen Loader zeigen jetzt das ganze Bild.

Außerdem
• Die Namen der Symbolleisten-Tasten werden nicht mehr abgeschnitten.
• Die Hilfe erklärt jetzt den Filmkonverter.
• Ein fehlgeschlagener Diskettenexport hinterlässt keine kaputte Datei mehr.""",
description="""1977 verwandelt jedes Foto in authentische ASCII-Art im Textmodus – so, wie es auf einem echten klassischen Computer ausgesehen hätte: in der Originalschrift, im originalen Bildschirmformat und mit der originalen Farbpalette. Und es macht aus Filmen bootfähige Apple-II-Disketten.

PLATTFORM WÄHLEN

• Apple II (40 / 80 Zeichen)
• Commodore PET, 64, 128 (80 Zeichen), VIC-20
• Atari 8-Bit, Atari ST
• ZX Spectrum
• Amiga
• MS-DOS (CGA)
• Amstrad CPC
• TRS-80 Color Computer
• MSX (40 / 32 Zeichen)

Jede Plattform nutzt ihre eigene mitgelieferte Schrift und ihre echte Hardware-Palette. Phosphor-Systeme (Apple II, PET) bieten Grün, Bernstein oder Weiß; Farbsysteme bekommen Vorder- und Hintergrundwahl mit den echten Hardwarefarben.

FILM ZU APPLE II

• Macht aus einer MP4- oder MOV-Datei eine bootfähige Apple-II-Diskette, die das Video auf echter Hardware oder im Emulator abspielt.
• Text mit 40 oder 80 Zeichen, LORES-Farbe mit 40 Spalten oder Double-LORES-Farbe mit 80 Spalten. Mehrere Modi passen auf eine Diskette, beim Start wählt man im Menü.
• Diskette mit 140 KB oder 800 KB oder Festplatte mit 32 MB (.2mg / .hdv); 1 bis 8 Bilder pro Sekunde.

FUNKTIONEN

• Live-Zuschnitt – verschieben, Größe ändern (an das Bildschirmformat gebunden), mit zwei Fingern zoomen; das Bild aktualisiert sich beim Ziehen.
• Zeichenauswahl – alle Zeichen der Plattformschrift in einem Raster. Eigene Rampen aus Blockgrafik, PETSCII, MouseText, Rahmenzeichen und mehr.
• Eingebaute Rampen: Apple II Classic, Apple II Blocks, Standard ASCII, Simple, Dense, PETSCII Blocks, Symbols und Lines, CP437 Blocks – plus eine eigene.
• Helligkeit, Kontrast, Invertieren, horizontal und vertikal spiegeln – alles live.
• Optionale Retro-Designs für das App-Fenster (Apple II, Apple IIgs, C64, VIC-20, MS-DOS).
• PNG, JPEG, TIFF, GIF, BMP oder HEIC einfach hineinziehen.

EXPORT

• PNG in 1-, 2- oder 4-facher Originalauflösung, mit gewählter Schrift und Farben.
• Apple-II-ProDOS-Diskettenimage (.po) – bootfähig, mit einem Menü, das das Bild auf einem echten Apple II oder in jedem Emulator zeigt.
• Apple-II-Text (CR-Zeilenenden), Mac-Text und Applesoft-BASIC-Programm (.bas).

Benannt nach dem Jahr, in dem der Apple II erschien. Native macOS-App, geschrieben in SwiftUI. Die Oberfläche der App ist auf Englisch.""",
)

TEXTS["fr-FR"] = dict(
subtitle="Art ASCII rétro en mode texte",
promo="Transformez vos images en véritable art ASCII en mode texte pour 13 ordinateurs classiques, et vos films en disquettes vidéo Apple II amorçables.",
keywords="ASCII,art,rétro,Apple II,Commodore,C64,Atari,Spectrum,Amiga,MS-DOS,MSX,PETSCII,vidéo,disquette",
whatsNew="""Nouveautés de 1977 1.6

Film vers Apple II
• L’extraction s’arrête désormais quand la disquette choisie est pleine : même les longs films sont prêts rapidement. Avec une disquette plus grande, « Re-extract » la remplit.
• Nouveau bouton « Stop » pendant l’extraction. Les images déjà extraites sont conservées.
• Utilise beaucoup moins de mémoire, et déplacer un curseur ne ralentit plus l’app.
• Les images vidéo ressemblent bien plus au résultat du convertisseur d’images.
• Les lecteurs vidéo exportés ne bipent plus et n’affichent plus de « A » dans le coin au démarrage.

Images
• L’outil de recadrage a son propre bouton dans la barre latérale, entre « Adjustments » et « Flip ».
• Changer d’ordinateur adapte le cadre de recadrage au nouvel écran.
• Les rampes de caractères utilisent aussi leur caractère le plus clair, pour plus de nuances.
• Disquettes Apple II en 48 lignes : les chargeurs rapides affichent désormais toute l’image.

Et aussi
• Les noms des boutons de la barre d’outils ne sont plus tronqués.
• L’aide explique désormais le convertisseur de films.
• Un export de disquette qui échoue ne laisse plus de fichier endommagé.""",
description="""1977 transforme n’importe quelle photo en véritable art ASCII en mode texte, tel qu’il serait apparu sur un vrai ordinateur classique : avec la police d’origine, le format d’écran d’origine et la palette de couleurs d’origine. Et il transforme vos films en disquettes Apple II amorçables.

CHOISISSEZ UNE PLATEFORME

• Apple II (40 / 80 colonnes)
• Commodore PET, 64, 128 (80 colonnes), VIC-20
• Atari 8 bits, Atari ST
• ZX Spectrum
• Amiga
• MS-DOS (CGA)
• Amstrad CPC
• TRS-80 Color Computer
• MSX (40 / 32 colonnes)

Chaque plateforme utilise sa propre police intégrée et sa vraie palette matérielle. Les systèmes à phosphore (Apple II, PET) proposent vert, ambre ou blanc ; les systèmes couleur offrent le choix du premier plan et du fond parmi les vraies couleurs matérielles.

FILM VERS APPLE II

• Transformez un fichier MP4 ou MOV en disquette Apple II amorçable qui lit la vidéo sur une vraie machine ou dans un émulateur.
• Texte 40 ou 80 colonnes, couleur LORES 40 colonnes ou couleur Double-LORES 80 colonnes. Plusieurs modes tiennent sur une disquette, avec un menu au démarrage.
• Disquette de 140 Ko ou 800 Ko, ou disque dur de 32 Mo (.2mg / .hdv) ; de 1 à 8 images par seconde.

FONCTIONS PRINCIPALES

• Recadrage en direct : déplacez, redimensionnez (au format de l’écran), zoomez en pinçant ; l’image se met à jour pendant le geste.
• Sélecteur de caractères : tous les glyphes de la police de la plateforme dans une grille. Créez votre propre rampe avec des blocs, du PETSCII, du MouseText, des traits de cadre et plus encore.
• Rampes intégrées : Apple II Classic, Apple II Blocks, Standard ASCII, Simple, Dense, PETSCII Blocks, Symbols et Lines, CP437 Blocks, plus la vôtre.
• Luminosité, contraste, inversion, miroir horizontal et vertical, le tout en direct.
• Thèmes rétro facultatifs pour la fenêtre de l’app (Apple II, Apple IIgs, C64, VIC-20, MS-DOS).
• Glissez-déposez un fichier PNG, JPEG, TIFF, GIF, BMP ou HEIC.

EXPORT

• PNG à 1×, 2× ou 4× la résolution d’origine, avec la police et les couleurs choisies.
• Image disque ProDOS Apple II (.po) : amorçable, avec un menu qui affiche l’image sur un vrai Apple II ou dans n’importe quel émulateur.
• Texte Apple II (fins de ligne CR), texte Mac et programme Applesoft BASIC (.bas).

Nommé d’après l’année de sortie de l’Apple II. App macOS native, écrite en SwiftUI. L’interface de l’app est en anglais.""",
)

TEXTS["it"] = dict(
subtitle="ASCII art retrò in modo testo",
promo="Trasforma le immagini in autentica ASCII art in modo testo per 13 computer classici, e i filmati in dischi video avviabili per Apple II.",
keywords="ASCII,arte,retrò,Apple II,Commodore,C64,Atari,Spectrum,Amiga,MS-DOS,MSX,PETSCII,video,dischetto",
whatsNew="""Novità di 1977 1.6

Da film ad Apple II
• L’estrazione ora si ferma quando il disco scelto è pieno, così anche i film lunghi sono pronti in fretta. Con un disco più grande, «Re-extract» lo riempie.
• Nuovo pulsante «Stop» durante l’estrazione. I fotogrammi già estratti vengono conservati.
• Usa molta meno memoria e spostare un cursore non rallenta più l’app.
• I fotogrammi video ora somigliano molto di più al risultato del convertitore di immagini.
• I player video esportati non emettono più un bip e non mostrano più una «A» nell’angolo all’avvio.

Immagini
• Lo strumento di ritaglio ha un pulsante tutto suo nella barra laterale, tra «Adjustments» e «Flip».
• Cambiando computer, il riquadro di ritaglio si adatta al nuovo schermo.
• Le rampe di caratteri ora usano anche il carattere più chiaro, per una gamma di toni più ampia.
• Dischi Apple II con 48 righe: i caricatori veloci ora mostrano l’intera immagine.

Inoltre
• I nomi dei pulsanti della barra degli strumenti non vengono più tagliati.
• L’Aiuto ora spiega il convertitore di filmati.
• Un’esportazione del disco non riuscita non lascia più un file danneggiato.""",
description="""1977 trasforma qualsiasi foto in autentica ASCII art in modo testo, come sarebbe apparsa su un vero computer classico: con il font originale, il formato dello schermo originale e la tavolozza di colori originale. E trasforma i filmati in dischi avviabili per Apple II.

SCEGLI UNA PIATTAFORMA

• Apple II (40 / 80 colonne)
• Commodore PET, 64, 128 (80 colonne), VIC-20
• Atari 8 bit, Atari ST
• ZX Spectrum
• Amiga
• MS-DOS (CGA)
• Amstrad CPC
• TRS-80 Color Computer
• MSX (40 / 32 colonne)

Ogni piattaforma usa il proprio font incluso e la sua vera tavolozza hardware. I sistemi a fosfori (Apple II, PET) offrono verde, ambra o bianco; i sistemi a colori permettono di scegliere primo piano e sfondo tra i veri colori dell’hardware.

DA FILM AD APPLE II

• Trasforma un file MP4 o MOV in un disco avviabile per Apple II che riproduce il video su hardware reale o in un emulatore.
• Testo a 40 o 80 colonne, colore LORES a 40 colonne o colore Double-LORES a 80 colonne. Più modalità sullo stesso disco, con un menu all’avvio.
• Floppy da 140 KB o 800 KB, oppure disco rigido da 32 MB (.2mg / .hdv); da 1 a 8 fotogrammi al secondo.

FUNZIONI PRINCIPALI

• Ritaglio dal vivo: sposta, ridimensiona (bloccato sul formato dello schermo), zooma con due dita; l’immagine si aggiorna mentre trascini.
• Selettore di caratteri: tutti i glifi del font della piattaforma in una griglia. Crea la tua rampa con blocchi, PETSCII, MouseText, caratteri per cornici e altro.
• Rampe incluse: Apple II Classic, Apple II Blocks, Standard ASCII, Simple, Dense, PETSCII Blocks, Symbols e Lines, CP437 Blocks, più la tua.
• Luminosità, contrasto, inversione, rifletti in orizzontale e in verticale, tutto dal vivo.
• Temi retrò facoltativi per la finestra dell’app (Apple II, Apple IIgs, C64, VIC-20, MS-DOS).
• Trascina un file PNG, JPEG, TIFF, GIF, BMP o HEIC.

ESPORTAZIONE

• PNG a 1×, 2× o 4× la risoluzione originale, con il font e i colori scelti.
• Immagine disco ProDOS per Apple II (.po): avviabile, con un menu che mostra l’immagine su un vero Apple II o in qualsiasi emulatore.
• Testo Apple II (fine riga CR), testo Mac e programma Applesoft BASIC (.bas).

Il nome ricorda l’anno di uscita dell’Apple II. App nativa per macOS, scritta in SwiftUI. L’interfaccia dell’app è in inglese.""",
)

TEXTS["es-ES"] = dict(
subtitle="Arte ASCII retro en modo texto",
promo="Convierte imágenes en auténtico arte ASCII en modo texto para 13 ordenadores clásicos, y películas en discos de vídeo arrancables para Apple II.",
keywords="ASCII,arte,retro,Apple II,Commodore,C64,Atari,Spectrum,Amiga,MS-DOS,MSX,PETSCII,vídeo,disquete",
whatsNew="""Novedades de 1977 1.6

De película a Apple II
• La extracción se detiene ahora cuando el disco elegido está lleno, así que incluso las películas largas están listas enseguida. Con un disco más grande, «Re-extract» lo llena.
• Nuevo botón «Stop» durante la extracción. Los fotogramas ya extraídos se conservan.
• Usa mucha menos memoria y mover un regulador ya no ralentiza la app.
• Los fotogramas de vídeo se parecen ahora mucho más al resultado del conversor de imágenes.
• Los reproductores de vídeo exportados ya no pitan ni muestran una «A» en la esquina al arrancar.

Imágenes
• La herramienta de recorte tiene su propio botón en la barra lateral, entre «Adjustments» y «Flip».
• Al cambiar de ordenador, el recuadro de recorte se adapta a la nueva pantalla.
• Las rampas de caracteres usan ahora también su carácter más claro, para más tonos.
• Discos de Apple II con 48 líneas: los cargadores rápidos muestran ahora la imagen completa.

Además
• Los nombres de los botones de la barra de herramientas ya no aparecen cortados.
• La Ayuda explica ahora el conversor de películas.
• Una exportación de disco fallida ya no deja un archivo dañado.""",
description="""1977 convierte cualquier foto en auténtico arte ASCII en modo texto, tal como se habría visto en un ordenador clásico real: con la fuente original, la proporción de pantalla original y la paleta de colores original. Y convierte películas en discos arrancables para Apple II.

ELIGE UNA PLATAFORMA

• Apple II (40 / 80 columnas)
• Commodore PET, 64, 128 (80 columnas), VIC-20
• Atari de 8 bits, Atari ST
• ZX Spectrum
• Amiga
• MS-DOS (CGA)
• Amstrad CPC
• TRS-80 Color Computer
• MSX (40 / 32 columnas)

Cada plataforma usa su propia fuente incluida y su paleta de hardware real. Los sistemas de fósforo (Apple II, PET) ofrecen verde, ámbar o blanco; los sistemas en color permiten elegir primer plano y fondo entre los colores reales del hardware.

DE PELÍCULA A APPLE II

• Convierte un archivo MP4 o MOV en un disco arrancable para Apple II que reproduce el vídeo en hardware real o en un emulador.
• Texto de 40 u 80 columnas, color LORES de 40 columnas o color Double-LORES de 80 columnas. Varios modos en un mismo disco, con un menú al arrancar.
• Disquete de 140 KB u 800 KB, o disco duro de 32 MB (.2mg / .hdv); de 1 a 8 fotogramas por segundo.

FUNCIONES PRINCIPALES

• Recorte en directo: mueve, cambia el tamaño (ajustado a la forma de la pantalla) y amplía con dos dedos; la imagen se actualiza mientras arrastras.
• Selector de caracteres: todos los glifos de la fuente de la plataforma en una cuadrícula. Crea tu propia rampa con bloques, PETSCII, MouseText, caracteres de marco y más.
• Rampas incluidas: Apple II Classic, Apple II Blocks, Standard ASCII, Simple, Dense, PETSCII Blocks, Symbols y Lines, CP437 Blocks, además de la tuya.
• Brillo, contraste, invertir, voltear en horizontal y en vertical, todo en directo.
• Temas retro opcionales para la ventana de la app (Apple II, Apple IIgs, C64, VIC-20, MS-DOS).
• Arrastra un archivo PNG, JPEG, TIFF, GIF, BMP o HEIC.

EXPORTACIÓN

• PNG a 1×, 2× o 4× la resolución original, con la fuente y los colores elegidos.
• Imagen de disco ProDOS de Apple II (.po): arrancable, con un menú que muestra la imagen en un Apple II real o en cualquier emulador.
• Texto de Apple II (finales de línea CR), texto de Mac y programa en Applesoft BASIC (.bas).

Su nombre recuerda el año en que salió el Apple II. App nativa para macOS, escrita en SwiftUI. La interfaz de la app está en inglés.""",
)

TEXTS["pt-PT"] = dict(
subtitle="Arte ASCII retro em modo texto",
promo="Transforme imagens em autêntica arte ASCII em modo texto para 13 computadores clássicos, e filmes em discos de vídeo de arranque para Apple II.",
keywords="ASCII,arte,retro,Apple II,Commodore,C64,Atari,Spectrum,Amiga,MS-DOS,MSX,PETSCII,vídeo,disquete",
whatsNew="""Novidades do 1977 1.6

De filme para Apple II
• A extração termina agora quando o disco escolhido fica cheio, por isso até os filmes longos ficam prontos depressa. Com um disco maior, «Re-extract» enche-o.
• Novo botão «Stop» durante a extração. As imagens já extraídas são mantidas.
• Usa muito menos memória e mover um controlo deslizante já não torna a app mais lenta.
• As imagens de vídeo ficam agora muito mais parecidas com o resultado do conversor de imagens.
• Os leitores de vídeo exportados já não apitam nem mostram um «A» no canto ao arrancar.

Imagens
• A ferramenta de recorte tem o seu próprio botão na barra lateral, entre «Adjustments» e «Flip».
• Ao mudar de computador, a moldura de recorte adapta-se ao novo ecrã.
• As rampas de caracteres passam a usar também o carácter mais claro, para mais tons.
• Discos Apple II com 48 linhas: os carregadores rápidos mostram agora a imagem completa.

E ainda
• Os nomes dos botões da barra de ferramentas já não aparecem cortados.
• A Ajuda explica agora o conversor de filmes.
• Uma exportação de disco que falhe já não deixa um ficheiro danificado.""",
description="""O 1977 transforma qualquer fotografia em autêntica arte ASCII em modo texto, tal como teria aparecido num verdadeiro computador clássico: com o tipo de letra original, o formato de ecrã original e a paleta de cores original. E transforma filmes em discos de arranque para Apple II.

ESCOLHA UMA PLATAFORMA

• Apple II (40 / 80 colunas)
• Commodore PET, 64, 128 (80 colunas), VIC-20
• Atari de 8 bits, Atari ST
• ZX Spectrum
• Amiga
• MS-DOS (CGA)
• Amstrad CPC
• TRS-80 Color Computer
• MSX (40 / 32 colunas)

Cada plataforma usa o seu próprio tipo de letra incluído e a sua verdadeira paleta de hardware. Os sistemas de fósforo (Apple II, PET) oferecem verde, âmbar ou branco; os sistemas a cores permitem escolher primeiro plano e fundo entre as cores reais do hardware.

DE FILME PARA APPLE II

• Transforme um ficheiro MP4 ou MOV num disco de arranque para Apple II que reproduz o vídeo em hardware real ou num emulador.
• Texto de 40 ou 80 colunas, cor LORES de 40 colunas ou cor Double-LORES de 80 colunas. Vários modos no mesmo disco, com um menu no arranque.
• Disquete de 140 KB ou 800 KB, ou disco rígido de 32 MB (.2mg / .hdv); de 1 a 8 imagens por segundo.

FUNCIONALIDADES

• Recorte em tempo real: mova, redimensione (no formato do ecrã) e amplie com dois dedos; a imagem atualiza-se enquanto arrasta.
• Seletor de caracteres: todos os glifos do tipo de letra da plataforma numa grelha. Crie a sua própria rampa com blocos, PETSCII, MouseText, caracteres de moldura e muito mais.
• Rampas incluídas: Apple II Classic, Apple II Blocks, Standard ASCII, Simple, Dense, PETSCII Blocks, Symbols e Lines, CP437 Blocks, além da sua.
• Brilho, contraste, inverter cores, espelhar na horizontal e na vertical, tudo em tempo real.
• Temas retro opcionais para a janela da app (Apple II, Apple IIgs, C64, VIC-20, MS-DOS).
• Arraste um ficheiro PNG, JPEG, TIFF, GIF, BMP ou HEIC.

EXPORTAÇÃO

• PNG a 1×, 2× ou 4× a resolução original, com o tipo de letra e as cores escolhidos.
• Imagem de disco ProDOS para Apple II (.po): de arranque, com um menu que mostra a imagem num verdadeiro Apple II ou em qualquer emulador.
• Texto Apple II (fins de linha CR), texto Mac e programa em Applesoft BASIC (.bas).

O nome lembra o ano em que o Apple II foi lançado. App nativa para macOS, escrita em SwiftUI. A interface da app está em inglês.""",
)

TEXTS["ko"] = dict(
subtitle="레트로 텍스트 모드 ASCII 아트",
promo="이미지를 13가지 클래식 컴퓨터의 진짜 텍스트 모드 ASCII 아트로, 동영상을 부팅 가능한 Apple II 비디오 디스크로 바꿔 보세요.",
keywords="ASCII,아트,레트로,Apple II,애플2,Commodore,C64,Atari,Amiga,MS-DOS,MSX,PETSCII,비디오,디스크",
whatsNew="""1977 1.6의 새로운 기능

동영상을 Apple II로
• 이제 선택한 디스크가 가득 차면 추출이 멈추므로 긴 동영상도 빠르게 준비됩니다. 더 큰 디스크로 바꾼 뒤 ‘Re-extract’를 누르면 디스크를 가득 채웁니다.
• 추출 중에 사용할 수 있는 새 ‘Stop’ 버튼. 그때까지 추출한 프레임은 유지됩니다.
• 메모리를 훨씬 적게 쓰고, 슬라이더를 움직여도 앱이 더 이상 느려지지 않습니다.
• 동영상 프레임이 이미지 변환 결과와 훨씬 비슷해졌습니다.
• 내보낸 비디오 플레이어가 시작할 때 더 이상 삐 소리를 내거나 구석에 ‘A’를 표시하지 않습니다.

이미지
• 자르기 도구에 사이드바 전용 버튼이 생겼습니다(‘Adjustments’와 ‘Flip’ 사이).
• 컴퓨터를 바꾸면 자르기 상자가 새 화면 비율에 맞춰집니다.
• 문자 램프가 가장 밝은 문자까지 사용해 더 풍부한 계조를 표현합니다.
• 48줄 Apple II 디스크: 빠른 로더가 이제 그림 전체를 보여 줍니다.

그 밖에
• 도구 막대 버튼 이름이 더 이상 잘리지 않습니다.
• 도움말에서 동영상 변환기를 설명합니다.
• 디스크 내보내기에 실패해도 손상된 파일이 남지 않습니다.""",
description="""1977은 어떤 사진이든 실제 클래식 컴퓨터에서 보였을 모습 그대로, 원래의 글꼴과 화면 비율, 색상 팔레트로 진짜 텍스트 모드 ASCII 아트로 바꿔 줍니다. 동영상을 부팅 가능한 Apple II 디스크로 만들 수도 있습니다.

플랫폼 선택

• Apple II (40열 / 80열)
• Commodore PET, 64, 128(80열), VIC-20
• Atari 8비트, Atari ST
• ZX Spectrum
• Amiga
• MS-DOS (CGA)
• Amstrad CPC
• TRS-80 Color Computer
• MSX (40열 / 32열)

각 플랫폼은 앱에 포함된 고유 글꼴과 실제 하드웨어 팔레트를 사용합니다. 인광 모니터 시스템(Apple II, PET)은 녹색, 호박색, 흰색 중에서 고르고, 컬러 시스템은 실제 하드웨어 색상으로 전경색과 배경색을 고를 수 있습니다.

동영상을 Apple II로

• MP4 또는 MOV 파일을 실제 하드웨어나 에뮬레이터에서 재생되는 부팅 가능한 Apple II 디스크로 바꿉니다.
• 40열 또는 80열 텍스트, 40열 LORES 컬러, 80열 Double-LORES 컬러. 여러 모드를 한 디스크에 담고 부팅할 때 메뉴에서 고를 수 있습니다.
• 140KB 또는 800KB 플로피, 32MB 하드 디스크(.2mg / .hdv), 초당 1~8프레임.

주요 기능

• 실시간 자르기 — 이동, 크기 조절(화면 비율 고정), 두 손가락 확대/축소. 드래그하는 동안 그림이 바로 바뀝니다.
• 문자 선택기 — 플랫폼 글꼴의 모든 글리프를 격자로 보여 줍니다. 블록, PETSCII, MouseText, 테두리 문자 등으로 나만의 램프를 만들 수 있습니다.
• 기본 램프: Apple II Classic, Apple II Blocks, Standard ASCII, Simple, Dense, PETSCII Blocks, Symbols, Lines, CP437 Blocks, 그리고 사용자 램프.
• 밝기, 대비, 반전, 좌우·상하 뒤집기를 모두 실시간으로.
• 앱 창을 위한 레트로 테마(선택 사항): Apple II, Apple IIgs, C64, VIC-20, MS-DOS.
• PNG, JPEG, TIFF, GIF, BMP, HEIC 파일을 끌어다 놓기만 하면 됩니다.

내보내기

• 원래 해상도의 1배, 2배, 4배 PNG — 선택한 글꼴과 색상 그대로.
• Apple II ProDOS 디스크 이미지(.po) — 부팅 가능하며, 실제 Apple II나 에뮬레이터에서 그림을 보여 주는 메뉴가 들어 있습니다.
• Apple II 텍스트(CR 줄바꿈), Mac 텍스트, Applesoft BASIC 프로그램(.bas).

Apple II가 출시된 해에서 이름을 따왔습니다. SwiftUI로 만든 macOS 네이티브 앱입니다. 앱 화면은 영어로 되어 있습니다.""",
)

TEXTS["ja"] = dict(
subtitle="レトロなテキストモードASCIIアート",
promo="画像を13機種のクラシックコンピュータの本物のテキストモードASCIIアートに、動画を起動可能なApple IIビデオディスクに変換します。",
keywords="ASCIIアート,レトロ,Apple II,アップル,Commodore,C64,Atari,Amiga,MS-DOS,MSX,PETSCII,動画,ディスク,8ビット",
whatsNew="""1977 1.6の新機能

動画をApple IIに
• 選んだディスクがいっぱいになった時点で抽出が止まるようになり、長い動画でもすぐに準備できます。大きいディスクに切り替えたら「Re-extract」で満杯まで抽出できます。
• 抽出中に使える「Stop」ボタンを追加。それまでに抽出したフレームは残ります。
• メモリ使用量が大幅に減り、スライダーを動かしてもアプリが重くならなくなりました。
• 動画のフレームが、画像変換の結果にずっと近い見た目になりました。
• 書き出したビデオプレーヤーが起動時にビープ音を鳴らしたり、隅に「A」を表示したりしなくなりました。

画像
• 切り抜きツールに、サイドバーの専用ボタンを用意しました（「Adjustments」と「Flip」の間）。
• コンピュータを切り替えると、切り抜き枠が新しい画面の比率に合わせて変わります。
• 文字ランプがいちばん明るい文字まで使うようになり、階調が豊かになりました。
• 48行のApple IIディスク：高速ローダーが画像全体を表示するようになりました。

そのほか
• ツールバーのボタン名が途切れなくなりました。
• ヘルプで動画変換について説明するようになりました。
• ディスクの書き出しに失敗しても、壊れたファイルが残らなくなりました。""",
description="""1977は、どんな写真でも本物のクラシックコンピュータで表示されていたとおりのテキストモードASCIIアートに変換します。当時のフォント、当時の画面比率、当時のカラーパレットそのままです。さらに、動画を起動可能なApple IIディスクに変換することもできます。

機種を選ぶ

• Apple II（40桁 / 80桁）
• Commodore PET、64、128（80桁）、VIC-20
• Atari 8ビット、Atari ST
• ZX Spectrum
• Amiga
• MS-DOS（CGA）
• Amstrad CPC
• TRS-80 Color Computer
• MSX（40桁 / 32桁）

各機種は、アプリに内蔵された専用フォントと実機のハードウェアパレットを使います。蛍光体ディスプレイの機種（Apple II、PET）はグリーン、アンバー、ホワイトから選べ、カラー機種では実機の色で前景色と背景色を選べます。

動画をApple IIに

• MP4またはMOVファイルを、実機やエミュレータで再生できる起動可能なApple IIディスクに変換します。
• 40桁または80桁のテキスト、40桁のLORESカラー、80桁のDouble-LORESカラー。複数のモードを1枚のディスクに入れ、起動時にメニューから選べます。
• 140KBまたは800KBのフロッピー、32MBのハードディスク（.2mg / .hdv）。毎秒1〜8フレーム。

主な機能

• リアルタイム切り抜き：移動、サイズ変更（画面比率に固定）、ピンチでズーム。ドラッグ中もアートがすぐに更新されます。
• 文字ピッカー：機種のフォントの全グリフをグリッドで表示。ブロック、PETSCII、MouseText、罫線などから自分だけのランプを作れます。
• 内蔵ランプ：Apple II Classic、Apple II Blocks、Standard ASCII、Simple、Dense、PETSCII Blocks、Symbols、Lines、CP437 Blocks、そして自作のランプ。
• 明るさ、コントラスト、反転、左右・上下の反転をすべてリアルタイムで。
• アプリのウインドウ用のレトロテーマ（任意）：Apple II、Apple IIgs、C64、VIC-20、MS-DOS。
• PNG、JPEG、TIFF、GIF、BMP、HEICをドラッグ＆ドロップ。

書き出し

• 元の解像度の1倍、2倍、4倍のPNG。選んだフォントと色のまま書き出します。
• Apple II ProDOSディスクイメージ（.po）：起動可能で、実機のApple IIやエミュレータでアートを表示するメニュー付き。
• Apple IIテキスト（CR改行）、Macテキスト、Applesoft BASICプログラム（.bas）。

名前はApple IIが発売された年にちなんでいます。SwiftUIで作られたネイティブmacOSアプリです。アプリの表示は英語です。""",
)

TEXTS["zh-Hans"] = dict(
subtitle="复古文本模式 ASCII 艺术",
promo="把图片变成 13 种经典电脑上地道的文本模式 ASCII 艺术，还能把视频变成可启动的 Apple II 视频磁盘。",
keywords="ASCII,字符画,复古,怀旧,Apple II,苹果,Commodore,C64,Atari,Amiga,MS-DOS,MSX,PETSCII,视频,磁盘",
whatsNew="""1977 1.6 新功能

视频转 Apple II
• 现在当所选磁盘装满时提取就会停止，即使是长视频也能很快准备好。换成更大的磁盘后，点按“Re-extract”即可把它装满。
• 提取期间新增“Stop”按钮，已提取的帧会保留。
• 内存占用大幅减少，拖动滑块也不再让 App 变慢。
• 视频帧的效果现在与图片转换的结果更加接近。
• 导出的视频播放器启动时不再发出提示音，也不再在角落显示“A”。

图片
• 裁剪工具在边栏中有了自己的按钮（位于“Adjustments”和“Flip”之间）。
• 切换电脑时，裁剪框会自动适应新屏幕的比例。
• 字符渐变现在也会用到最亮的字符，色调层次更丰富。
• 48 行的 Apple II 磁盘：快速加载器现在会显示完整的画面。

其他
• 工具栏按钮的名称不再被截断。
• 帮助中新增了视频转换的说明。
• 磁盘导出失败时不再留下损坏的文件。""",
description="""1977 可以把任何照片变成地道的文本模式 ASCII 艺术，呈现它在真正的经典电脑上的样子：原版字体、原版屏幕比例、原版调色板。它还能把视频变成可启动的 Apple II 磁盘。

选择平台

• Apple II（40 列 / 80 列）
• Commodore PET、64、128（80 列）、VIC-20
• Atari 8 位机、Atari ST
• ZX Spectrum
• Amiga
• MS-DOS（CGA）
• Amstrad CPC
• TRS-80 Color Computer
• MSX（40 列 / 32 列）

每个平台都使用 App 内置的专属字体和真实的硬件调色板。荧光屏系统（Apple II、PET）可选绿色、琥珀色或白色；彩色系统可用真实的硬件颜色选择前景色和背景色。

视频转 Apple II

• 把 MP4 或 MOV 文件变成可启动的 Apple II 磁盘，在真机或模拟器上播放视频。
• 40 列或 80 列文本、40 列 LORES 彩色或 80 列 Double-LORES 彩色。一张磁盘可放多种模式，启动时在菜单中选择。
• 140 KB 或 800 KB 软盘，或 32 MB 硬盘（.2mg / .hdv）；每秒 1 到 8 帧。

主要功能

• 实时裁剪：拖移、调整大小（锁定屏幕比例）、双指缩放，拖动时画面即时更新。
• 字符选择器：以网格显示平台字体中的所有字形，可用方块、PETSCII、MouseText、框线字符等制作你自己的渐变。
• 内置渐变：Apple II Classic、Apple II Blocks、Standard ASCII、Simple、Dense、PETSCII Blocks、Symbols、Lines、CP437 Blocks，以及你自己的渐变。
• 亮度、对比度、反相、水平和垂直翻转，全部实时生效。
• 可选的 App 窗口复古主题：Apple II、Apple IIgs、C64、VIC-20、MS-DOS。
• 直接拖入 PNG、JPEG、TIFF、GIF、BMP 或 HEIC 文件。

导出

• 原始分辨率 1 倍、2 倍或 4 倍的 PNG，保留所选字体和颜色。
• Apple II ProDOS 磁盘映像（.po）：可启动，自带菜单，可在真正的 Apple II 或任何模拟器上显示作品。
• Apple II 文本（CR 换行）、Mac 文本和 Applesoft BASIC 程序（.bas）。

名字取自 Apple II 发布的年份。使用 SwiftUI 编写的原生 macOS App。App 界面为英文。""",
)

TEXTS["nl-NL"] = dict(
subtitle="Retro ASCII-art in tekstmodus",
promo="Maak van afbeeldingen echte ASCII-art in tekstmodus voor 13 klassieke computers, en van films opstartbare Apple II-videodiskettes.",
keywords="ASCII,kunst,retro,Apple II,Commodore,C64,Atari,Spectrum,Amiga,MS-DOS,MSX,PETSCII,video,diskette",
whatsNew="""Nieuw in 1977 1.6

Film naar Apple II
• Het extraheren stopt nu zodra de gekozen diskette vol is, zodat ook lange films snel klaar zijn. Kies je een grotere diskette, dan vult 'Re-extract' die op.
• Nieuwe knop 'Stop' tijdens het extraheren. De beelden die al zijn geëxtraheerd, blijven bewaard.
• Gebruikt veel minder geheugen, en een schuifregelaar verschuiven maakt de app niet meer traag.
• Videobeelden lijken nu veel meer op het resultaat van de beeldconverter.
• Geëxporteerde videospelers piepen niet meer en tonen geen 'A' meer in de hoek als ze starten.

Afbeeldingen
• Het bijsnijdgereedschap heeft een eigen knop in de navigatiekolom, tussen 'Adjustments' en 'Flip'.
• Wissel je van computer, dan past het bijsnijkader zich aan het nieuwe scherm aan.
• Tekenreeksen gebruiken nu ook hun helderste teken, voor meer toonwaarden.
• Apple II-diskettes met 48 regels: de snelle loaders tonen nu het hele beeld.

Verder
• De namen van de knoppen in de knoppenbalk worden niet meer afgekapt.
• De Help legt nu de filmconverter uit.
• Een mislukte diskette-export laat geen beschadigd bestand meer achter.""",
description="""1977 maakt van elke foto echte ASCII-art in tekstmodus, zoals die er op een echte klassieke computer uitgezien zou hebben: in het originele lettertype, met de originele schermverhouding en het originele kleurenpalet. En het maakt van films opstartbare Apple II-diskettes.

KIES EEN PLATFORM

• Apple II (40 / 80 kolommen)
• Commodore PET, 64, 128 (80 kolommen), VIC-20
• Atari 8-bit, Atari ST
• ZX Spectrum
• Amiga
• MS-DOS (CGA)
• Amstrad CPC
• TRS-80 Color Computer
• MSX (40 / 32 kolommen)

Elk platform gebruikt zijn eigen meegeleverde lettertype en zijn echte hardwarepalet. Fosforsystemen (Apple II, PET) bieden groen, amber of wit; kleursystemen laten je voor- en achtergrond kiezen uit de echte hardwarekleuren.

FILM NAAR APPLE II

• Maak van een MP4- of MOV-bestand een opstartbare Apple II-diskette die de video afspeelt op echte hardware of in een emulator.
• Tekst met 40 of 80 kolommen, LORES-kleur met 40 kolommen of Double-LORES-kleur met 80 kolommen. Meerdere modi op één diskette, met een menu bij het opstarten.
• Diskette van 140 KB of 800 KB, of harde schijf van 32 MB (.2mg / .hdv); 1 tot 8 beelden per seconde.

BELANGRIJKSTE FUNCTIES

• Live bijsnijden: verslepen, formaat wijzigen (vast aan de schermverhouding), knijpen om te zoomen; het beeld wordt bijgewerkt terwijl je sleept.
• Tekenkiezer: alle tekens van het lettertype van het platform in een raster. Maak je eigen reeks met blokken, PETSCII, MouseText, kadertekens en meer.
• Ingebouwde reeksen: Apple II Classic, Apple II Blocks, Standard ASCII, Simple, Dense, PETSCII Blocks, Symbols en Lines, CP437 Blocks, plus je eigen reeks.
• Helderheid, contrast, inverteren, horizontaal en verticaal spiegelen, allemaal live.
• Optionele retrothema's voor het appvenster (Apple II, Apple IIgs, C64, VIC-20, MS-DOS).
• Sleep er een PNG-, JPEG-, TIFF-, GIF-, BMP- of HEIC-bestand in.

EXPORTEREN

• PNG op 1×, 2× of 4× de originele resolutie, in je gekozen lettertype en kleuren.
• Apple II ProDOS-schijfkopie (.po): opstartbaar, met een menu dat het beeld toont op een echte Apple II of in elke emulator.
• Apple II-tekst (CR-regeleinden), Mac-tekst en Applesoft BASIC-programma (.bas).

Vernoemd naar het jaar waarin de Apple II verscheen. Native macOS-app, geschreven in SwiftUI. De app zelf is in het Engels.""",
)

TEXTS["zh-Hant"] = dict(
subtitle="復古文字模式 ASCII 藝術",
promo="把圖片變成 13 種經典電腦上道地的文字模式 ASCII 藝術，還能把影片變成可開機的 Apple II 影片磁碟。",
keywords="ASCII,字元畫,復古,懷舊,Apple II,蘋果,Commodore,C64,Atari,Amiga,MS-DOS,MSX,PETSCII,影片,磁碟",
whatsNew="""1977 1.6 新功能

影片轉 Apple II
• 現在當所選磁碟裝滿時就會停止擷取，即使是長影片也能很快準備好。換成更大的磁碟後，按下「Re-extract」即可把它裝滿。
• 擷取期間新增「Stop」按鈕，已擷取的影格會保留。
• 記憶體用量大幅減少，拖動滑桿也不再讓 App 變慢。
• 影片影格的效果現在與圖片轉換的結果更加接近。
• 輸出的影片播放程式啟動時不再發出提示音，也不再在角落顯示「A」。

圖片
• 裁切工具在側邊欄中有了自己的按鈕（位於「Adjustments」和「Flip」之間）。
• 切換電腦時，裁切框會自動配合新螢幕的比例。
• 字元漸層現在也會用到最亮的字元，色調層次更豐富。
• 48 行的 Apple II 磁碟：快速載入程式現在會顯示完整的畫面。

其他
• 工具列按鈕的名稱不再被截斷。
• 輔助說明新增了影片轉換的說明。
• 磁碟輸出失敗時不再留下損毀的檔案。""",
description="""1977 可以把任何照片變成道地的文字模式 ASCII 藝術，呈現它在真正的經典電腦上的模樣：原版字體、原版螢幕比例、原版調色盤。它還能把影片變成可開機的 Apple II 磁碟。

選擇平台

• Apple II（40 欄 / 80 欄）
• Commodore PET、64、128（80 欄）、VIC-20
• Atari 8 位元、Atari ST
• ZX Spectrum
• Amiga
• MS-DOS（CGA）
• Amstrad CPC
• TRS-80 Color Computer
• MSX（40 欄 / 32 欄）

每個平台都使用 App 內建的專屬字體和真實的硬體調色盤。螢光幕系統（Apple II、PET）可選綠色、琥珀色或白色；彩色系統可用真實的硬體顏色選擇前景色和背景色。

影片轉 Apple II

• 把 MP4 或 MOV 檔案變成可開機的 Apple II 磁碟，在實機或模擬器上播放影片。
• 40 欄或 80 欄文字、40 欄 LORES 彩色或 80 欄 Double-LORES 彩色。一張磁碟可放多種模式，開機時從選單中選擇。
• 140 KB 或 800 KB 軟碟，或 32 MB 硬碟（.2mg / .hdv）；每秒 1 到 8 格。

主要功能

• 即時裁切：拖移、調整大小（鎖定螢幕比例）、雙指縮放，拖動時畫面即時更新。
• 字元選擇器：以網格顯示平台字體中的所有字形，可用方塊、PETSCII、MouseText、框線字元等製作你自己的漸層。
• 內建漸層：Apple II Classic、Apple II Blocks、Standard ASCII、Simple、Dense、PETSCII Blocks、Symbols、Lines、CP437 Blocks，以及你自己的漸層。
• 亮度、對比、負片、水平與垂直翻轉，全部即時生效。
• 可選的 App 視窗復古主題：Apple II、Apple IIgs、C64、VIC-20、MS-DOS。
• 直接拖入 PNG、JPEG、TIFF、GIF、BMP 或 HEIC 檔案。

輸出

• 原始解析度 1 倍、2 倍或 4 倍的 PNG，保留所選字體和顏色。
• Apple II ProDOS 磁碟映像檔（.po）：可開機，附有選單，可在真正的 Apple II 或任何模擬器上顯示作品。
• Apple II 文字（CR 換行）、Mac 文字和 Applesoft BASIC 程式（.bas）。

名稱取自 Apple II 發表的年份。以 SwiftUI 撰寫的原生 macOS App。App 介面為英文。""",
)
