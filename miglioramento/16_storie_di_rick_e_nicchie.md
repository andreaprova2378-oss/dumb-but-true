# 16. Che storie racconta Rick (tutti i 35 short 3D, letti dal canale il 23/12 alle 17:33)
Prima fonte: titoli, data e views presi dal canale. Le nicchie le ho assegnate io a mano.
| nicchia | quanti | views in mezzo (mediana) | esempi |
|---|---|---|---|
| Usanze e lavori strani | 2 | 17,2 mln | The Job Nobody Wants in Japan 19,8 · Grave Bell 14,6 |
| Ingegneria "sbagliata" che funziona | 3 | 16,6 mln | Why Perfect Railroads Don't Work 36,2 · Roller Coasters 16,6 · Astronauts 1,3 |
| Vecchie invenzioni e trucchi di guerra | 6 | 11,2 mln | Ancient Jar 37,5 · Storm Oil 18,4 · Cart 12,0 · Flying Thunder 2,0 · WWI Tree 0,6 |
| Psicologia di tutti i giorni | 7 | 10,4 mln | Idea Zone 17,0 · Instinct That Makes You Crash 15,1 · Pink Cell 12,1 · Spike Effect 2,4 |
| Truffe, ladri, scappatoie | 9 | 7,1 mln | Gambling Window 17,0 · Cashiers 15,3 · Burglar 12,6 · Mine Salting 8,6 |
| Mondi inventati, "e se" | 5 | 4,0 mln | Teleportation 7,4 · Upload Your Brain 4,0 · Every Memory 0,7 |
| Lezione da libro di scuola | 3 | 0,35 mln | This Tree Hates You 1,1 · Painkillers 0,35 · Slot Machines 0,18 |

## Cosa le unisce
Non la nicchia: lo **scheletro**. In 6 short letti parola per parola:
1. Prima frase: qualcuno fa una cosa concreta che va contro il suo scopo (rotola una bomba che NON esplode; pianta un albero e le auto ci vanno addosso).
2. "You see," + una frase sola di contesto.
3. Uno che ride o comanda, e che poi paga.
4. Tre tentativi, ognuno piu' grosso.
5. Al 70-75%: "So how...? Well, it's called X". Un'immagine di casa (filo sul rocchetto).
6. Ultima immagine che chiude, taglio secco. Mai nomi, mai date.

