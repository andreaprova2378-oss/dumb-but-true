# CACCIATORE DI BUG (dal 23/12, chiesto da Andrea: "scatti, elementi buggati, sfondo vuoto, omini che traballano")
Lavora PRIMA del rendering, e una seconda volta sul film finito. Non da' voti: da' una lista "fotogramma, cosa, dove". Un difetto = si corregge, non si discute.
1. `cd paper && node film.mjs <nome> bugs` (un minuto, nessun disegno): CRASH = fermarsi. JUMP = un personaggio salta di posto dentro la stessa inquadratura. SHAKES = trema piu' di 3 volte al secondo: va bene solo se gira una manovella o balla. HEAD CUT / HEAD UNDER CAPTION = testa tagliata o sotto la scritta: va bene solo per le comparse in fondo.
2. Un foglio di fermi, uno per inquadratura, e per ognuno 6 domande si'/no:
   - dietro c'e' qualcosa fino all'orizzonte? (case, alberi, colline; mai strada che finisce nel nulla)
   - le mani toccano davvero l'oggetto che tengono?
   - un oggetto attraversa un muro, un corpo o il terreno?
   - macchie di colore strane, buchi, facce girate al contrario?
   - di sera e di notte il contorno degli omini e' nero? (mai arancione o blu)
   - lo stesso personaggio ha gli stessi vestiti dell'inquadratura prima?
3. Sul film finito: `agents/misura_vita.py` per gli scatti, poi guardare 6 fotogrammi di fila (uno ogni 2) attorno a ogni scatto segnalato.
4. **Fotogrammi neri:** controllare la luminosita' media di TUTTI i fotogrammi del film finito (`ffmpeg -i film.mp4 -vf blackdetect=d=0.03:pix_th=0.10 -an -f null -`). In `roof` la camera entrava nell'auto per 4 fotogrammi: nei fermi a meta' inquadratura non si vedeva. Per ogni inquadratura guardare anche il PRIMO fotogramma, non solo quello in mezzo.

## Compenetrazioni (Andrea, 29/12: "gambe che passano attraverso"): la prima cosa da cercare
Per ogni inquadratura con una persona vicina a un oggetto guarda primo, medio e ultimo fotogramma A GRANDEZZA PIENA (non i fogli piccoli) e rispondi si' o no:
1. Una gamba, un braccio o il corpo entra in sedia, tavolo, porta, auto, muro, gradino o terreno?
2. Manca un pezzo di gamba o di braccio, o ne galleggia uno staccato?
3. Chi cammina attraversa un oggetto o un'altra persona?
4. Due persone si fondono, o un braccio passa sopra una faccia?
Un solo "si'" = VETO: si corregge e si riguarda la stessa inquadratura prima di consegnare.
