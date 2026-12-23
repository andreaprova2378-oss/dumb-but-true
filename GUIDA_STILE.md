# Dumb But True: guida di stile (studio di 6 Shorts di Ricks Clips, 19/12/2026)

Video studiati: The Ancient Jar That Warned an Empire (36.7M), Why Perfect Railroads Don't Work (35M),
The Job Nobody Wants in Japan (19.7M), Why Sailors Carried Storm Oil (18M), Why Cashiers Keep Winning
The Lottery (14.2M), What If Humans Invented Teleportation? (7.4M). Copioni completi: ref/transcripts.

## Numeri misurati
- Durata 54-65 s. Voce dal primo fotogramma, nessuna intro, nessun outro, nessun "iscriviti".
- Velocità voce 3,2-3,4 parole/s (il nostro Gimli: 3,33, ok).
- Volume -14 LUFS, dinamica 1,8-3,1 LU (molto compresso). Il nostro: -14,2, ok.
- Un solo narratore maschile, voce media (~160 Hz) ma molto espressiva: recita le battute dei personaggi
  con intonazione diversa, stessa voce. Musica presente ma sotto la voce (~125 bpm nel video della nave).
- Sottotitoli: 1-2 parole alla volta, minuscolo con punteggiatura, bianco, bordo nero sottile, carattere
  bold arrotondato, ALTEZZA ~70% dello schermo, dimensione ~70 px su 1080 (i nostri erano 128: troppo grandi).
- Immagine cambia ogni 1,5-3 s (ogni frase ha la sua inquadratura), quasi mai tagli secchi: movimenti di
  camera, flash, voli attraverso la scena. Saturazione media 0,36-0,64, colori complementari forti
  (arancio/blu, viola/giallo), molte scene notturne e tramonti.

## Copione: la formula vera (6 su 6)
1. GANCIO = un'azione assurda di "He" (senza nome) nella prima frase, oppure "Imagine..." / affermazione
   impossibile. MAI una data all'inizio ("In 1983" è sbagliato), MAI nomi propri o aziende.
2. DERISIONE: qualcuno lo prende in giro con una battuta tra virgolette ("You're making soup?",
   "Hey, it's the toy guy"). 1-3 battute di dialogo per video, recitate dal narratore.
