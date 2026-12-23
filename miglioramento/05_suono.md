# 5. Il suono di Rick (6 file misurati)
| | Rick | noi |
|---|---|---|
| altezza media della voce | 157-204 Hz, quasi sempre 190-200 (con musica sotto) | Sebastian 144-193, media 167 |
| pause sopra 0,15 s | da misurare meglio | 27-42 al minuto: tante, per colpa delle frasette |
| velocita' | 3,3-3,8 parole/s | 3,4-4,2 |
| suoni percussivi al secondo | 5,5-6,0 | 4,5-5,1 |
| musica nei buchi della voce | 12-14 dB sotto | 15-16 dB sotto |
- La voce di Rick e' **piu' alta e piu' giovane** della nostra, e soprattutto e' **piatta e divertita**: racconta, non recita. Con frasi lunghe la stessa voce Sebastian suonera' gia' diversa. Tag da usare: [casual], [amused], [dry]. Basta [shocked]/[panicking] a ogni riga.
- Voce da cercare con Andrea: maschile giovane americana, chiara, 180-200 Hz, "guy telling a story to a friend". Provarne 3 sulla STESSA frase lunga, non su una frase urlata.
- Musica: 5 video su 6 girano intorno al RE: probabilmente sempre lo stesso tappeto o la stessa famiglia. Noi cambiamo genere ogni volta e a ogni scena. Provare **un tema nostro fisso**, piano e contrabbasso pizzicato, che si ferma una volta sola: sulla rivelazione.
- Effetti: uno per ogni gesto, piccoli e continui (passi, carta, legno).
- "Ovattato": corretto in sound.py, aspetta l'orecchio di Andrea.

## Tema fisso nostro (23/12, notte)
`theme(durata, bpm, stops, low, up)` in `paper/sound.py`: corde pizzicate vere (Karplus-Strong), contrabbasso che cammina, piano leggero, spazzole, re minore. Melodia nostra. Si ferma UNA volta sola, sulla rivelazione; `low` = solo basso (notte, pericolo). Prova "Tema nuovo sotto la voce.mp3": nelle bande misura quasi come il mix precedente; se e' BELLO lo dice Andrea.
Corretto anche un difetto: senza effetti sonori il mix usciva muto.

## Perche' era ovattato (23/12, dopo il secondo no di Andrea)
Avevo confrontato la media dell'intero film: dentro i bassi di Rick c'e' la MUSICA, non la voce, e io alzavo i 180 Hz della voce. Misurando solo i momenti forti (voce sopra la musica):
- Sebastian ha +8,5 dB a 700 Hz (voce in una scatola) e +10 dB a 11 kHz (soffio); nel mix restavano +4,9 e +9,3.
- `clear()` in sound.py misura OGNI voce e la porta sulla curva di Rick (scarto finale entro 0,5 dB fra 250 Hz e 8 kHz).
- Niente piu' velocizzazione del 18% (impasta le consonanti): con frasi lunghe e tag [casual, fast-paced] la voce esce gia' a 3,7 parole al secondo. Se serve: rubberband, non atempo. Tolto il compressore.
- Musica piu' bassa sotto la voce (0,5 invece di 0,4).
- Voce dal connettore ElevenLabs: 0,5 crediti a carattere (652 per il paracadute). Il sito non serve.
