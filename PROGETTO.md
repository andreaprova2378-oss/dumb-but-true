# Shorts cartoon — motore e primo video (Gimli Glider)

Struttura:
- src/videos/bridge/  -> skill di Mr Omi (MIT): look (ink, lens blur, grade), personaggi (toon.ts), cast, luci
- src/videos/gimli/   -> il nostro short: story.ts (inquadrature e tempi), world.ts (set 3D), cast.ts (personaggi ed effetti), Gimli.tsx
- gimli/SCRIPT.md     -> copione + fonti
- gimli/voice/        -> voce ElevenLabs (raw.mp3), voice.wav (accelerata 1.3x), words.json (tempi parole)
- gimli/audio/mix.py  -> musica originale + effetti sintetizzati + mix a -14 LUFS
- scripts/            -> still di controllo (bridge-stills.mjs, COMP=GimliShort)

Render:
  npm i ; npx remotion bundle src/index.ts --out-dir build
  ./render_gimli.sh   (a pezzi da 250 frame) poi concat + mux con gimli/audio/mix.wav

Pipeline per un nuovo short: storia vera + fonti -> copione (formula gancio / escalation / "Wait" / "You see" / finale ironico)
-> voce ElevenLabs -> trascrizione per i tempi -> story.ts / world.ts / cast.ts nuovi -> still di controllo -> mix.py -> render.
