# 15. Luoghi, luce negli interni, recitazione fitta (23/12, 16:16-17:15)
## Misurato negli interni di Rick (8 fotogrammi)
Neri (luminosita' sotto 40) 3-30% del quadro, noi 0-4%. Un colore dominante per stanza, 3-5 oggetti grandi, il sole entra a strisce dalla finestra.
## Voti (sei giri, giudice nuovo ogni volta, accanto agli interni di Rick; ci hanno riconosciuti, quindi NON alla cieca)
| giro | noi | Rick | recitazione noi / Rick | luce noi / Rick | cosa era cambiato |
|---|---|---|---|---|---|
| 1 | 5,9 | 8,1 | 5,7 / 7,8 | 6,6 / 8,6 | stanza buia + sole a strisce |
| 2 | 6,4 | 8,4 | 5,8 / 8,2 | 6,7 / 8,8 | oggetti veri, volume sui busti |
| 3 | 6,5 | 8,2 | 7,2 / 7,6 | 6,8 / 8,6 | una posa ogni 0,2-0,4 s, mani sugli oggetti |
| 4 | 6,5 | 8,0 | 7,3 / 7,5 | 6,8 / 8,5 | sgabello, sole nel bagno, emozioni tenute |
| 5 | 6,9 | 8,2 | 7,6 / 7,4 | 6,6 / 8,7 | cartelli con battute, finestre con la citta' |
| 6 | 6,6 | 8,1 | 7,6 / 7,4 | 6,3 / 8,7 | lampade vere, meno teste |
| 7 | 6,8 | 8,3 | 7,3 / 7,8 | 6,3 / 8,8 | tolto il velo viola |

Il voto balla di +-0,3 da un giudice all'altro: contano solo la salita da 5,9 a circa 6,8 e la recitazione, ormai pari a Rick. La LUCE non e' mai salita: e' il prossimo problema. Dopo il giro 7 aggiunto il colore della stanza sulle facce: non rivotato.
## Strumenti nuovi
- `paper/gobo.js`: `gobo(S, centro, larghezza, altezza, { slats, cross })` = finestra di luce. Stanza buia + macchia di sole. `gobo.off()` a inizio atto. Sole 6-7, `hemi` 1,2-2,2 (piu' basso = nero illeggibile).
- `paper/city/places.py`: bagno, soffitta radio, mensa, interno furgone. Ogni stanza in due file: `_a` pareti (senza ombra) e `_b` mobili (con ombra). `kinds: { bulb: "tint" }` = lampade del loro colore.
- Personaggi: `phones` (cuffie), `rim` (bordo chiaro sulle braccia al buio), volume e colletto sul busto (automatici nello stile liscio).
- Esempio: `paper/videos/zz_places.js`.
- `env.lift` = colore dei neri (prima erano sempre viola: era QUESTO il velo su tutti i film). Legno caldo [.034,.018,.012], bagno [.010,.030,.036], notte [.006,.018,.040], citta' di giorno [.012,.014,.030]. In `bake` anche la tinta dell'ombra va scelta stanza per stanza.
- `env.face` = tinta della stanza sulle facce. `S.clean = true` = le strisce di sole non tagliano i personaggi.
- `lamp(S, 0|1, [x,y,z], colore, forza, raggio)`: lampada vera, due al massimo.
- `paper/signs.js`: `sign(S, ["TOP SECRET", "BATH"], posizione, w, h, { bg, fg, yaw })`. Finestre con la citta' fuori: `view()` in places.py.
## Regole
0. **Una battuta scritta per inquadratura**, sempre intera nel quadro, su un oggetto (scatola, targa, foglio). Il resto lo raccontano gli oggetti.
1. **Recitazione: una posa nuova ogni 0,2-0,4 s** nei primi piani, ognuna diversa in almeno tre cose (occhi, bocca, braccio, inclinazione); ma l'emozione PRINCIPALE si tiene 0,5 s. Due personaggi: uno agisce, l'altro reagisce 0,2-0,3 s dopo. Tre teste, non cinque.
2. Una mano deve sempre fare qualcosa a un oggetto vero (toccarlo, girarlo).
3. Mai due piatti, fogli o teste identici vicini: 4 varianti, altezze diverse, reazioni a onda.
4. Prima l'oggetto, poi il dettaglio: base, corpo, segno d'uso.
5. Ancora deboli: mensa (tavolo vuoto e chiaro) e furgone (troppo viola, serve luce calda da un lato).
6. Prossimo studio: la luce. Un sole solo, leggibile, che disegna muro e tavolo; pozze sotto i neon; lato in ombra netto sulle facce.
