# 15. Luoghi, luce negli interni, recitazione fitta (23/12, 16:15-17:20)
## Misurato negli interni di Rick (8 fotogrammi)
Neri (luminosita' sotto 40) 3-30% del quadro, noi 0-4%. Un colore dominante per stanza, 3-5 oggetti grandi, il sole entra a strisce dalla finestra.
## Voti (stesso confronto, giudici simulati diversi, fermi + 2 s di movimento della soffitta; ci hanno riconosciuti)
| | Rick | noi giro 1 | noi giro 2 |
|---|---|---|---|
| stanza | 8,3 / 8,3 | 5,8 | 6,8 |
| luce | 8,6 / 8,8 | 6,6 | 6,7 |
| oggetti | 8,4 / 8,6 | 4,8 | 5,8 |
| recitazione | 7,8 / 8,2 | 5,7 | 5,8 |
| totale | 8,1 / 8,4 | 5,9 | 6,4 |

Dopo il giro 2 la soffitta e' stata rifatta con 12 espressioni in 3,4 s e la mano sulla manopola: NON rivotata.
## Strumenti nuovi
- `paper/gobo.js`: `gobo(S, centro, larghezza, altezza, { slats, cross })` = finestra di luce. Stanza buia + macchia di sole. `gobo.off()` a inizio atto. Sole 6-7, `hemi` 1,2-2,2 (piu' basso = nero illeggibile).
- `paper/city/places.py`: bagno, soffitta radio, mensa, interno furgone. Ogni stanza in due file: `_a` pareti (senza ombra) e `_b` mobili (con ombra). `kinds: { bulb: "tint" }` = lampade del loro colore.
- Personaggi: `phones` (cuffie), `rim` (bordo chiaro sulle braccia al buio), volume e colletto sul busto (automatici nello stile liscio).
- Esempio: `paper/videos/zz_places.js`.
## Regole
1. **Recitazione: una posa nuova ogni 0,2-0,4 s** nei primi piani, ognuna diversa in almeno tre cose (occhi, bocca, braccio, inclinazione). 0,8 s con la stessa faccia = morto.
2. Una mano deve sempre fare qualcosa a un oggetto vero (toccarlo, girarlo).
3. Mai due piatti, fogli o teste identici vicini: 4 varianti, altezze diverse, reazioni a onda.
4. Prima l'oggetto, poi il dettaglio: base, corpo, segno d'uso.
5. Ancora deboli: mensa (tavolo vuoto e chiaro) e furgone (troppo viola, serve luce calda da un lato).
