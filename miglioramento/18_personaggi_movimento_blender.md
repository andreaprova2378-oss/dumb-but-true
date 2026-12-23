# 18. Personaggi, movimento, Blender, agent utili (sera del 23/12, dopo i commenti di Andrea su `roof`)
## Le gambe e il personaggio di Rick (guardato sulle copertine della sua pagina, non sui film: nel browser i suoi short non partono)
- Andrea ha ragione: testa circa un terzo dell'altezza, busto circa 28%, gambe 40-45%, sottili, con piedi piccoli. Noi eravamo al 26% di gambe; ora 35% con `setCast("stick", "long")`.
- NON usa sempre lo stesso personaggio: stessa testa bianca e stesso corpo, ma cappello, capelli, vestito e oggetto nuovi in ogni storia. Quindi per noi: stesso stile, protagonista nuovo ogni film, un segno forte e unico (berretto rosso), comparse vestite per il loro mestiere.
- Le sue facce sono quasi sempre calme, a palpebre basse. La faccia esagerata vale di piu' se e' rara.
## Il guardaroba (`paper/engine.js`, foglio di prova `paper/videos/zz_cast.js`)
`top`: shirt, vest, overalls, uniform, blazer, gown, knit (piu' suit e apron di prima). `trim` = secondo colore. Cappelli nuovi: bobby, square, beanie. `wrap: [c1, c2]` sciarpa, `freckles`, `beard`. Regola: tre persone nello stesso quadro = tre vestiti e tre forme di testa diverse.
## Muoversi solo quando serve
- Un personaggio fermo resta vivo con OCCHI, un respiro piccolo e uno sguardo, non dondolando il corpo. Tenere la posa, poi un gesto netto.
- Chi non e' il soggetto dell'inquadratura si muove poco: se si muovono tutti, non si guarda nessuno.
- Nel motore: con "long" il dondolio e' al 30%, lo sguardo cambia ogni 2,3 s, nessuno marcia sul posto senza `kick: 1`. Salti di gioia: 2-3 e poi fermi (`hop` in roof.js).
## Sfondi
Nessuna strada che finisce nel vuoto: due file di case in fondo, lontane, chiuse alle estremita', poi colline e alberi (`far()` in `paper/city/roof.py`). Il controllo e' la prima domanda del cacciatore di bug.
## Blender: spigoli consumati
Ogni oggetto fatto di scatole sembra cartone. `wb()` in `paper/city/kitp.py` = stessa chiamata di `Geo.box`, ma con lo spigolo smussato e piu' chiaro, come vernice consumata. Primi oggetti: cassa, botte, cassaforte, lampione, panchina, cabina, poltrona (`python3 kitp.py`, foglio `videos/zz_kit.js`).
## Agent utili
1. Ordine: ricercatore e hook master PRIMA di disegnare. In `roof` sono arrivati dopo e meta' delle inquadrature e' stata rifatta.
2. Nuovo: `agents/cacciatore_bug.md`. Il critico vota l'insieme e non vede i difetti piccoli che Andrea vede subito.
3. Un voto da solo non serve: chiedere sempre "le 3 correzioni che cambiano di piu', con il numero del fotogramma".
## Esercizio: aeroporto (`paper/city/airport.py`, prova `videos/zz_airport.js`, immagine `immagini/aeroporto_prova.jpg`)
Due luoghi in un file: sala bagagli col nastro e corridoio lungo 60 m. Tutto con `wb()`. Cosa ha funzionato: finestre alte accese, travi ripetute (la profondita' si vede), zoccolo di colore diverso, lampade in fila, un tappeto rosso che porta l'occhio in fondo. Da fare se diventa un film: soffitto della sala (ora si vede il cielo), nastro che gira davvero, cartelli dei gate, un aereo fuori dalla finestra.
Trappola: i materiali validi sono solo quelli di `SRC` in `world.js`; un nome sbagliato ferma il film con "PAGE Event". "metal" ha le righe da saracinesca: per il metallo liscio usare "plain".
Tempo vero di questa sessione: circa 50 minuti (23:05-23:54), in parte mentre girava il rendering.
