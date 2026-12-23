# Golf - "The Ugliest Ball on the Golf Course"
Stato: film montato in `paper/videos/golf.js`, provato SOLO a fotogrammi con voce provvisoria gratuita. Mancano: voce vera, render, via di Andrea.

Titolo: The Ugliest Golf Ball Always Wins
Descrizione: A battered golf ball flies farther than a perfect one, and there is a real reason why. Inspired by how golfers discovered dimples; the characters are invented.
Tag: golf, physics, how things work, animation, funny story. Niente #truestory.

Vero: una palla con le ammaccature vola piu' lontano di una liscia perche' l'aria le resta attaccata piu' a lungo e la scia e' piu' stretta; i giocatori notarono che le palle rovinate andavano meglio (phys.org/news101660458.html).
Inventato: i due uomini, il cane, la scarpa, la bancarella.

## Quando arriva la voce
1. mettere raw.mp3 in golf/voice, `python3 agents/eleven.py golf/script.txt golf/voice 1.18 0.26`
2. `python3 golf/audio/mix.py`; ricontrollare 48 fotogrammi (i tempi seguono le parole)
3. `cd paper && ./finish.sh golf` (40-50 minuti)
