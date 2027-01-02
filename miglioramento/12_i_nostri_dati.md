# 12. I NOSTRI dati veri (YouTube Studio, letti il 23/12 alle 12:50)
| video | uscito | views | restano (non scorrono) | visto in media | like / views engaged |
|---|---|---|---|---|---|
| Nobel nell'acido | 20/12 | 3.979 | 67,8% | 70% (0:47) | 51 / 2.100 = 2,4% |
| Aereo di Gimli | 19/12 | 1.548 | **68,7%** | 56% (0:37) | 25 / 840 = 3,0% |
| Topi | 21/12 | 1.430 | 64,2% | **80%** (0:36) | 10 / 779 = 1,3% |
| Jet Pepsi | 22/12 | 1.421 | 56,1% | circa 84% (0:46 su 55 s) | 19 / 659 = 2,9% |
| Balena | 22/12 | 1.304 | 61,5% | circa 75% (0:39 su 52 s) | 11 / 660 = 1,7% |
| Guerra del maiale | 21/12 | 1.251 | 60,2% | 68% (0:40) | 22 / 674 = 3,3% |
| Orso Wojtek | 22/12 | 1.153 | 56,4% | 0:29 | 14 / 578 = 2,4% |
Condivisioni: ZERO su tutti. Iscritti dal Nobel: 0. Quelli del 22/12 hanno meno di un giorno: numeri provvisori.
Metro: media nostra 62% restano. Fonti: sotto 60% va male, 70-90% e' la fascia dei migliori (studio Galloway 2023). Il primo video di un canale nuovo in stile Rick: 85% e 89% (vedi 06).
CAUTELA: 7 video sono pochi. Sono indizi, non leggi.

## Curva di chi guarda (% del video : % che guarda)
- Nobel   8:98 16:84 28:75 40:70 57:66 77:62 97:59
- Gimli   8:105 16:70 28:56 40:52 57:48 77:45 97:42
- Maiale  8:116 16:85 28:76 40:70 57:64 77:55 97:49
- Topi    8:115 16:102 28:88 40:83 57:80 77:78 97:69

## Cosa dicono
1. **Il buco piu' grande e' prima della storia: 4 persone su 10 scorrono via.** Da 62 a 80 vale piu' di qualunque ritocco grafico.
2. **I ganci peggiori sono quelli "da documentario"**: "In World War Two, a soldier..." 56%, "He saw a soda commercial..." 56%, "In 1859, America and Britain..." 60%. I migliori hanno un gesto o un disastro in corso: Nobel nell'acido 68%, jet senza benzina 69%.
3. **La seconda perdita e' fra 4 e 15 secondi: la spiegazione iniziale.** Gimli ha il gancio migliore, poi passa a "It's July, Flight 143, sixty-one passengers, gauges, one point seven seven": perde meta' del pubblico in 13 secondi. Quando il motore si spegne la curva diventa piatta: chi e' arrivato li' non se ne va piu'.
4. **Dopo un terzo le curve sono quasi piatte.** Un finale migliore serve per condivisioni e iscritti, non per tenere la gente.
5. **Il jet Pepsi e' la storia che tiene meglio chi resta (84%) col gancio peggiore (56%).** Il furbo con un piano funziona: gli mancava la prima frase.
6. **Zero condivisioni**: guardano, ma non hanno niente da raccontare a un amico. Domanda nuova prima di scrivere: "a chi lo manderesti, e con che frase?"

## La formula (versione 1, da provare)
**Un segreto in piena vista.** Nobel, l'unico uscito dal gruppo, ha una cosa che gli altri non hanno: noi SAPPIAMO dove sono le medaglie, i soldati no, e ci passano davanti. La domanda non e' "cosa succede?" ma "se ne accorgono?".
1. 0-3 s: gesto assurdo gia' in corso, con un oggetto grande. Niente data, posto, nome.
2. 3-8 s: chi non deve scoprirlo, e cosa rischia. UNA frase. Mai numeri.
3. 8-30 s: il nemico ci arriva vicino tre volte, sempre di piu' (e' anche dove si ride).
4. 30-45 s: l'incidente che scopre tutto + il meccanismo VERO, in un'immagine di casa.
5. Ultima immagine: la prima scena torna rovesciata. Taglio.
Prova del nove: (a) il fotogramma 0 fa chiedere "ma che fa?"; (b) lo spettatore sa qualcosa che un personaggio non sa; (c) c'e' una persona che perde qualcosa di serio; (d) si racconta a un amico in una frase.

