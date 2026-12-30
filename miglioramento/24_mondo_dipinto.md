# 24. Mondo dipinto (30/12, 21:00-21:45)
Andrea, 30/12 sera, su `goldwall`, `gaps`, `dragonjar`: "un'immensa differenza visiva... i nostri sono molto brutti, qualita' scesa rispetto al video da 30K". E: "le nuvolette non mi sembra Rick le faccia, ne metti troppe e ogni tanto forzi".
**Visto:** 3 fotogrammi grandi per ognuno dei tre video di Rick (How Mine Salting Worked, Why Perfect Railroads Don't Work, The Ancient Jar): `https://i.ytimg.com/vi/<id>/oar1.jpg` (2, 3) nel browser. In MOVIMENTO non visti: nel browser del cloud i video non partono. Metodo di produzione: due articoli di Higgsfield che ricostruiscono lo stile (pubblicitari, NON detto da Rick).
## Che cosa ha lui e noi no
| | Rick (9 fotogrammi) | noi il 30/12 | da ora |
|---|---|---|---|
| superfici | pietra, assi, ghiaia dipinte, crepe e venature ovunque | macchie sfocate, colori piatti | texture dipinte (`agents/dipingi.py`) |
| fondo | un quadro dipinto, un po' sfocato | montagne 3D di blocchi | `drop()` |
| persone | testa TONDA, larga 1/3 del quadro, figura 60-70% dell'altezza | piccole, teste a pera | `setCast("stick", 2, true)`, D 3,4-4,7 |
| linea | prugna scuro, spessore uguale; mani = palline, piedi = trattino | nero, guanti, scarpe | uguale (`pure`) |
| luce | una calda (lanterna, sole) e ombra blu-viola | uguale dappertutto | lampada + `hemi` bassa |
| rumori scritti | 0 in 9 fotogrammi | uno a inquadratura | ZERO, al massimo uno per film |
| cartelli | dentro il mondo (striscione, cassa) | cartelli gialli volanti | solo su oggetti veri |
## Come si fa
Esempio da copiare: `paper/videos/zz_newlook.js` (11 s, tre luoghi). `paper/paint.js`: `skin(geometria, texture, metri, tinta)`, `drop(quadro, larghezza, posizione)`, `cut(ritaglio png, w, h)`. Immagini in `paper/city/tex/paint/`. Tenere le tinte quasi grigie: la texture ha gia' il colore. Le linee nere delle texture vanno schiarite verso il marrone, o coprono le persone. `stage(..., { grade: null })`.
Prompt che funzionano: "hand painted stylized game texture, animated movie, flat even lighting, highly detailed, <cosa>" con seamless; "painted animated movie background, no people, highly detailed, <posto>". Sbagliano: metallo, piastrelle, laccato (esce un disegno di palazzi), armi, lanterne (sfondo sporco).
## Ancora sotto Rick
Il drago e la rana sono ritagli piatti appoggiati (i suoi sono 3D): la camera non puo' girarci intorno. Vestiti con meno dettagli. Movimento non confrontato. Non votato da nessun agent.
