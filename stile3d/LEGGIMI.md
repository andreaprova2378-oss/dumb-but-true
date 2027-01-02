# Stile 3D "la porta": il cervello

Stile predefinito di Dumb But True, scelto da Andrea il 31/12/2026 dopo `door` ("praticamente perfetto per ora").
Omini piatti con contorno nero dentro un mondo 3D fatto in Blender. **Per un film nuovo basta questa pagina più `film/door.py`, il modello da copiare.**
Guardare prima `riferimento.jpg`: è il livello minimo.

## 1. Perché è piaciuto: da rifare ogni volta
1. **Si capisce al primo fotogramma.** Un omino, una porta rossa in mezzo al nulla, una moneta. Un solo oggetto strano, grande e colorato.
2. **Il furbo con un piano.** Lui è calmo e sorride a metà; gli altri ridono, poi ci cascano. Il perché ("You see, that winter...") arriva a due terzi.
3. **La cosa cresce a gradini:** un cliente, una fila, una collina piena, il re, quaranta guardie.
4. **Il finale rovescia l'inizio:** stesso oggetto visto da dietro, cartello "EXIT, 1 COIN", taglio. Nessuna morale.
5. **Regia:** 30 inquadrature in 59 s, un angolo diverso ogni volta e la camera sempre in movimento.
6. **Mondo pieno fino all'orizzonte:** erba vera davanti, castello, case e mulino in mezzo, colline, boschi e montagne azzurre dietro.
7. **Facce che recitano:** calma, dubbio, occhi enormi, sudore, vapore, urlo.

**Copiare la costruzione, mai la storia.** `door` è fatta, e `toll` ha la stessa idea: niente altri passaggi a pagamento.

## 2. Fare un film
```
pip install -q --break-system-packages bpy numpy   # Chrome e ffmpeg servono già al motore paper
cd stile3d
python3 film.py door mondi 01a && python3 film.py door fermi 01a:0      # prova: confrontare con riferimento.jpg
```
1. **Storia e copione** con le regole di sempre (`../CLAUDE.md`, `../agents/hook_master.md`, `../miglioramento/19` e `20`). 160-175 parole.
2. Copiare `film/door.py` in `film/<nome>.py` e scrivere le inquadrature: 25-30, circa 2 s l'una (24 fotogrammi al secondo).
3. `python3 film.py <nome> mondi` costruisce i mondi con Blender. Va rifatto per ogni inquadratura cambiata.
4. `python3 film.py <nome> bozza` disegna 5 fermi per inquadratura. **Guardarli tutti**, poi `fermi 05a:0,20,57` a grandezza piena dove una persona è vicina a un oggetto. Correggere.
5. `python3 film.py <nome> film` disegna tutto e scrive l'mp4 muto. Se si ferma, rilanciarlo: riparte dalle inquadrature incomplete.
6. Consegna come gli altri: film muto in `video-muti/` sul ramo `scorta`, parere di Andrea, poi la voce.

I file stanno in `/tmp/stile3d/<nome>/` (`w` mondi, `out` fotogrammi). Variabili: `OPERAI=2` lavori insieme, `NITIDO=1` nitidezza (1.25 è più fine e più lento), `LAVORO=cartella`.
Dopo una correzione cancellare i vecchi `out/<inquadratura>_*.jpg`, altrimenti "film" li considera già fatti.

**Tempi misurati il 31/12 sul PC di Andrea** limitato a 2 processori e senza scheda grafica: circa 2,3 s a fotogramma su due inquadrature intere (66 fotogrammi in 151 s), quindi circa 55 minuti per 1414 fotogrammi. I mondi: circa 15 s l'uno. Con i mondi, poco più di un'ora in tutto. **Mai provata l'unione finale con ffmpeg** (sul PC non c'è): controllare che l'mp4 si apra e duri giusto. **Nel cloud funziona (1/1/2027):** mondo 7-16 s, fermo 1-2 s, film intero di 1367 fotogrammi in 8 minuti, unione con ffmpeg riuscita, disegno uguale al riferimento. Serve solo il carattere delle scritte: `cd paper && npm install`.