| storia | a | b | c | d |
|---|---|---|---|---|
| Nobel | si | si | si | si |
| Paracadute | si | in parte | in parte | si |
| Golf | si | NO | NO (una palla) | si |
| Aquila | si | si | si | si |
-> **Il golf passa indietro.** Il paracadute (23/12) e' il confronto: gancio nuovo, voce e grafica nuove.

## Candidate col segreto in piena vista
| storia | gancio | segreto | vero? |
|---|---|---|---|
| **L'aquila che ascolta** | Every morning the ambassador told all his secrets to a wooden eagle | la cimice e' nel regalo dei bambini | VERO: 1945-1952, senza batteria, attivata da un fascio radio, scoperta anche grazie a un operatore radio britannico (spymuseum.org, nsa.gov, cryptomuseum.com, amusingplanet.com). Inventati: segretaria, vasca, orologio, coro finale. |
| Il cavallo di legno | Every day they jumped over the same wooden box, and the guards thought they'd gone mad | sotto la cassa si scava | VERO: Stalag Luft III, 1943, tre fuggiti (iwm.org.uk). Attenzione: Rick ha un tunnel di prigioniero (1,4M, debole). |
| La bomba di legno | They spent months building an airfield out of wood | il nemico sa tutto e aspetta che finiscano | LEGGENDA: testimoni ma nessuna prova certa (leadstories.com, airminded.org). Scrivere "as the story goes". |
Nessuna e' in REGISTRO, IDEE o nei 35 titoli di Rick raccolti.
Testo pronto: `prove/FINALE_aquila.txt`.

