# Rick, misurato (22/12, dopo il video "Version 6" mandato da Andrea)
Metodo: **non chiedere "cosa manca?", MISURARE** noi e lui sugli stessi numeri, correggere la colonna piu' lontana, rimisurare. Se un difetto non va via: cercare la CAUSA.
Copiare bene il COME (luce, camera, ritmo, linee), mai il COSA (personaggi, set, storie, inquadrature).

| misura (6 video di Rick, 20 fotogrammi l'uno) | Rick | noi prima | noi ora (eggnog, 20 fotogrammi, prima dell'ultimo ritocco alle linee) |
|---|---|---|---|
| luce media | 49.6 | 54.3 | 51.6 |
| ombra % | 32.6 | 29.0 | 24.9 (era 19.1 nello stesso film) |
| terzo basso | 41.8 | 50.6 | 46.6 (era 55.6) |
| punti piu' chiari (p95) | 81.9 | 88.9 | 86.7 (era 90.8) |
| colore | 46.5 | 51.4 | 44.2 |
| **stacchi netti in un video** | **1-3 (uno ne ha 14)** | **33-35** | da fare |
| **durata media inquadratura** | **circa 4 s (misura del kit)** | **circa 1.5 s** | da fare |
| parole al secondo | 3.3-3.8 (kit) | 3.4-3.85 | ok |

`python3 agents/misura.py film.mp4` stampa la riga da confrontare con Rick. Farlo per ogni film.

## Gia' nel motore (vale da eggnog in poi)
Terzo basso in ombra, bianchi non bruciati, brillano solo le luci vere, facce a palla con ombra grigio caldo dalla parte opposta al sole, contorno sottile in alto a sinistra e spesso in basso a destra, sopracciglia a cuneo.

## Regia nuova (dal prossimo film da scrivere)
- **Una camera che viaggia, non 30 stacchi:** 10-14 scene per video, circa 4 s l'una; stacco solo se cambia luogo/tempo o per una battuta. Dentro la scena si passa da un personaggio all'altro con spinta avanti, allontanamento o arco.
- Il movimento ARRIVA sulla parola chiave; dura 0.6-1.3 s; parte morbido, massimo a circa 40%, poi si posa. Mai ferma: tra un movimento e l'altro (0.4 s) continua ad avvicinarsi piano.
- Circa meta' spinte avanti, un quarto allontanamenti che svelano qualcosa.
- Cambio di luogo: dissolvenza di 3-6 fotogrammi (da aggiungere al motore) al posto della frustata.
- Gancio: una frase, una contraddizione, SENZA anno all'inizio ("In 1806..." va spostato dopo).
- Arco: fa una cosa che sembra stupida -> ridono di lui -> peggiora -> aveva ragione -> chi rideva resta a bocca aperta. Crescere per tre. Chiudere 0.1-0.5 s dopo l'ultima parola.
Fonte: kit gratuito "animated-shorts-kit" v2 (non copiato qui: e' di altri e questo repo e' pubblico).