**Con la voce:** dopo l'ok di Andrea si generano voce e tempi come sempre, si adattano i fotogrammi di ogni `shot` alle parole, si ridisegna e si unisce l'audio: `ffmpeg -i <nome>.mp4 -i mix.wav -c:v copy -c:a aac -shortest finale.mp4`.

## 3. Come funziona
| file | cosa fa |
|---|---|
| `film/<nome>.py` | la storia: per ogni inquadratura luogo, camera, attori, sottotitoli |
| `recita.py` | strumenti di recitazione: pose, camminata, parlato, folla, sottotitoli |
| `mondo.py` | i modelli 3D di Blender: ogni oggetto è una funzione |
| `scena.py` | monta un luogo con quei modelli e lo scrive in un file, senza disegnarlo |
| `figure.js` | disegna gli omini: corpi, vestiti, facce, cappelli |
| `motore.js` | disegna i fotogrammi nel browser, senza scheda grafica |
| `film.py` | il comando unico |

**Blender costruisce, il browser disegna.** Un film intero disegnato da Blender nel cloud richiederebbe ore. I colori sono quelli del film originale: la curva "Standard, Medium High Contrast" di Blender è misurata e messa in `motore.js`.

## 4. Un'inquadratura
```python
shot("02a", 30, "day",                                     # nome, fotogrammi, luogo
     [(0,  (1.15, -5.3, 1.0), (1.55, -2.2, 2.05), 38, 5),  # camera: fotogramma, posizione, dove guarda, obiettivo, inclinazione in gradi
      (30, (1.45, -5.1, 1.05), (1.66, -2.2, 2.12), 38, -3)],
     [A(.37, lambda f: (1.6, -2.2, 0),                     # attore: grandezza, posizione (x, y, altezza da terra)
        lambda f: spec(f, 2, "baker", "happy", "up", "laugh", [(0, "belly")], [(0, "belly")]),  # chi, occhi, ciglia, bocca, braccio sinistro, braccio destro
        280, sq=sq(0, 11, 22))],                           # nitidezza della figura, fotogrammi in cui si schiaccia e si allunga
     door=lambda f: 80, cap=[(0, "The baker laughs.")])    # porta aperta di 80 gradi, sottotitoli: fotogramma e frase
```
Misure in metri: x a destra, y in profondità, z in alto. La camera sta a y negativa e guarda verso y positiva. Solo nel luogo `back` sta a y positiva e guarda indietro, quindi **x a sinistra**.
Un omino con grandezza .37 è alto circa 2,3 m: faccia a z 1,9, piedi a terra. Re .41-.42, folla .355.

**Chi** (`spec`): `hero` (sciarpa verde, giacca gialla), `baker`, `king`, `guard` (lancia), `granny`, `v0`...`v5` paesani, `v6` il capitano, la nostra mascotte: un cameo in ogni film.
**Occhi:** `smirk` (palpebra a metà, la base), `dot`, `side`, `sideL`, `down`, `happy`, `wide`, `huge`, `squint`, `blink`. **Ciglia:** `cocky up angry flat`.
**Bocche:** `smirk smile flat frown o e a laugh grit scream`. Ogni voce può cambiare nel tempo: `[(0, "smirk"), (13, "huge")]`.
**Braccia:** `hip down out coin up high point mouth chin belly give push hold whisper cross low`; altre con `ARM.update(nome=(spalla x, y, gomito x, y, mano x, y))`.
**Extra di `spec`:** `talk=[(da, a)]` parla; `tw=tw(f, [(0, 0), (8, .8)])` gira la testa; `bk="1"` di spalle; `sw=ph(f)` sudore; `st` vapore; `sk="f4775c"` faccia rossa; `head=(x, y, gradi)`; `coin`, `bread`, `bw` carriola.
**Camminare:** `lg=walk(f)[0], by=-walk(f)[1]` con le braccia `swing(f)(-1), swing(f)(1)` e `tw="1.0"`; verso sinistra aggiungere `flip=lambda f: True`.
**Folla:** `queue(0, 38)` fila sul sentiero, `villager(i, (x, y))`, `guard(i, (x, y))`.
**Extra di `shot`:** `flash=True` lampo bianco, `shake=(da, a, .035)` tremolio, `yaw=-90` porta vista di taglio, `coin` moneta 3D che vola, `gate_open`, `lock`, `bread` per il castello.

