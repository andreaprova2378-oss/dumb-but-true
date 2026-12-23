# 14. Strato di vita, facce che girano, auto nuove (23/12, 15:15-17)
## Misura nuova: `python3 agents/misura_vita.py film.mp4` (toglie il movimento di camera e conta cosa resta vivo)
| | vita % | mediana | scatti di posa al minuto |
|---|---|---|---|
| Rick, spuntone | 5,53 | 3,52 | 7 |
| Rick, assicurazioni | 3,77 | 2,71 | 5 |
| corner, prima | 2,46 | 1,41 | 25 |
| paracadute | 3,07 | 2,21 | 8 |
| esercizio zz_life (11 s, scena densa) | 6,44 | 6,09 | 0 |
| corner, dopo (stesso film, solo strato di vita e auto nuove) | 2,74 | 1,87 | 7 |
| zz_eagle (6 s, apertura dell'aquila) | 9,76 | 7,75 | 0 |
La misura e' nostra e grezza: conta pixel che cambiano, non se la recitazione e' buona.
## Cosa fa Rick (guardato a 12 fotogrammi al secondo)
1. La faccia scorre sulla testa tonda e la testa dondola sempre. 2. 3-5 espressioni in 2 secondi. 3. La camera attraversa il parabrezza in 0,4 s senza taglio. 4. Nelle auto lo sfondo corre sempre e si vedono le facce degli altri guidatori. 5. La battuta cresce in 0,3 s (montagna di soldi), poi la reazione si tiene.
## Strumenti
- `paper/live.js`, acceso da `wide.js`: molle su braccia, testa, sopracciglia; anticipo 5 fotogrammi; schiacciamento e rimbalzo; battito di ciglia; respiro; sguardo che si sposta ogni 1,4 s; passi legati ai metri; cappello in ritardo. Nei film si scrive solo la posa. `live: false` su un attore lo spegne.
- `beats(t, [[tempo, posa], ...])` in `videos/zz_life.js`: una espressione ogni 0,5-0,8 s. `ride(S, auto, t, chiavi)`: camera nello spazio dell'auto, da dentro a fuori.
- `paper/burst.js`: mucchio di fogli che esplode (una sola chiamata di disegno).
- `paper/city/cars.py`: fari, calandra, targa, righe del cofano posati sulla carrozzeria (`patch`, `seam`), montanti rotondi, ombra a terra.
## Regole per i prossimi film
- Mai cambiare posizione a un personaggio dentro un'inquadratura: o cammina o si taglia (il sindaco "teletrasportato" era uno scatto).
- Nessun secondo sotto vita 1,0 tranne le pause volute. Scatti sotto 8 al minuto.
- Almeno un passaggio di camera attraverso qualcosa per film.
## Regole di YouTube lette oggi (fonti secondarie concordi: vidiq.com, air.io, creatorpolicylog.com; pagina ufficiale non apribile da qui)
- Dal 1/2/2027 per la pubblicita' servono 1.000 iscritti + 20 milioni di views Shorts in 90 giorni (oggi 10) oppure 8.000 ore. Livello base: 500 iscritti + 3 milioni in 90 giorni.
- "Inauthentic content": niente soldi a video fatti in serie da un modello con lo stesso schema. Quindi scheletro, luoghi e finale sempre diversi: la regola "uno schema non torna entro 5 video" serve anche a questo.

## Da ricordare
- Lo strato di vita toglie gli scatti (25 -> 7) ma da solo NON porta la vita al livello di Rick: servono piu' cose che si muovono nella scena (traffico, folla, oggetti che crescono) e camera vicina.
- Clip brevi e dense hanno sempre numeri piu' alti di un film intero: confrontare film con film.
- Pannelli grandi in Blender: suddividerli (`nv`), se no l'ombra calcolata solo negli angoli li rende neri.
- Apertura dell'aquila pronta come prova: `paper/videos/zz_eagle.js`, modelli `eagle.py` e `embassy.bin` (in `rooms.py`). Da decidere con Andrea.
