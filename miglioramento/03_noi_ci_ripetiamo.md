# 3. Perche' i nostri video si somigliano (Andrea aveva ragione)
Contati su 15 copioni:
- **Morale finale** "So if you... / So the next time you...": potato, dance, fakeland, icedrink, eggnog, lemon = 6 su 15. Rick: mai.
- **"And the X? He Y."**: dance, moon, fakeland, eggnog, carrots. **"One (small, tiny) problem"**: catspy, hippo, deadpope. **"as the story/legend goes"**: catspy, potato, bucket, carrots.
- **Tre frasette uguali** ("They smashed... They threw... They ripped..."): quasi in tutti.
- **Battuta urlata in MAIUSCOLO + faccia a occhi spalancati**: 3-6 volte a video.
- **"No X. No Y."**, "It was a cat.", "It was over. It was not over.": lo stesso ritmo comico, sempre.
- Finale detto all'inizio: "two armies stopped a war", "this man sold a country".
- Nelle immagini: raggi gialli dietro il personaggio, cartello che cade con un colpo, tutti che esultano a braccia alzate, coriandoli. Tornano in quasi ogni film.

## Vietati nei prossimi 10 copioni
Morale finale; "And the X?"; "One problem"; "as the story goes" nel parlato (va in descrizione); terzine di frasi da 3 parole; piu' di 1 punto esclamativo; anno nella prima frase; raggi + cartello + folla che esulta piu' di una volta.
Controllo automatico: `python3 agents/misura_copione.py nome/script.txt` (obiettivo: media 11-15 parole, corte sotto 25%, legate sopra 35%, zero tic).
Ogni copione nuovo va confrontato con gli ultimi 5: se tre battute hanno la stessa forma, si riscrivono.