## Audio: trovata una causa dell'ovattato
- Voci ElevenLabs (5 provate, piu' il paracadute): le "s" sono 4-6 dB sotto Rick a 5-8 kHz, 3-10 dB a 8-12 kHz, 5-12 dB sopra 12 kHz. `clear()` alzava al massimo 5 dB. Aggiunta `air()` in paper/sound.py: porta le "s" al livello di Rick (scarto sotto 1,1 dB nelle prove).
- Altezza: Rick 184-198 Hz, Sebastian 158, Gregory 196, Akira 175, Jordan 163, PJ 152. Le 5 voci sono state mandate ad Andrea: sceglie lui.

## Prime ore del paracadute (pagina pubblica del canale, 23/12 alle 19:01)
| video | uscito | views adesso |
|---|---|---|
| Paracadute | 23/12 16:30 | 986 dopo 2 ore e mezza |
| Napoleone | 23/12 15:30 | circa 1.100 dopo 3 ore e mezza |
| Balena, Jet Pepsi, Topi, Maiale, Orso, Gimli | 19-22/12 | fra 1.100 e 1.500 |
| Nobel | 20/12 | 3.900 |
Quasi tutti si fermano fra 1.100 e 1.500: e' il gruppo di prova che YouTube da' a ogni short. Per capire se il paracadute lo supera servono "restano" e "visto in media" da YouTube Studio (li deve mandare Andrea: vidIQ ha finito i crediti, ne restano 3).

## Opinione di Andrea su `roof` muto (23/12, 23:00)
Gli piace, si va avanti con la voce. Difetti visti da lui: qualche scatto, strade con sfondo vuoto, omini che traballano anche quando non serve. Richieste: gambe piu' lunghe, personaggi piu' caratteristici, storie anche non storiche.

## 24/12 ore 11:35, pagina pubblica (7 iscritti, 11 video)
| video | uscito | views |
|---|---|---|
| Paracadute (`chute`, stile nuovo) | 23/12 16:30 | **5.500, il migliore del canale** (erano 986 dopo 2 ore e mezza) |
| Napoleone | 23/12 15:30 | 1.300 |
| Muro gigante | 23/12 | 1.000 |
| Lago | 23/12 22:30 | 1.200 |
Il paracadute ha superato il gruppo di prova (1.100-1.500), gli altri no. E' l'unico dello stile nuovo fra questi: buon segno, da confermare con `window`, `harbour`, `roof`. Servono ancora "restano" e "visto in media".

## Opinione di Andrea su `movewall` (24/12, 12:57)
"Questo mi e' piaciuto, bravo, continua cosi'" (storia inventata, furbo con un piano, finale che ricomincia; il gatto invece no). Per ora 2-3 video al giorno, sempre muto prima della voce. Se la storia non tiene incollati fino alla fine si cambia storia. ElevenLabs: quando finisce lo ricarica lui.
- `lastcar` (24/12), opinione di Andrea sul muto: "in generale bravo stai facendo passi da gigante"; da migliorare: chiesa sullo sfondo piu' dettagliata, panni stesi ancora 2D.
- **Studio, 24/12 18:15 (views):** chute 9.736, nobel 3.975, jet 1.562, Pepsi jet 1.475, rat tails 1.450, bunny 1.396, bear 1.270, whale 1.299, lake 1.265, pig 1.256, Fudai wall 1.072, emu 138 (just out), movewall 0 (just out).
- `letter` (24/12), opinione di Andrea sul muto: "buon video", si procede con la voce senza correzioni.
- `ladder` e `rope` (25/12), Andrea dopo i muti: "vai procedi a fare i due audio e metterli su github" (nessuna correzione chiesta).
- `whistle` (25/12), Andrea sul muto: "va bene ma ci sono un po' di bug, poi sempre scene frontali, vorrei piu' angolazioni e movimenti"; nell'audio vuole il fischio e i suoni tipici dei mostri. Mandera' nuovi video di riferimento.
- `plug` (28/12), Andrea sul muto: "non mi piace molto quando camminano, segnatelo per la prossima volta di migliorare la camminata, per il resto abbastanza bene".
- **Pagina pubblica, 28/12 19:13:** 34 iscritti, 37 video; muro della banca 30K, chute 14K, lemon 5,4K, "21 Skinny Guy" 5,1K, nobel 3,9K; ultimi: lastcar 374, wrongway 748 (appena usciti). Ora migliore secondo Metricool: circa le 16 (15-17).

- **Pagina pubblica, 30/12 13:20:** 38 iscritti, 42 video. Muro banca 30K, chute 14K, lastcar 7,5K, umbrella 5,9K, lemon 5,5K, rope 5,1K, whistle 3,3K, window 3,1K, coffee 2,8K, eggnog 2,2K. Fatti storici famosi quasi tutti 1-1,5K; storie inventate con un furbo e un piano 5-30K.
- **Metricool, 30/12 sera, visualizzazioni al giorno del canale:** 19/12 1.343, 20/12 3.932, 21/12 2.591, 22/12 4.232, 23/12 9.244, 24/12 18.148, 25/12 38.061, 26/12 16.915, 27/12 8.114. Iscritti guadagnati 21-27/12: 2, 5, 5, 13, 17, 12, 1. Per singolo video Metricool non da' i numeri (vuoti): servono Studio e il suo Chrome. Lettura completa in `23_paesaggi_e_scala.md`.

- **Studio, 2/1/2027 (28 giorni): 134.881 views, 45 iscritti, restano 71,4%, visto 78,3%.** Nuovi (restano / visto / views): lastcar 78,3/82,5/7.718 - nine 78,1/75,8/2.609 - window 75,8/76,5/3.145 - rope 75,1/89,9/5.168 - glue 73,6/74,5/3.411 - coffee 72,9/72,6/2.935 - umbrella 71,0/85,7/6.032 - lemon 70,1/77,6/5.513 - midnight 57,4/56,8/732 - whistle 54,5/66,7/3.312 - ladder 50,8/53,8/964 - lawnchair 37,0/63,2/377. Il muro non e' piu' vuoto: fra 70 e 78% si fanno 2,6-7,7K. Come leggerlo: Studio, Insight, Modalita' avanzata, tasto +, metriche "Ha continuato a guardare" e "Percentuale media visualizzata".

- Andrea, 2/1/2027: demoralizzato dai numeri piccoli, chiede se continuare; ok alla nicchia e al film `ceiling`.
