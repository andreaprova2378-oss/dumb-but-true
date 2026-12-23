# 13. La citta' viva (23/12, pomeriggio)
## Materiale di Andrea
Due short di Rick studiati al fotogramma (spuntone sul volante; frode alle assicurazioni), un video di 10 minuti e il suo kit gratuito (31 short e 813 inquadrature misurate a mano). Il kit e' per Windows con scheda NVIDIA: da noi si usano i NUMERI, non il codice.
## Numeri da rispettare (misurati da altri su 31 short, controllati sui nostri file dove possibile)
- Inquadratura: mediana 2,1 s, piu' lunga 6 s; 24 cambi al minuto. Figura intera 35%, mezzo busto 30%, dettaglio 16%, viso 11%, aerea 6%.
- Inizio inquadratura: 39% movimento continuo, 27% dissolvenza, 26% taglio su un'azione.
- Camera: si muove, ATTERRA su quello che la voce nomina, e tiene. Il tempo che passa = quadro FERMO e la luce che cambia.
- Voce 3,71 parole/s, prima parola a 0,00 s, 12 parole nei primi 3 s, ultima parola 0,64 s prima della fine.
- "You see," nei 10 migliori su 10. 55-66 s: mediana 9,9M. Storie vere 9,9M, inventate 3,9M.
- Copie delle SUE storie: 0-1.922 views. Storie nuove nel suo stile: due oltre 6M. **Copiare il come, mai la storia.**
## Cosa fanno i due short (in breve)
| | spuntone | assicurazioni |
|---|---|---|
| gancio | un'idea assurda che sembra uccidere e invece salva | il gesto disonesto gia' in corso, "He slammed the brakes" |
| dubbio | "sei pazzo?" + un cartello che conta i giorni | funziona troppo bene, poi arriva quello tranquillo |
| posti | strada, taxi, notte in auto, ufficio, facciata, abitacoli | autostrada, prato, tramonto, garage di soldi, ufficio, piscina, pioggia |
| luce | giorno, notte, giorno | giorno, viola, notte, tempesta |
| finale | un gesto piccolo che riassume tutto | si scopre che e' nata la dash cam |
Niente nomi, niente date. Ogni frase ha un oggetto. Le facce cambiano a ogni frase. Le battute si leggono senza audio.
## Il nostro esercizio: "He Walked Backwards Into Traffic" (cartella corner/)
Storia vera (Hans Monderman, Drachten: time.com/archive/6683576/signal-failure, wilsonquarterly.com the-traffic-guru, bigthink.com/?p=48456). Incidenti: 36 in 4 anni prima, 2 in 2 anni dopo = da 9 l'anno a 1. Inventati: sindaco, ciabatte, sega, cartello che dice di guardare l'altro cartello, torta. Prima di pubblicare ricontrollare i titoli sul canale.
## Strumenti nuovi (riusabili)
- `paper/city/city.py` -> `city.bin`: incrocio + 4 strade di palazzi con finestre vere, tetti, scale, alberi, grattacieli; ombra morbida calcolata da Blender/Cycles nei vertici. 11 s.
- `paper/city/cars.py`: berlina, SUV, furgone con abitacolo vero, versione accartocciata (`_x`), ruote che girano. `garage.py`: officina con 9 posti. `rooms.py`: ufficio del sindaco e sala assemblee. `props.py`: semaforo. `tex.py`: texture e cartelli.
- `paper/world.js` (materiali: vetro, vernice lucida, finestre accese di notte), `paper/cars.js` (`car`, `place`, `drive` = guidatore con le mani sul volante, `inCar`, `limb`), `wide.js` (linee d'inchiostro lontane, niente vignetta, camera senza scatti).
- Un fotogramma: circa 1,4 s. Un film: circa 25 minuti.
## Voti (40 fotogrammi per film, nomi mescolati; giudici simulati, fermi immagine: movimento e audio NON giudicati)
| | spuntone | assicurazioni | noi, giro 1 | noi, giro 2 | noi, giro 3 |
|---|---|---|---|---|---|
| critico | 7,7 / 8,4 / 8,3 | 8,4 / 8,6 / 8,5 | 4,9 | 6,3 | 6,3 |
| resta dopo 1 s | 78 / 80 / 84% | 85 / 84 / 86% | 66% | 68% | 76% |
| arriva in fondo | 62 / 54 / 54% | 74 / 62 / 62% | 45% | 38% | 42% |

Attenzione: i giudici cambiano a ogni giro e leggono CLAUDE.md, quindi possono riconoscere il nostro film. Differenze sotto mezzo punto non contano. Dopo il giro 3 corretti torta tagliata, strada vuota all'arrivo della prima auto, pulizia delle strisce, macchia in officina: questa versione finale NON e' stata rivotata.
### Voto per voce, giro 3 (noi / migliore dei due)
personaggi 7,0/8,4 - mondo 6,4/8,7 - luce 7,2/8,8 - veicoli 5,8/8,7 - inquadrature 6,3/8,7 - luoghi 5,0/8,7 - gag 6,4/8,6 - finitura 5,7/7,9 - gancio 7,0/8,4
### Dove siamo sotto, in ordine
1. **Luoghi.** Circa 32 fotogrammi su 40 nella stessa via. Prossimo film: 6-8 posti veri decisi NEL COPIONE; mai piu' del 40% nello stesso posto. Se la storia vive in un posto solo, scegliere un'altra storia.
2. **Veicoli e oggetti grandi.** Scocche lisce, montanti aperti. Servono guarnizioni, maniglie, sporco, 3-4 modelli davvero diversi.
3. **Momento della verita' senza pericolo.** "The first car rolls up" era una strada vuota: ogni svolta vuole due cose che stanno per scontrarsi nello stesso quadro.
4. **Vuoto.** Soggetto alto almeno un terzo del quadro, qualcosa in primo piano.
### Cosa ha funzionato
- Il pericolo dentro il primo secondo (auto che inchioda a 0,95 s invece di 1,75).
- Il plastico sulla scrivania del sindaco: spiega la storia con una gag, senza parole.
- L'ultimo quadro che capovolge il primo (il sindaco ci prova e prende il palo).

## Voce
Impronte vocali: Rick con Rick 0,94-0,97; la piu' vicina di 290 voci del catalogo ElevenLabs e' "Mark - Normal" (WTUK291rZZ9CLPCiFTfh) 0,58: NON e' la stessa persona. Il canale dice che la voce e' di Rick; che sia AI non e' confermato (ovideo.io/resources/does-ricks-clips-use-ai). Non si clona.

## Rifare i modelli in una sessione nuova
I file .bin non sono nel repo. `cd paper/city && for f in cars props garage rooms eagle city; do python3 $f.py; done` (serve bpy, circa 1 minuto).
