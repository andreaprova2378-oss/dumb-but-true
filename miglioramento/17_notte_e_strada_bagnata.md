# 17. Notte, pioggia, strada bagnata (23/12, 19:46-20:00)
Partito dal difetto piu' caro del film "window": luce e rifinitura, due punti sotto Rick (giudizio finale: "una strada illuminata tutta uguale sopra un asfalto grigio e piatto").

## Cosa c'e' di nuovo
- `paper/night.js`: `nightE` (buio di base), `nightW` (gente sotto un lampione caldo), `nightB` (gente controluce, sagome), `halo` (alone di una lampadina o di un faro), `shaft` (cono di luce), `pool` (macchia di luce a terra), `rain` (pioggia davanti alla camera).
- **Strada bagnata vera** in `engine.js` (`wetRoad`): ogni punto dell'asfalto riflette cio' che gli sta sopra, con le increspature. Si accende con `S.wet = 0.9` dentro la scena, dopo `reset()`. Costa circa 0,2 secondi a fotogramma; spenta non costa niente.
- Prova: `paper/videos/zz_night.js`, quattro inquadrature, 1,1 secondi a fotogramma.

## Misure (luce media / quanto quadro e' scuro)
| inquadratura | luce | scuro |
|---|---|---|
| sagoma davanti ai fari | 25 | 84% |
| carretto sotto il lampione | 42 | 38% |
| uomo solo dall'alto | 23 | 85% |
| una finestra accesa, la gente sotto | 23 | 88% |
| Rick, strada di notte (tre fotogrammi) | 28-35 | 56-67% |
| "window" di giorno (media del film) | 50 | 32% |
Siamo un po' troppo scuri: alzare `hemi` in `nightE` quando la scena dura piu' di 3 secondi.

## Regole
1. UNA luce calda per inquadratura (fari, lampione, finestra) e tutto il resto blu. Se le luci sono due, una deve essere fredda e debole.
2. Camera bassa sull'asfalto bagnato: il terzo basso, che di giorno e' vuoto, diventa il piu' bello del quadro.
3. Personaggio fra la camera e la luce = sagoma (`nightB`); personaggio sotto la luce = caldo (`nightW`). Mai il viola piatto di mezzo.
4. Nel prossimo film almeno un terzo delle scene di notte o al chiuso. Il fermo-prova va guardato prima di scrivere il copione: la notte deve servire alla storia (qualcuno che si nasconde, un'insegna, un faro).

## Seconda prova: il porto di lampadine (`paper/videos/zz_harbour.js`)
Apertura del prossimo film (`prove/porto_bozza.md`): interruttore rosso gigante, clac, le lampadine si accendono in fila lungo i moli e si specchiano nell'acqua. Mezzo secondo a fotogramma.
- Mille luci costano niente: una sola `InstancedMesh` di palline con colore pieno (mai valori sopra 1,2: diventano azzurre) e `bloom` alto.
- La luce che si accende cambia l'intera scena: due ambienti (`HB` prima, `HW` dopo) scambiati sullo scatto, piu' tre aloni larghi all'orizzonte.
- **Bordo di luce sulle sagome**: `actor(..., { rim: "#ffb45a" })`, luce calda dietro una figura scura; `side: 1` per un lato solo. Senza, di notte i personaggi spariscono nel fondo.
- Il fotogramma si legge senza voce: OFF, ON, citta' accesa. E' la prova che il gancio regge.
- Da sistemare: la leva va mossa dalla mano di lui, le navi sono scatole (modelli veri in Blender).
