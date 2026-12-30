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

# Secondo giro (30/12, 21:28-22:00)
Andrea: "meglio ma non ancora on point"; drago e rana "facevano schifo", anche perche' 2D. Livello che vuole per movimenti, grafica 3D ed espressioni: ItsDexExplains, "This Tunnel Kept Eating Trucks" (youtube.com/shorts/y4y1wfOIo3M).
**Visto di Dex (3 fotogrammi):** mezzo busto che riempie il quadro, contorno spesso, sulla faccia ombra viola-blu sfumata e guance, cappello con la maglia disegnata, oggetti 3D veri in primo piano (tazza, camion giocattolo su un tavolo), metallo che riflette, strada con curva e profondita'. **Rick, altri fotogrammi:** corpi inclinati, teste piegate, prati a fili d'erba, sole vero con ombre di oggetti fuori quadro, folle, didascalie Arial Black bianche.
In questo browser NESSUN video di YouTube parte (provato anche con altri, embed, anteprima): servono il suo Chrome collegato, una registrazione dello schermo, o vidIQ `vidiq_watch_shortform_content` (10 crediti a video, 20 gratis al giorno da mezzanotte UTC).
**Fatto:** (1) `agents/scolpisci.py`: disegno -> scultura 3D vera (rana e testa di drago ottime; botte e tazza no: il retro esce rotto, farle con le forme semplici). Disegni che riescono: un oggetto solo, pieno, di profilo o di tre quarti, sfondo grigio chiaro. `sculpt(glb, "car")` = metallo lucido. Girare verso la camera il lato disegnato, il retro e' molle. (2) Facce tonde: in `pure` occhi e bocca scivolano sulla palla con `look`/`lookY` (usare 0,8-1), ombra viola, guance. (3) Camera che gira di 25-35 gradi in ogni inquadratura, un oggetto grande vicino alla camera, un mezzo busto D 2,2-2,5. Vita misurata 5,0 (Rick 3,8-5,5).
**Manca:** trama sui vestiti, corpi inclinati e teste piegate, sfocatura di movimento, fondi con profondita' vera quando la camera gira molto.

# Da fare il 31/12 (Andrea, 30/12 21:56: "domani migliora"; i video di riferimento "se mai te li mando")
1. Se manda una registrazione: guardarla a 12 fotogrammi al secondo (camera, inclinazione dei corpi, durata delle pose, tagli) PRIMA di disegnare. Se no: `vidiq_daily_credits_claim` e poi `vidiq_watch_shortform_content` su y4y1wfOIo3M e TRUkQ1wbV2E (10 crediti l'uno).
2. Trama disegnata su cappelli e vestiti. 3. Corpi inclinati, teste piegate. 4. Sfocatura nei movimenti veloci. 5. Fondi a 2-3 piani, non un quadro solo.
6. Terza prova da 11 s in `paper/videos/zz_newlook.js`, il suo si', e poi `goldwall` intero.
