# Studio del 22/12 sera (Andrea: "dobbiamo studiare meglio prima di fare altri video")
Fermi tutti i video nuovi finche' Andrea non dice di ripartire.

## 1. Audio ovattato: era vero (agents/misura_audio.py)
Contro 6 video di Rick, media: 120-250 Hz -6 dB (corpo), 4-6 kHz -5 dB (presenza), oltre 12 kHz -9 dB (aria); e il nostro audio era MONO puro. La causa parte gia' dall'mp3 mono a 128k di ElevenLabs.
Corretto in `paper/sound.py`: `VOICE_EQ` sulla voce, base musicale leggermente larga. Resta scoperto: aria sopra i 12 kHz (nell'mp3 non c'e'). DA CONFERMARE CON L'ORECCHIO DI ANDREA (prima/dopo mandato). I video gia' consegnati NON sono stati rifatti.

## 2. Oggetti brutti: Blender come OFFICINA, non per il film
- `pip install bpy` funziona (Blender 5.3, senza scheda video). Un cubo a meta' risoluzione: Cycles 9,6 s, Eevee 89 s -> un film intero (1.350 fotogrammi) sarebbe ore: NO.
- SI per gli oggetti: `paper/blender/kit.py` (materiali a tavole/legno/tela, ombre cotte nella texture) + `paper/blender/ship.py` -> `paper/models/ship.glb` in 1,5 minuti; nel film `model(SHIP)` da `paper/models.js` e poi `put(...)`. Prova: `paper/videos/zz_ship.js` (anche mare che si muove e scogli). Circa 1 s a fotogramma contro mezzo.
- REGOLA: l'oggetto protagonista (quello del fotogramma 0) e' SEMPRE un modello 3D con texture. Mai scatole, mai cartoncini piatti per barche, carri, macchine, case vicine. Piatti solo: personaggi, cartelli, fumetti, oggetti piccoli in mano.
- Rick: mondo 3D ricco e texturizzato, omini bianchi piatti semplicissimi. E' questo contrasto a dare il livello.

## 3. Paesaggi vuoti: misurati (agents/misura_vuoto.py)
| | Rick | noi (gli 8 video di stasera) |
|---|---|---|
| quadro vuoto | 40% | 48% |
| terzo ALTO vuoto | 51% | 67% (truce 87%, lemon 83%) |
| terzo basso vuoto | 42% | 44% |
| parte del quadro che si muove | 46% | 36% |
deadpope e fakeland sono gia' a livello di Rick: archi e palazzi. Il buco e' in ALTO: cieli e muri lisci. Riempire con soffitti, travi, lampadari, archi, rami, tende, vele, montagne; e qualcosa di vicino e sfocato ai bordi. Obiettivo: alto sotto 60%, movimento sopra 42%.

## 4. Ganci (i 6 video di Rick, fotogramma per fotogramma)
| video | frame 0 | prima frase | minaccia | il perche' arriva |
|---|---|---|---|---|
| binari (35M) | sega il binario, treno che arriva | He sawed gaps into a railroad... | il treno nel quadro | verso 48 s |
| vaso (37M) | mano verso la bocca del drago d'oro | He put a bronze ball in a dragon's mouth... | la corte ride a 5 s | 48 s |
| olio (18M) | olio che cola dalla pentola | He poured cooking oil into the sea... | pirati a 2,5 s | 42 s |
| cassiere (15M) | passa un biglietto allo scanner | He scanned a customer's lottery ticket... | "not a winner" a 4 s | 42 s |
| Giappone (19M) | martello che scende sul bottone rosso | It's impossible to get fired in Japan, but... | "something way worse" | 50 s |
| teletrasporto (7,4M) | entra nella cabina | When humans invent teleportation, billions will die... | subito | 25-35 s |
In comune: azione gia' in corso, un oggetto solo, "He + verbo strano", niente anno, primo cambio di vista a circa 1 s, spiegazione a 55-85%, ultima immagine = la resa dei conti, taglio secco.
Noi: "In 1914..." con due facce ferme; il finale detto nella prima frase. Le sue scritte: bianche, piu' piccole, 1-2 parole, MAI colorate.

## 5. Storie: Rick non racconta "fatti buffi", racconta TRUCCHI E MECCANISMI
Ultimi 35 suoi video a storia: quelli con un meccanismo nascosto (vaso, binari, olio, montagne russe, cassieri, finestra giapponese, campana sulla tomba, carro) fanno quasi tutti 8-37M; le spiegazioni senza protagonista o l'aneddoto semplice 0,2-0,7M (slot machine 181K, antidolorifici 349K, memorie 666K). I recentissimi non contano ancora. E' una lettura mia dei titoli, non un dato di YouTube.
Test per ogni storia: "alla fine lo spettatore ha capito COME FUNZIONA qualcosa e puo' raccontarlo a un amico?" Se no, scartare. Tregua di Natale, papa morto, secchio, zabaione: belli, ma non passano.

## 6. Skill dello zip (animated-shorts-kit): giudizio
Lette tutte. Buone e gia' adottate: formula della storia, grammatica della camera, metodo "misura, confronta, correggi", controlli di inquadratura, luce. Da prendere ora: controlli automatici prima del render (testa tagliata, personaggio coperto, scritta fuori quadro). NON da prendere: il loro motore e i loro personaggi pronti (altri useranno gli stessi: video uguali = rischio "contenuto riciclato").

## 7. Fonti sui ganci
Jenny Hoyos (vidIQ, 14 min; Creator Science), studio di Paddy Galloway 2023 su 5.400 Shorts (70-90% "viewed" dove stavano i migliori), Shortimize 2026. Lette in riassunti e pagine web, non i video interi.
