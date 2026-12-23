# 9. Officina Blender (notte 22-23/12)
Blender gira qui nel cloud (`pip install bpy`), non serve il PC di Andrea. I film restano nel nostro motore: Blender fa solo gli OGGETTI, già dipinti e con le ombre dentro.

## Cosa c'è ora (`paper/models/`)
| mondo | oggetti |
|---|---|
| Golf | palla ammaccata, palla nuova, martello, quercia, club, capanno degli attrezzi |
| Porto | molo con case e gru, camion, cassa, guanto sinistro e destro, montagna di guanti, magazzino, sala d'asta, nave |
| Lotteria | negozio, cucina, macchina dei biglietti, montagna di biglietti |
Prove (solo fotogrammi): `immagini/tre_mondi.jpg`; file `paper/videos/zz_golf.js`, `zz_gloves.js`, `zz_lotto.js`.

## Quanto costa
- Un oggetto piccolo: meno di un minuto. Una stanza intera: 1-3 minuti. Tre mondi: circa 25 minuti di macchina, da fare UNA volta: poi si riusano.
- Nel film un fotogramma resta sui 2 secondi, come prima.

## Misura
Quadro vuoto: prima 48,5%, ora 36% (golf) e 35% (guanti); Rick 40%. Sono fotogrammi scelti da me, non un film intero: da rimisurare sul primo film vero.

## Come si fa
1. `cd paper/blender && python3 things.py <nome> [1024|2048]` crea `paper/models/<nome>.glb`. Aggiungere un oggetto = aggiungere una funzione in `things.py`.
2. `kk("nome")` mette un oggetto della libreria CC0 KayKit (circa 200: città, mobili, cucina e cibo). Prima clonare i tre repo in `/tmp/kk` (vedi commento in things.py).
3. Nel film: `model(FILE)`; stanze chiuse `model(FILE, { cast: false })`, altrimenti il tetto spegne la luce.
4. Mucchi enormi (guanti, biglietti): sono la cosa che rende di più. "Tanti, tantissimi" si vede solo così.

## Novità nel motore
- I personaggi ora **prendono l'ombra** della scena (tetto, albero, oggetti): prima erano adesivi. Colore dell'ombra: `shade` nell'env.
- `paper/shots.js`: `overShoulder` (nuca grande a lato), `dead` (faccia annoiata di base), `land` (terreno ondulato), `blades` (fili d'erba veri in primo piano).
- Ombre dipinte blu-viola, non marroni, come nei film di Rick.

## Ancora da sistemare
- Interni un po' scuri: alzare `hemi` a 2,2-2,4 e una lampada vera nel quadro.
- Acqua del laghetto piatta: usare quella mossa di `zz_ship.js`. Schizzi disegnati meglio.
- Controllare sempre che un palo, una bitta o una lampada non copra una faccia (è successo due volte).

## Prova di movimento (4 s, golf)
Camera che passa davanti alla palla, erba che si muove, il ricco che tira: movimento 51,7% (Rick 46%, noi prima 36%), vuoto 43% (Rick 40%); in alto resta tanto cielo (83%): aggiungere rami, mongolfiere o insegne.
Costo: 2,2 s a fotogramma. Un film da 65 s = 40-50 minuti di render con due lavoratori: dentro i 20-30 minuti in più che Andrea ha accettato.

## Ripresa delle 01:10
- Mondi nuovi: piazza del paese con municipio, due mongolfiere, paracadute col buco e senza; campo con muro a onde, muro dritto, mucchio di mattoni, casetta storta, carte (`immagini/altri_due_mondi.jpg`, `zz_chute.js`, `zz_wall2.js`).
- `water()` in shots.js: acqua mossa per laghetto e porto. Interni piu' chiari (`immagini/interni_e_acqua.jpg`).
- Lezione: il fotogramma 0 di un oggetto con una forma (buco, muro storto) va ripreso DALL'ALTO, altrimenti la forma non si legge.
