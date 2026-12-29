# 21. Natura viva (29/12 notte): perche' i due video mandati da Andrea sembravano piu' vivi, e gli strumenti per farlo
Riferimenti: due TikTok di @sticktaleyt (ponte di radici; fontane a scherzo). Misure (`misura_vita.py`): vita 4,8 e 6,4; tagli 3 e 8 in 70 s. I nostri della stessa sera: 2,0-3,3 e circa 30 tagli.
Cosa c'era da loro e non da noi, e lo strumento:
1. **Natura folta fatta di foglie vere**, non palle low-poly: `lush.js` `oakG bambooG leaves wood leafMat("round|thin|bloom")`, erba `turf(bladeG())` che copre i piedi, terreno `map: GROUND`.
2. **Acqua che corre** con schiuma, riva bianca, luccichii: `stream(P, s0, s1, meta' larghezza, waterMat({...}))`, `sea()` in `arctic.js`, cascate `fall` + `fallMist`, `splash rings cry`.
3. **Gambe e maniche vere**: `who.trousers skirt tunic sleeve shoes tint` (engine.js `dressLegs`), mani color pelle. `cross: 1` = seduto a gambe incrociate.
4. **Folla che reagisce**, ognuno col suo ritmo: `folk(n, seme, {...})` + `mob(S, t, lista, "laugh|gasp|watch|cheer|whisper")`.
5. **Un posto solo, camera che viaggia dentro**: `shot(..., [], run, { keys: [[[frase, parola], pos, look, fov], ...] })` = una ripresa lunga con piu' tappe. 15-19 inquadrature, non 30.
6. **Lo sfondo ha sempre 3 cose che si muovono**: fumo dai camini, uccelli, petali o polline, bandiere, barche.
7. **Luce chiara**: codifica con `eq=gamma=1.12:saturation=0.92` (non piu' 1.2/0.82).
Le foglie, l'erba e l'acqua scrivono alpha 0: `post()` non ci disegna l'inchiostro sopra.
Kit pronti: `east.js` (case con tetto curvo, porta della citta', ponte, carretto, bandiere, carpe, secchi, monete, sacchi), `valley.js` (valle con fiume in una riga, colori a scelta), `arctic.js` (mare, isola, iceberg, aurora, bandiere disegnate, barca, elicottero, foca, castori, diga di rami), `town.js` (quercia gigante, case di legno, staccionata, strada a nastro `roadway`, sega, panchina).
Film: `hook` (vita 4,5), `river` (3,2), `whisky`, `owntree`, `beavers`. Modello da copiare: `videos/hook.js`; per gli animali `videos/beavers.js`.
Trappole trovate: `metal` e `stone` hanno righe da mattoni (per pali e rocce usare `plaster`); chi sta in acqua va abbassato di 0,36 e con `rings`; parole larghe = calcolare la larghezza; braccia oltre 0,75 m dalla spalla sembrano pali; lettere davanti a chiome = z maggiore della chioma; pioggia = strisce (`rain` in owntree.js), non `flakes`.