## 5. I luoghi (`scena.py`)
| nome | cosa si vede |
|---|---|
| `day` | prato, sentiero di terra, castello, villaggio, mulino |
| `sunset` | lo stesso al tramonto |
| `village` | tramonto fra le case |
| `path` | sentiero a curve che sale sulla collina: file e cortei |
| `back` | il prato visto dall'altra parte, al tramonto |
| `castle` | davanti al portone |
| `night` | castello di notte, neve che cade, luna, stelle |
| `camp` `campnight` `campdawn` `spring` | la stessa cima con giorno di neve, notte, alba, primavera: accampamento, valle, villaggio sulla collina di fronte. Extra di `shot`: `town=False` senza villaggio, `tents=((x, y, misura, giro), ...)`, `fire=(x, y)` falò, `free=` metri senza sassi attorno al centro, `props=[("nome", argomenti...)]` qualsiasi modello di `mondo.py`, `cannon=(x, y, giro, alzo)`, `hat=False`, `yarn=(x, y, raggio)`, `threads=[(da, a, pancia)]` |

| `room` | dentro una casetta: pareti, zoccolo, trave, porta aperta sul sentiero. `props=[...]` arreda: `("upturned", "table", x, y, giro)` inchioda al soffitto, `("floored", "bed", x, y, giro)` appoggia a terra. Pronti: `table chair bed rug stepladder nailbox chandelier shelf clock painting`. Camera y da -6,3 a -5,6, soffitto a 3,9: teste e martelli sotto 3,8 o il soffitto li taglia. Omino nuovo `banker` (cilindro), martello `hm=(x, y, gradi)` |

| `roomeve` `roomdark` | la stessa stanza di sera e a candela spenta. `leaf="shut"` porta chiusa, `"mv"` porta che si muove (`doorleaf`) |
| `yard` `yardset` | davanti alla casetta, giorno o tramonto: porta aperta a x -2,5, sentiero fino alla camera |

**Un film nuovo vuole almeno 2 luoghi nuovi**, altrimenti i video sembrano tutti uguali. Un luogo nuovo = un nome in più in `SCN` e un ramo in più nella parte "luci e fondale" di `scena.py`.

| `snowtown` `snowdawn` | la via del villaggio nella neve, giorno o alba; in fondo la collina col nemico (`enemy=False` lo toglie) |

**Oggetti che si muovono:** `mv={"nome": ("funzione di mondo.py", (argomenti), lambda f: None oppure (posto, giro, grandezza))}`. `None` = non si vede. Così il cappello si gonfia, la palla rotola, il muro si rompe (`08`, `13`, `14b`, `04b` di `knit.py`).
**Cadere:** `rot=lambda f: gradi` nell'attore, gira attorno ai piedi. Chi cade a destra va messo più lontano di chi sta a destra, altrimenti si vedono solo gambe.

## 6. I modelli (`mondo.py`)
Pronti: `castle(x, y, s)`, `house(x, y, s, muro, tetto)`, `windmill`, `tree(x, y, s, colore)`, `hedges`, `birds`, `cloud`, `ground`, `grass`, `flowers`, `faraway()` (tre file di colline coi campi, boschi, due file di montagne), `text` per i cartelli.
La porta con cardini, il lucchetto, la catena e i pani sono in `scena.py`: copiarli per l'oggetto protagonista nuovo.

