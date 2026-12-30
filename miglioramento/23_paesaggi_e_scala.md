# 23. Paesaggi nuovi, personaggi grandi (30/12, sera)

Andrea, 30/12: "migliora tutti i tuoi design 3d su blender, non mi piacciono sti paesaggi; analizza il canale; fanne uno simile a quello da 30K".

## Che cosa dicono i numeri (pagina pubblica 30/12 + Metricool)
- 38 iscritti, 44 video. Visualizzazioni al giorno: 24/12 18.148, **25/12 38.061**, 26/12 16.915, 27/12 8.114. Iscritti guadagnati: 13, 17, 12, 1: circa mezzo iscritto ogni 1.000 visualizzazioni, poco.
- **Furbo con un piano = 3-30K:** muro della banca 30K, paracadute 14K, lastcar 7,5K, umbrella 5,9K, lemon 5,5K, skinny guy 5,1K, window 3,1K, coffee 2,8K.
- **Fatto famoso raccontato = 100-1.100:** hippo 0 (appena uscito), lawnchair 127, vasa 335, catspy 338, friday 823, clock 852, meat 1,1K, wrongway 1,1K. In coda ce ne sono ancora: conviene darli per ultimi e mettere davanti le storie col piano.
- Non sappiamo (servono Studio e il suo Chrome): "rimasti a guardare" di questi ultimi video.

## Che cosa ha `movewall` e gli altri no
1. Facce GRANDI: chi parla riempie 1/3-1/2 dell'altezza. Nei muti di ieri le persone erano 1/6.
2. Un oggetto spostato CON LE MANI, gia' nel fotogramma 0.
3. Chi non sa e' nello stesso quadro (la guardia che dorme).
4. Cartelli gialli enormi che dicono a che punto e' il piano (1 STEP, NIGHT 90): `plate()`.
5. Una parola di psicologia detta una volta (salami slicing; ora shifting baselines, misdirection).
6. Il finale rifa' la prima scena al contrario.
`border` e' costruito cosi' punto per punto; gli altri nove usano 1, 2, 4 e 6.

## Come si fa un paesaggio adesso (TRE STRATI, mai piu' prato e pini finti)
1. **Lontano = foto dipinta da Blender.** `python3 paper/city/scape.py <nome>` disegna un panorama di 200 gradi con Cycles (terreno vero, foreste, case, mare, nuvole) e lo salva in `paper/city/tex/sc_<nome>.jpg`. Circa 5 minuti l'uno. Pronti: hills, hills_n, alps, canyon, canyon_e, jungle, tropic, dunes, dunes_e, skylands, coast, cliffs, cliffs_n, peaks, peaks_n. Un posto nuovo = una funzione di 5-10 righe + una riga in `PLACES`.
2. **Vicino = `near(H, colore)`:** il terreno 3D che si scioglie nella foto. Sopra: `turf`, fiori, `rockM`, `firG`.
3. **In mezzo = 2-4 cose grandi e fatte bene** (casa, faro, albergo, piedistallo).
Nel film: `scape(img, "day|morn|eve|night|storm", { turn, at })` e' l'ambiente da dare a `shot`; `turn` gira la foto: PROVARE due o tre valori, la parte bella sta da un lato solo (in `statue` da 40 a -30 e' comparsa la citta'). `gain` colora la foto: con una sola foto di giorno si fanno anche sera e notte.
`roomG` stanza a listelli con finestra vera, `bedG` letto, `cam(x, z, D, yaw, y, h, fov)` inquadratura su una persona, `plate` cartello giallo.

## Inquadrature (causa di quasi tutte le correzioni)
- Altezza visibile = 0,85 D a fov 46, larghezza 0,48 D. Due persone: D 4,5-5; tre: 7. Una faccia che parla: D 2,5-3,5.
- La didascalia sta al 71%: la faccia sopra, mai li'.
- Cartello di due righe: largo 1,35 a D 4,5, y 2,55. Di una: y 2,7.
- Chi sta accanto a un tavolo va DAVANTI al tavolo (z piu' grande), se no sparisce mezza faccia.
- Un raggio di luce passa DIETRO le persone, se no le copre.

## Memoria e tempo (2 processori, 8 GB)
Mai due lavori insieme: Blender + film = il computer uccide uno dei due. Una fila sola (`/tmp/run.sh` che legge una lista: `pano x`, `film x`, `part film a-b`). Un film: 13 minuti; un panorama: 5.