## Due cose nuove e importanti
- **Dal 17 novembre Rick e' calato**: gli ultimi 5 video stanno fra 0,6 e 2,4 mln, prima quasi tutti fra 6 e 37. L'eccezione e' del 15/11 (15,1 mln). E l'albero finto della Grande Guerra, un trucco di guerra "segreto in piena vista", ha 576 mila views, mentre la psicologia uscita IL GIORNO DOPO ne ha 2,4 mln: 4 volte tanto. Un solo confronto, ma recente.
- **I "fatti strani veri" piu' famosi sono saturi.** Cercati su YouTube oggi: aquila spia 14 short in due settimane, ponte e soldati 14, banca del formaggio 14, palazzo girato 14. Quasi tutti sotto le 4.000 views. Tutti pescano dalla stessa lista. Unico colpo grosso: il ponte, 9,7 mln, 4 mesi fa (il primo).
- La folla che guarda in su: 3 short, 47, 4 e 545 views. Campo libero.
-> **Regola nuova, prima di scrivere: cercare la storia su YouTube Shorts. Piu' di 5 copie nell'ultimo mese = si cambia storia, oppure si inventa una storia nostra sopra un effetto vero** (Rick lo fa: l'albero e lo sceriffo sono inventati, l'effetto e' vero, 15 mln).

## Luce: cosa ha risolto il problema aperto
- Il sole va scelto PER INQUADRATURA: deve battere sulle facciate che si vedono e passare lungo una strada, non sopra un palazzo (il palazzo mette tutto l'incrocio in ombra). Se si guarda verso +z: `dir [-0.76, 0.56, -0.26]`; verso -z o dall'alto: `[0.22, 0.60, 0.77]`.
- Facce quasi bianche: l'ombra sulla testa e' passata da 0,68 a 0,36, e al tramonto `face` resta #fff6ec (prima le facce diventavano rosa).
- I gialli scuri diventano marroni: partire da un giallo chiaro (#ffdc66, taxi #ffd84a).
- Stanza vera dentro il palazzo vero: dalla finestra si vede la citta' fuori. Il muro invisibile (`gobo`) lascia entrare il sole solo dalla finestra.

## Il film che ne e' uscito: "The Empty Window That Stopped a City" (`paper/videos/window.js`, `window/`)
| giro | critico (Rick 8,3-8,9, stessi giudici) | cosa ha fatto salire il voto |
|---|---|---|
| 1 | 6,1 | prima stesura |
| 2 | 7,2 | sole scelto per inquadratura, pettegolezzi in tre luoghi, scritte vere su polizia e pompieri, casco bianco, finale fra la gente |
| 3 | 7,7 | lui cammina e SI FERMA, folla dall'alto che si gira a raddoppi, professore in due luoghi, cinepresa leggibile |
| dopo il 3 | vedi "Ultima prova" in fondo | nuca del professore (due persone su due ci vedevano un sorriso), coda del gatto, manifesti dietro la testa, cane in mezzo ai poliziotti, pecora in aria sulla parola giusta |

Dove siamo ancora sotto (critico, terzo giro): **rifinitura, mondo, luce**. "Una sola strada sotto un cielo vuoto fa da sfondo a 27 fotogrammi su 62; loro cambiano sempre posto, tempo e ora". Personaggi, battute e finale sono alla pari. -> Prossimo film: massimo 8 secondi in tutto nella stessa strada, almeno 3 cieli diversi (nuvole, pioggia, notte), superfici con piu' trama.

Spettatore (19 anni, telefono in mano): resta a 1 e a 3 secondi; stava per andarsene a 4,6 s ("la voce mi dice che non c'e' niente"), a 30 s ("sembra il finale") e a 49 s (la lavagna: "inizia la scuola").
Rimedi messi nel film, da ripetere sempre:
1. **La domanda che resta aperta.** A 5 secondi, mentre la voce dice "there's nothing up there", dietro il davanzale spunta una coda a strisce. Chi guarda sa una cosa che ne' la voce ne' i personaggi sanno: e' la nostra formula "segreto in piena vista". La coda ripassa dietro il professore proprio alla lavagna, il punto dove la gente se ne va.
2. **Un finto finale si copre col suono**: la sirena comincia sotto "Nobody noticed", 1,3 secondi prima che si veda la polizia.
3. **L'ultima immagine dura 1,5 secondi**, non 1: serve il tempo di vederla e di dire "ma era li' da prima?".

Misure del film finito (Rick tra parentesi): luce 49,9 (49,6), ombre 32,3% (32,6), contrasto 21,3 (20,3), colore 40,6 (46,5, ancora sotto), vita 4,30% (obiettivo 3,5), scatti 7 al minuto (obiettivo sotto 8), stacchi netti piu' colpi forti 36, volume -14,0 LUFS.

## Ultima prova sul film finito (44 fotogrammi a distanza uguale per ogni film, giudice nuovo)
Noi **6,8**; Rick 7,4 (albero finto) e 8,4 (sceriffo). Non si confronta con il 7,7 di prima: altro giudice e fotogrammi non scelti da noi, quindi piu' severo e piu' giusto. Non era del tutto cieca: il giudice ha riconosciuto il nostro film dalle note del progetto.
- Davanti all'albero finto su battute (8 contro 5,5), storia che si capisce senza voce (8 contro 6,5), finale (8 contro 5,5).
- Dietro di circa due punti su luce, mondo, inquadrature, rifinitura.

**Regole per il prossimo film, in ordine di valore:**
1. LUCE: una sola sorgente forte per luogo, ombre lunghe, un terzo del quadro nel buio. La strada di giorno e' illuminata tutta uguale sopra un asfalto grigio e piatto. Fotogramma migliore del film secondo il giudice: la stella in fiamme, "una luce, un punto da guardare, una battuta".
2. AZIONE: una storia con UN oggetto grande che si costruisce, si rompe o si apre, mostrato in cinque stati. I nostri stanno quasi sempre in piedi con le braccia lungo i fianchi.
3. CAMERA: mai due inquadrature frontali ad altezza petto di fila. In ogni scaletta: 2 da dentro qualcosa, 2 dal basso, 2 dall'alto, 2 facce a tutto schermo.
4. DURATA: 45-50 secondi, massimo 8 in tutto nella stessa strada.