Neve e lana (`knit`): `cannon`, `knitted(profilo)` maglia con i punti veri, `yarn` gomitolo, `tube` + `sag` filo, `pine`, `tent`, `snowhouse`, `balls`, `wheel`. Muro di neve `snowwall`, cartello `signpost`, cannone aperto `cutcannon`, corda a maglia `knitrope`, palla dell'esercito `armyball`, `flame`, `puff`, `crate`, `bird`. Omini: `general`, `soldier` (guardia verde; `wl="hsk"` cappello, maglione, calzini di lana, `c` sciarpa; `ns="1"` senza lancia), `sd=(x, y, gradi)` spada, `to=(x, y, a)` torcia, `kn=(x, y, a)` ferri in mano, `bd=` vestito, `sh=` colore dello scialle.

**Mattoni per costruirne altri:** `box(x, y, z, larghezza, profondità, altezza, materiale, smusso, contorno, rotazione)`, `cyl`, `ball` (anche schiacciata con `sq`), `lathe` (oggetti torniti: torri, vasi, bottiglie), `mesh` (forma libera), `ink(oggetto, spessore)`, `mat(nome, colore, noise=.12, wood=True)`.

Regole che rendono belli i modelli:
- **Contorno nero su tutto:** 0,014-0,03 sugli oggetti vicini, 0,05 sul castello, 0,16 sulle montagne. Lo spessore cresce con la distanza.
- **Mai un colore piatto:** `noise` 0,10-0,18 sulla pietra e sulle foglie, 0,14-0,30 sul legno con `wood=True`.
- **Mai un cubo nudo:** smusso 0,02-0,05, poi pezzi piccoli sopra. La porta è telaio, gradino, 8 pannelli, pomelli e una sfera d'oro.
- **Il castello** è fatto di torri tornite che si allargano in cima, merli, tetti viola a cono, mattoni sparsi a caso, finestre accese, bandiere, rocce sotto. Era la cosa che ad Andrea non piaceva quando era piatto.
- **Profondità:** ogni fila lontana sfuma verso il colore del cielo (`hz(colore, quanto)`: colline 0,10, 0,30, 0,50; montagne 0,22 e 0,45).
- **Erba:** decine di migliaia di fili veri davanti a ogni posizione della camera, scuri alla base e chiari in punta, con fiorellini.
- **Oggetto protagonista:** il colore più forte del film, usato solo per lui.
- Gli oggetti sono sempre 3D. Piatti solo persone, scritte ed effetti.
- Materiali: solo quelli fatti con `mat`, `vcol_mat`, `ink_mat`, `shade_mat`. Altri nodi di Blender non arrivano al motore.

## 7. Luce e colori
| | cielo dal basso in alto | sole | ombre a terra |
|---|---|---|---|
| giorno | d8f3ff, 8fd6f5, 3f9fe0 | fff0d0, forza 4 | 1f3a28 |
| tramonto | ffd27a, ff9a5a, 7a4a9a | ffbe78, forza 4,4 | 3a2030 |
| notte | 4a68b4, 22397c, 0c1436 | c4d6ff, forza 2,6 | 16204a |

La notte è blu, mai nera: il contorno degli omini deve staccare. Un film usa giorno, tramonto e una notte.
Niente ombre vere sugli oggetti: solo la macchia morbida a terra, che segue la forma dell'omino.