3. ESCALATION: il protagonista insiste, la tensione sale, arriva il momento peggiore.
4. "You see," = la spiegazione vera (a volte usato già all'inizio per dare il contesto).
5. PARAGONE QUOTIDIANO quando c'è fisica: "Ever blown on a bowl of soup?".
6. FINALE: colpo di scena secco, il video finisce sull'ultima parola. Nei video "Imagine" finisce con una
   domanda al pubblico ("would you still step inside?") = molti commenti.
- Schema più forte (3 su 6): DERISO -> HA RAGIONE. Altri: furbo che viene beccato, "what if", stranezza
  di un paese.

## Immagine: cosa cambiare rispetto al nostro Gimli
- Più primi piani: i personaggi occupano metà schermo, non piccoli in campo lungo.
- Ambienti ricchi e pieni di oggetti, luci colorate (notte blu, tramonto, lampade calde), non prato piatto.
- Reazioni esagerate: faccia che diventa viola con fumo dalle orecchie, occhi a spirale, sudore.
- Personaggi riconoscibili dal costume (cappello da cuoco enorme, baffi, tricorno).
- Bocca che si muove quando un personaggio parla.

## Il nostro tocco (per non essere una copia)
- Il capitano mascotte compare in ogni video (cameo).
- Occhi un po' più grandi e contorno colorato al posto del nero: da decidere con Andrea.

## Storie: già provate (da rifare col nostro stile) e nuove
Provate:
- The Jar That Hid Two Nobel Prizes (6,4M su un canale da 33K): chimico scioglie le medaglie d'oro nell'acido
  mentre i nazisti perquisiscono il laboratorio, poi le ricostruisce.
- Il carro che misurava i chilometri da solo (Cina antica), il carro che indicava sempre il sud.
- La sveglia ad acqua di Platone.
- Le case antiche raffrescate senza aria condizionata.
Nuove (schema deriso -> ha ragione / furbo beccato):
- Le navi dipinte a strisce zebrate: un pittore deriso dagli ammiragli salva le navi dai sottomarini.
- Il cuoco con i limoni: tutti ridono, l'unica nave senza marinai malati è la sua.
- Il villaggio che si salvò fingendo un'epidemia: due medici fanno risultare positivi i test, i soldati
  hanno paura e non entrano.
- Perché le case di Amsterdam pendono in avanti (il gancio per i mobili).
- Il soldato che continuò a combattere 29 anni nella giungla perché nessuno gli disse che era finita.

## Aggiornamento dopo il video 3 (19/12/2026, studio fotogramma per fotogramma)
Cosa rende Ricks riconoscibile e cosa abbiamo adottato nel motore:
- Personaggi: testa grande, rotonda e BIANCA (non color pelle), corpo corto a botte, gambe e braccia come
  bastoncini neri lunghi, faccia con pochi tratti. -> build "stick" + skin "#f7f4ee" (toon.ts).
- Costumi che dicono subito chi è: parrucca bianca a riccioli (esperti), tricorno (capitano), corona (re),
  berretto (marinai). -> cappelli nuovi "wig", "tricorn", "crown" in toon.ts.
- Obiettivo grandangolare (60-72 gradi) con la camera BASSA e VICINA: la faccia occupa metà schermo e dietro
  si vede tutto l'ambiente in prospettiva. Prima usavamo 38-44 gradi: immagine piatta.
- Rabbia = faccia viola + nuvolette di vapore. Confusione = occhi a spirale. "HA!" e "?" che saltano fuori.
- Notte blu con luna e stelle, tramonto con il disco del sole: preset luce "night" aggiunto (lights.ts, grade.ts).
- Mare con onde disegnate, nebbia nelle scene drammatiche, lampi bianchi di 1-2 fotogrammi nella tempesta.

## Aggiornamento video 4-5 (20/12/2026) — dopo le recensioni dei due spettatori virtuali
Recensioni in /home/claude/review (review_viewer.md, review_critic.md). Cambi applicati al motore:
- NIENTE tagli netti dentro un atto: ogni atto è UNA camera che si muove tra punti chiave (eiffel/story.ts pathAt),
  nuova inquadratura ogni ~2 s senza tagliare. Tra un atto e l'altro: whip pan (rotazione veloce + sfocatura CSS).
  Obiettivo: <= 10 tagli al minuto (Ricks 2-7, noi eravamo a 54).
- Niente dissolvenze incrociate (sembravano doppie esposizioni sbiadite).
- Bocca che si muove sulle frasi tra virgolette, sincronizzata con le parole della voce (cast.ts talk()).
- Un'espressione nuova a ogni frase, mai un sorriso su una frase triste.
- Luci pratiche con alone (lampioni, candele, lampadario) + bloom; una palette per atto.
- Oggetti vicinissimi alla camera (tavolini, pali, grano) sfocati in primo piano.
- Spiegazioni DENTRO la storia (pannelli FAKE/REAL nella stanza), mai mondi a parte tipo "macchina sul prato".
- Testi pop dentro la fascia sicura, ridotti per stare nella carta (fxBang adatta la misura).
- Voce a 1.08-1.12x (3.2-3.4 parole/s, come Ricks).

## Aggiornamento 4 (Pig War = 7.0/10, il migliore finora; Ricks 8.6)
Funziona (tenere): pop di testo in screen-space centrati e adattati al 78% della larghezza (POPS in story.ts, componente Pops nel .tsx) -> zero testi tagliati; fuoco DOF per atto sul soggetto (Act.focus); sole basso/laterale per atto (Act.sun) invece del mezzogiorno piatto; finale = primo piano del "vincitore" con gag + etichetta (maiale angelo "CASUALTIES: 1", coniglio col bicorno).
Prossime correzioni (critico + spettatore, in ordine di impatto):
1. Copione: niente data o nome proprio nella prima frase; il soggetto buffo in campo dal fotogramma 0; un paragone quotidiano.
2. Escalation = movimento: truppe che marciano dentro, navi che entrano, cannoni che arrivano; dopo ogni numero una FACCIA che peggiora; mai piu' di 3 s di folla larga.
3. Personaggi di profilo/3/4 che si fronteggiano, si sporgono, indicano, scuotono i pugni (non tutti frontali).
4. Una mossa di camera firma per atto (pull-back sull'arrivo, orbita sul capo, match-cut oggetto->tomba).
5. Mai una parola-azione su un fotogramma sfocato/fumo che copre tutto (es. "shot it" coperto dal fumo).
6. Controllo oggetti d'epoca (bandiere giuste, coccarde, navi a vapore vs a vela) prima del render.
7. Citazioni tra virgolette solo se sono parole reali; altrimenti niente virgolette.
Costi ElevenLabs: voce ~6 crediti/parola + trascrizione Scribe ~275 per video.

## Aggiornamento 5 (Wojtek 6.2/10, ~48-53% stimato dallo spettatore)
- Se la battuta e' una rivelazione ("He was a bear"), NON mostrare il soggetto prima: inquadrare la cassa/le gambe e scoprire la faccia sulla parola.
- Ogni storia ha bisogno di un conflitto/pericolo e di qualcuno che dubita; finale con "dopo" (es. zoo di Edimburgo).
- Oggetti pesanti devono avere peso (piegarsi, camminare lento, polvere).
- Ambienti: tende "a piramide" sembrano Egitto -> tende a capanna; nave = scafo con volumi, non un muro bianco.
- Mai fotogrammi sfocati su un luogo chiave (Monte Cassino era sfocato): lo stabilisci con un campo NITIDO.

## Aggiornamento 6 (Rat Tails 6.4, primo ciclo completo della casa degli agent)
- L'oggetto-protagonista (la coda) deve essere GROSSO e leggibile: 1.5x, mai vicino alla bocca.
- Il finale deve usare il vero colpo di scena storico se esiste ("un anno dopo arrivò comunque la peste"); non tre "X: 1" di fila.
- Ogni video: 1 battuta tra virgolette vera o chiaramente drammatizzata + 1 paragone quotidiano.
- Identità del luogo: costumi e architettura d'epoca riconoscibili (elmetti coloniali, cappelli conici, cartelli francesi).
- Scena 4-8 s (subito dopo l'hook): mai un ambiente buio con figure piccole -> primo piano luminoso.
- Audio: mix senza saturazione, normalizzazione LRA=7 per arrivare davvero a -14 LUFS.

## Aggiornamento 7 (The Soda Jet 6.8, spettatore 52-57%: il migliore finora)
- Hook che funziona: fotogramma 0 = l'oggetto della promessa a TUTTO schermo (TV con il jet e "7,000,000 PTS"), poi pan veloce (1,5 s) sulla faccia scioccata. Tenere.
- Il prop-eroe in primo piano con una battuta vera in un fumetto ("SURE BEATS THE BUS!") e' il momento piu' forte: un fumetto nel mondo + la parola nel sottotitolo.
- Finale con il vero colpo di scena (700,000,000 + "JUST KIDDING"), niente "X: 1": i recensori lo preferiscono.
- Schermi/cartelli dentro la scena: carta "fixed" (non billboard), altrimenti il testo si taglia contro la cornice (world.ts, FxPlace.fixed).
- Cartelli con testo: quad con UV 0-1, mai boxGeo (ripete la texture: "SODA CO.SODA").
- Mai piu' di 2 s di "lettura" (foglio + lente): mostra SUBITO il numero chiave grande, poi spiegalo.
- Un solo set per piu' della meta' del video stanca: max ~40% del tempo nello stesso ambiente.
- I pop non devono sovrapporsi a cartelli della scena: inquadrare il cartello intero o toglierlo da quell'inquadratura.
- Transizioni whip: nessun fotogramma tutto sfocato con una parola sopra; nessun pan che si ferma su un tavolo vuoto.
- Audio: loudnorm a una passata resta ~1 dB sotto: mix.py ora alza di 1,1 dB + limiter (mix14.wav = -14,2 LUFS).

## Aggiornamento 8 (21/12/2026) — dati veri + nuovo stile di carta
- Curva di Gimli (57% visto in media): da 1.09 a 5 s crolla a 0.62 a 15 s, poi quasi piatta. Si perde la gente quando, dopo l'hook, la storia RIPARTE con nomi, luoghi, numeri e figure piccole.
- Quindi, secondi 4-15: continua l'azione dell'hook; un secondo personaggio obietta entro 5 s; il protagonista rifiuta; il disastro/pericolo entro 10-12 s. Niente campi larghi con figure piccole, nomi, date, tratte.
- Fotogramma 0: faccia grande + oggetto-eroe gigante dietro, poi la camera arretra e rivela.
- Forma piu' forte: qualcuno insiste/rifiuta -> tutti ridono -> aveva ragione.
- Il narratore non si ferma mai (pause di 0,16 s); un solo silenzio voluto, sulla battuta ("And then... nothing happened").
- Le parole-numero in giallo/rosso in alto (label) solo quando la voce le dice.
- Testo e sottotitolo mai sopra gli occhi di un primo piano.

## Aggiornamento 9 (Giant Wall 7.15, spettatore 60%: il migliore finora)
- Hook: dopo "tutti ridevano" mostra per 1 secondo il pericolo ("until the ocean came"): promessa chiara entro 3 s.
- Il momento clou va sulle FACCE grandi, con il pericolo dietro; mai coprire l'impatto con la schiuma e lasciare i personaggi minuscoli in basso.
- Il mondo deve seguire la voce: "dodici anni" = cantiere che cresce, non un muro gia' finito. Lo stesso personaggio tiene lo stesso oggetto-firma (casco giallo) finche' non cambia eta'.
- Una scena di due persone che parlano: massimo 2-3 s senza un grande cambiamento; il pericolo si vede gia' dal primo fotogramma.
- Rispondi alla domanda ovvia dello spettatore (onda 66 piedi, muro 51: perche' ha retto? "the wall broke the wave").
- Un luogo/anno solo verso il finale ("one afternoon in 2011"): da' verita' senza frenare l'inizio.
- Sottotitolo mai sopra bocca/occhi nei primi piani: abbassa il punto di mira della camera.

## Aggiornamento 10 (Umbrella 7.2, spettatore 57%) + parere di Andrea (21/12)
- Andrea: suoni, frequenze e ambientazione molto meglio; NON convinto dai pupazzi (provare meta' video con gli stickman); la voce gratuita e' la cosa peggiore.
- Stessa strada e stesso asse di camera per meta' film: stanca. Minimo 3 luoghi davvero diversi (interno, tetto/alto, primo piano di un dettaglio). Cambiare solo il colore del cielo non basta.
- Un film ha bisogno di un'attesa ("arrivera' l'onda?"): i ganci comici partono meglio, ma l'attesa tiene fino in fondo. Il culmine va negli ultimi 15 secondi.
- Oggetto lanciato gia' in volo nel primo fotogramma. Effetti (stelle, BONK, cappello) solo al contatto.

## Aggiornamento 8 (The Bat Bomb 6.5, spettatore 51-56%: NON migliore di Soda Jet)
- Spiegazioni (12-24 s: tetti, bomba nel cielo, paracadute) senza nessuna faccia = calo. Regola: mai > 3 s senza un personaggio che reagisce; il dentista/protagonista deve restare in scena mentre si spiega il piano.
- Il soggetto occupa almeno 1/3 dell'inquadratura: niente paracadute piccolo, sciame a puntini, pipistrello finale minuscolo. Per "MILLIONS"/"1,000" riempire lo schermo di animali grandi e luminosi.
- Vietati i primi piani che diventano astratti (serbatoio che riempie lo schermo, fuoco su un muro scuro): ogni oggetto in fiamme deve essere riconoscibile dalla sagoma (hangar ad arco visto di 3/4).
- Il pop del colpo di scena arriva SULLA parola chiave ("burned down"), poi 1 s fermo; non alla fine della frase.
- Funziona (tenere): oggetto buffo + faccia + pop a frame 0; il frigo pieno di pipistrelli addormentati; porta buia con occhi gialli + "OOPS."; lettera in scena al posto di una persona reale.
- Tecnica nuova: se si rigenera la voce dopo aver fatto le scene, warp.json + warpF in Bats.tsx rimappa i tempi frase per frase (nessun ritocco ai tempi delle scene).
- Render: 14 min per blocco da 200 frame con 2 worker (~70 min per 57 s): lasciare tempo.

## Aggiornamento 11 (Dagen H 7.0, spettatore 55-59%: bonus 22/12, pupazzi)
- Funziona (tenere): la ripresa dall'alto con tutte le auto che strisciano insieme + gente che si tiene la testa (il momento migliore); un personaggio-cornice che apre e chiude il finale (carro attrezzi annoiato "MONDAY" -> BONK -> "FINALLY!"); folla con cartelli NO! + leva gigante "anyway".
- Auto senza tetto (cabrio anni '60): il guidatore si vede sempre. Inquadratura verticale stretta: per due auto muso a muso riprendi dall'alto-dietro lungo la strada, mai di lato (di lato i guidatori escono dal quadro).
- Il conflitto (cosa succede di assurdo) va detto e mostrato entro 1 s, non a 4,5 s.
- Mai lo stesso set con lo stesso asse di camera per piu' di ~4 s (6,8-15,6 s sulla stessa strada = punto di swipe).
- Il pericolo si vede SULLA parola ("poking" = auto che arriva in faccia), non dopo.
- Cartelli in scena: controlla l'ULTIMO fotogramma di ogni avvicinamento (si tagliano a fine push-in). Scritte d'impatto (BONK!) meglio come pop a schermo, mai cartelli 3D durante una panoramica.
- Numeri/dati: fisici (un mucchio che cala, un contatore), non un grafico fermo.
- Render motore di carta: 1503 frame in ~11 min con 2 worker; per correggere un pezzo basta cancellare out/<name>_v.mp4.parts/<k>.mp4 e rilanciare (riprende il resto).

## Aggiornamento 11 (notte 21-22/12: Whale 7.3 / 61%, Marathon 7.2 / 59%, Mailed Kids 7.2 / 61%, Lake 7.3 / 61%)
- Voce: Kokoro am_fenrir 1.12, la gratuita piu' vicina alla vecchia ElevenLabs. Scelta sui numeri, non a orecchio.
- La storia conta piu' del disegno: forma vincente = "uno avvisa -> nessuno ascolta -> conseguenza che torna su di lui" (balena), oppure lista di matti con un filo che ritorna alla fine (maratona: il postino che dorme arriva quarto), oppure disastro con attesa (lago: 55 minatori ce la fanno?).
- Oggetto protagonista in 3D di carta (balena, macchina, treno, vortice) + personaggi 2D: e' il nostro stile, tenerlo. Sagoma riconoscibile SUBITO (coda alzata, bocca, occhio a X).
- Fotogramma 0 = faccia umana grande + disastro dietro. Mai personaggi sospesi senza terreno sotto i piedi.
- Secondi 4-13: niente anno + spiegazione con figure ferme. Se serve la data, qualcosa cade/si rompe gia' sulla prima parola.
- Dopo la battuta migliore restano al massimo 2 colpi brevi (balena: tolti sepoltura e una frase sui gabbiani = 3 s in meno).
- Oggetti davanti alle facce: errore piu' frequente (cartelli sul bancone, mappa, neonato, bottiglie, nastro del traguardo). Cartelli tenuti SOPRA la testa, oggetti sotto il mento.
- L'etichetta grande in alto non deve coprire striscioni/cartelli della scena; il sottotitolo sta a y 1360: niente testo importante li'.
- Una mano deve toccare l'oggetto che versa/tiene.
- Musica diversa per ogni film: surf-funk (balena), ragtime (maratona), banda con tuba e clarinetto (bambini), zydeco (lago).
- Tecnica: il render parte da 8 pezzi separati. Le texture dei materiali vanno impostate a OGNI fotogramma (whale: occhio diventato un quadrato bianco nei pezzi 4-5). Guardare sempre <name>_sheet.jpg del film finito, non solo i fermi immagine.
- Tecnica: `pgrep -f nome` dentro uno script trova se stesso: usare il numero del processo.
- (22/12 08:27) Andrea: lo stile "carta" non gli piace, vuole la finitura di Rick. Confronto con i fotogrammi: a noi mancavano contorno nero spesso, sfondo sfocato, testa sfumata a palla, colori saturi. Tutto risolto nel motore con `clean.js` (nessuna scena da rifare): prima di cambiare i contenuti, guardare la FINITURA.
- Vasa 7.1 / 58% sui fermi (prima delle 10 correzioni e del nuovo stile): il test con 30 uomini parte gia' in movimento; niente due inquadrature uguali (nave da dietro) di fila.

## Aggiornamento 12 (Coffee 7.3, spettatore 57-59%: bonus 22/12, stickman, stile liscio)
- Funziona (tenere): set in sezione "casa delle bambole" (due stanze a colori opposti, arancio caffe' / verde te', muro in mezzo) con la camera che scivola da una all'altra; la lista di morti a sorpresa (dottore, l'altro dottore, il re) con lapidi che spuntano; il fantasma col cerchio nel finale "coffee, or tea?" (domanda al pubblico). Calendari che volano + orologio che gira + mucchio di caffettiere = "aspettarono anni" senza parole.
- Una morte/caduta (o il colpo di scena) va in primo piano, al centro, grande almeno meta' quadro, sottotitolo NON sopra il corpo. Il re che cade piccolo in un campo largo perde la risata.
- Nei due-personaggi niente comparse che spuntano dietro le teste: fuori quadro o sfocate.
- Una regola detta due volte (caffe' 3 caffettiere / te' 3 caffettiere) e' un punto di swipe: la seconda volta in <= 1 s (split-screen o whip), non una scena intera.
- Fotogramma 0: gia' in movimento (versare, lanciare), mai un due-personaggi fermo.
- Tecnica: un fotogramma sfocato in un foglio a intervalli fissi spesso e' solo il whip di 5 fotogrammi: controllare i fotogrammi vicini prima di "correggere".

## Aggiornamento 13 (Jack 6.9 / 52%, Robot 7.3 / 52% sui fermi, prima delle correzioni; chat 22/12)
- Oggetto e parola devono coincidere: se la voce dice "ha perso le gambe", nessun piede in vista (`noLegs: 1` nel personaggio). E' un errore di fatto, non di stile.
- Chi usa una leva la deve TENERE: braccio verso la leva + mano disegnata davanti (`paw()` in jack.js).
- La prima inquadratura di una sorpresa (babbuino che guida il carro) parte dal soggetto in primo piano, poi si allarga. Mai il contrario.
- Stanze: orologio, mappa, lampada, pianta (vedi `office()` in jack.js) prima della revisione, non dopo.
- Film con un solo oggetto al centro (robot): ogni azione ripetuta (tre imbrogli) da un lato diverso, con luce diversa; una tappa fuori (piazza) rompe la stanza unica.
- "Butta tutto a terra": 24 pezzi che restano sul pavimento + uno verso l'obiettivo.
- Mai fumo o biglietti davanti a una faccia o a una scritta.
- Tecnica: una texture con la stessa chiave deve avere sempre lo stesso disegno (ogni pezzo di render riparte da zero).

## Aggiornamento 14 (Lawn Chair 7.4 / 58-60%, ciclo 22/12 pomeriggio, stickman, stile liscio)
- Funziona (tenere): un OGGETTO-FIRMA in 3D che resta in scena quasi sempre (sedia + 45 palloncini colorati): ogni luogo nuovo e' leggibile subito. 7 luoghi diversi (cielo, cortile, ufficio, cabina, torre, strada al tramonto, museo) e luce che va giorno -> tramonto -> notte.
- Le due priorita' di R10 hanno funzionato: fotogramma 0 = faccia grande gia' in movimento (nuvole che cadono) + "3 MILES UP!" entro 1 s; colpo di scena ("dropped the gun") in primo piano centrato con l'oggetto che cade davanti alla faccia.
- Evento che riguarda una citta' (blackout, esplosione): mai solo il campo lungo. Una sola inquadratura con la faccia E il cambiamento insieme (Larry nei fili in alto, finestre grandi accese sotto che si spengono di colpo sulla parola).
- Battuta "di passaggio" (jet che passa): il soggetto deve essere gia' nel quadro sulla prima parola e attraversarlo in 1-2 s, non in 0,2 s.
- Il colore del protagonista va controllato in ogni set: con la luce o i "vestiti bruciati" il berretto rosso diventava marrone = sembra un altro.
- Sopra la spalla di un personaggio (cabina): la nuca al bordo del quadro, mai al centro (copre tutto).
- Tecnica: `rod(a, b, r, col)` per corde/fili/gambe 3D; `putRig()` con palloncini nascosti uno per uno per gli spari; Larry seduto = carta con `noLegs` + gambe 3D sul sedile. Per rifare un pezzo: cancellare parts/<k>.mp4 (6-7 = ultimi 12 s) e rilanciare: 3,5 min.

## Aggiornamento 15 (Wrong Way 7.3 / 56% sui fermi, prima delle 8 correzioni; chat 22/12, prima voce ElevenLabs a pagamento)
- Voce recitata: battute corte fra virgolette ("No." / "No!" / "NO!") danno al film tre inquadrature diverse e una scala di rabbia. Scrivere il copione pensando a chi parla, non solo al narratore.
- OGGETTO-FIRMA con finestra: l'aereo 3D ha il finestrino laterale con la faccia dentro (`inPlane`), cosi' ogni volo ha una faccia. Nascondere i pezzi che passano davanti (`strut`, `far`).
- Due stanze che tornano = luce diversa ogni volta (`env` come funzione del tempo: ufficio verde -> tramonto -> inverno per "tre anni").
- Cartelli e testi: larghezza visibile = circa 0,55 x distanza (fov 56). Controllarli SEMPRE al primo e all'ultimo fotogramma dell'inquadratura, perche' la camera si avvicina.
- Prati e strade vuoti = "manca dettaglio" per il critico: 150 fiori, quadri e orologio alle pareti, folla su tre file costano una riga ciascuno.
- La nebbia grigia e' un punto di uscita: alba viola/arancio + luci di pista.

- 22/12 (video "Version 6"): misurare, non chiedere pareri. Numeri e regia nuova in agents/RICK_MISURE.md. Difetto numero uno: troppi stacchi (33-35 contro 1-3).

- 22/12 sera: cartello di lato = tagliato in ogni primo piano. Cartello SOPRA la testa, su un palo alto (samoa) = sempre dentro.
- 22/12 sera: se il personaggio corre, la camera deve partire con lui (stesso `ramp`), altrimenti esce dal quadro in 3 fotogrammi.
- 22/12 sera: un oggetto astratto (la linea del cambio di data) diventa una cosa che si puo' afferrare: una corda con le boe, tirata a mano.

## Notte 22-23/12: studio (dettagli in miglioramento/)
- Oggetti e stanze da Blender (`paper/blender/things.py`), mai piu' scatole. Mucchi enormi veri.
- Personaggi nell'ombra della scena; faccia `dead()` di base, occhi spalancati 1-2 volte per film.
- Per ogni film almeno: una sopra la spalla, una dall'alto, un dettaglio enorme, un omino piccolo in un mondo grande.
- Primo piano sempre occupato (erba, banco, casse); soffitto nelle stanze.
- Frasi lunghe e legate, zero "!", spiegazione in una sola immagine, ultimo quadro che paga, nessuna morale.

## 23/12 pomeriggio: la citta' (dettagli in miglioramento/13_sessione_citta.md)
- Geometria 3D vera con ombra calcolata da Blender (paper/city/), auto con abitacolo e mani sul volante. Voto 4,9 -> 6,3 contro 8,3-8,5 di Rick.
- Il limite adesso sono i LUOGHI (6-8 per film, decisi nel copione) e il dettaglio delle auto, non i personaggi.
- Oggetti grandi in mano: carta separata (`tool()`), dentro il disegno del pupazzo vengono tagliati.
- Primo piano con sfondo lontano: usare `near` nell'act, se no il personaggio va fuori fuoco.
- Strato di vita acceso da `wide.js`; facce che scorrono sulla testa; camera che passa attraverso qualcosa; battuta che cresce in 0,3 s. Dettagli in miglioramento/14_vita_e_auto.md.

## 23/12 sera: "La finestra vuota" (window), da 6,1 a 7,2 in due giri di critico
- LA PAROLA SULLA FACCIA: la didascalia sta fissa al 71% dell'altezza. In ogni primo piano occhi e bocca vanno SOPRA quella riga: abbassare il punto guardato dalla camera (`target y`) finche' la parola cade su collo o petto. Controllare i fermi CON la parola accesa.
- Terzo basso vuoto (strada, prato) = difetto. Si riempie con una battuta, non con comparse: il piccione della finestra che becca l'hot dog caduto, davanti alla sagoma di lui che non c'e' piu'.
- Spiegare un effetto che cresce: una sola inquadratura dall'alto, nuche che si girano a 1, 2, 4, 8, 16. Meglio di quattro campi medi uguali e meglio di un grafico.
- STORIA MUTA: il gatto perduto si vede 4 volte e la voce non lo dice mai; l'ultimo fotogramma lo paga. E' il motivo per riguardare e per commentare. Voto del finale 8,5, pari a Rick.
- Una cosa importante per la svolta mai scura su scuro: cinepresa grigia, non nera, contro la stanza blu, e la stessa inquadratura tenuta fino alla parola che la spiega.
- "Che non c'e'" = la cosa sparisce e resta il tratteggio bianco (la recinzione, l'uomo che se n'e' andato). Tratto spesso con bordo scuro, se no si perde sul giallo.
- Cartello al bordo: controllare primo E ultimo fotogramma ("SOLD OUT" perdeva la S perche' la camera si avvicinava).
- FOLLE: chi sta fermo ora si disegna una volta sola e non a ogni fotogramma (`evict` in `engine.js`): da 3-4 secondi a 1,2 per fotogramma e meta' memoria. Quindi: comparse con `live: false` e pose da un elenco corto.
- RENDER: `FAST` (acceso da `wide.js`) = FXAA al posto di MSAA, meta' tempo e stessa qualita'. 2.080 fotogrammi in circa 25 minuti. Mai disegnare fermi mentre girano i 2 lavori: 8 GB non bastano, il sistema uccide un Chrome e il lavoro resta appeso senza errori (controllare con `dmesg | tail`).
- NUCA DI UN CALVO: una mezzaluna sottile sembra un sorriso, con le ciocche parallele sembra una dentiera. Calvo solo in cima, capelli pieni fino al collo, colletto e cucitura della giacca (fatto in `engine.js`).
- LA CODA: un particolare che vede solo chi guarda, messo mentre la voce dice il contrario, e ripetuto nel punto dove la gente se ne va (la spiegazione).
- FINTO FINALE: se una frase suona come l'ultima, il suono della scena dopo deve gia' essere cominciato.
- UN'INQUADRATURA CAMBIATA NON E' UN RENDER: `node film.mjs <nome> part <da> <a> pezzo.mp4`, poi `python3 paper/join.py finale.mp4 mix.wav 0.mp4@0 ... pezzo.mp4@<da>` (dove si sovrappongono vince l'ultimo). Un minuto invece di venticinque.

## 23/12 sera: il porto di lampadine (harbour)
- Il pericolo si vede dal fotogramma 0: gli aerei davanti alla luna stanno gia' nell'inquadratura quando lui accende la luce. Senza, a muto era "un uomo che accende un interruttore".
- Se la voce elenca tre cose (cartone, lenzuola, lampadine), tre primi piani di 0,6 s, uno per parola. Il campo largo non le fa leggere.
- Due posti uguali = due cartelli (REAL, FAKE) gia' presenti prima che la voce lo spieghi.
- Notte: colore della nebbia = colore dell'orizzonte, altrimenti si vede una riga nera sul mare. Viste dall'alto: nebbia spenta.
- Il buio prima della battuta finale deve mostrare ancora il volto e la folla: un secondo di nero sembra la fine del video.
- Per la prossima volta: piu' gesti (vita 2,2% contro 3,5% voluto) e meno pose di fronte a mezzo busto.