## 8. Regia: la ricetta delle inquadrature
- **Mai due angoli uguali di fila.** Esempi in `film/door.py`: dal basso `01a 02a 04`, volo dentro l'oggetto `01b`, dall'alto `01c 08b`, dal suolo alla gru `05a 06a 10`, vista di taglio `02b 05c 13c`, sopra le spalle `03a 13a 14c`, primo piano su una reazione `03c 07c 14b`, carrellata di facce `05e`.
- Primo piano: camera a 3-4 m, obiettivo 42. Mezza figura: 5-6 m, 38-40. Campo largo: 8-17 m, da 5-11 m di altezza.
- Inclinazione da 2 a 9 gradi nelle battute; schiacciamento `sq` a ogni gesto forte; lampo su 4 stacchi in tutto.
- Primo piano sulla faccia ogni 3-4 inquadrature. Mai più di 3 secondi senza qualcuno che reagisce.
- Faccia sopra la scritta (la scritta è al 70% dell'altezza, 1-2 parole, minuscola).
- Chi non è il soggetto si muove poco. Un gesto grande per inquadratura.

## 9. Controlli prima di consegnare
1. Primo, medio e ultimo fotogramma a grandezza piena: nessuna gamba, mano o testa dentro oggetti o persone.
2. Le mani toccano davvero quello che tengono.
3. Nessuna inquadratura vuota, neanche per mezzo secondo.
4. Cartelli e facce interi anche alla fine del movimento.
5. L'ultima immagine è il primo fotogramma rovesciato.
6. Confronto con `riferimento.jpg`: se è più vuoto o più frontale, si rifà.

Nel `door` disegnato da Blender un fotogramma (`05e`, il 32) ha mezza figura nera: con questo motore non succede, ma i fotogrammi si guardano tutti.

**Difetti rimasti in `door`, da non copiare:** in `11a` e `11c` l'inquadratura è vuota mentre la nonna è dentro; in `12` i pani stanno sospesi sopra le mani.

**Trappole trovate con `knit`:**
- L'inclinazione della camera gira gli omini attorno ai piedi: 10 gradi spostano la faccia di 37 cm. Nei primi piani massimo 4, e si ricontrolla il quadro.
- La scritta sta al 70%: la cosa da guardare (calzini, mani, filo) va sopra, quindi la camera guarda più in basso di lei.
- Tenda raggio 1,25 x misura: chi sta davanti deve stare più avanti di così, altrimenti il telo gli taglia la faccia.
- Chi non tiene la lancia in mano non deve averla (`sold` lo fa da solo).
- Un generale di spalle sembra senza faccia: meglio partire dalle mani e salire fino al viso (`15b`).
- I tempi vengono da `knit/voice/words.json`: con la voce vera si rifà solo quel file e le inquadrature si spostano da sole. `PAUSE` = silenzi da tagliare anche nella voce.
- Voce vera (2/1): le durate cambiano fino a 20 fotogrammi. I gesti scritti a fotogramma fisso restano indietro: legarli alla parola (`CH = at(23) - at(22)`), poi `mondi` da capo, perché le pose stanno dentro i mondi.

**Novita' e trappole di `ceiling` (2/1/2027):**
- **Camera capovolta:** inclinazione 180 nella camera e `spin=True` nell'inquadratura: il mondo gira e le persone restano col mondo. Appeso al soffitto = `rot=lambda f: 180`, altezza 3,93, `shadow=False`. Capovolto, destra e sinistra si scambiano.
- **Carponi** = `lg="k"` con `by=1.50` e braccia `grip` o `ground`: col corpo solo abbassato sembravano sepolti. Ciuffi d'erba da stringere: `("tuft", x, y, misura)`.
- Omini nuovi: `banker`, `boss`, `cop`, `bguard`; `np=` giornale, `pp=` foglio OUT!, `hm=` martello; occhi `upw` guardano in su.
- Camera dal basso: la testa dell'omino viene avanti anche di 60 cm. Cio' che gli cade in faccia (`pillow`) va a y -1,0, non a -0,3.
- Un soffitto guarda in giu' e diventa grigio: dargli luce propria (`own=` in `planks`).
- Chi minaccia deve ARRIVARE: nel primo fotogramma lontano sul sentiero, non gia' alla porta.
- Due inquadrature di soli oggetti di fila annoiano: in una delle due ci vuole una faccia.
- Revisore (sonnet) prima delle correzioni: gancio 7, chiarezza 6, immagini 7, finale 5. Da li' sono nati il cuscino in faccia, i piedi inquadrati, le gambe piegate. Non rivotato. Vita 5,15, 33 tagli.

## 10. Prossimi passi, uno per film
Luoghi e oggetti nuovi; corpi più diversi fra loro; camminata migliore; oggetti toccati con le mani; inquadrature un po' più lunghe con la camera che viaggia, come fa Rick.
**Dopo ogni film scrivere qui:** cosa ha detto Andrea, il modello nuovo aggiunto, la trappola trovata. È così che la chat successiva parte da un livello più alto.
