# Dumb But True: how to make the next video (rewritten 23/12 21:00)

YouTube Shorts channel (id UC00qFM83PLHYoUE8tmCriCw), cartoon stories in English. Owner: Andrea, Italian: short messages to him in Italian, videos and texts in English.
**Read the studies first (Andrea, 23/12 21:55: a new chat must not feel like starting from zero):** `miglioramento/01`, `06`, `12`, `16` and `agents/hook_master.md` before the story; `04`, `14`, `15`, `17` before the film; `05` before the sound. Then open `paper/videos/harbour.js` and `window.js` whole, and draw one contact sheet of harbour (`paper/fermi.sh harbour 3,30,56,130,190,240,300,360,440,505,560,620,680,700,728,765,835,880,930,985,1120,1190,1230,1330,1385,1435,1475,1500 ref.jpg 7`): put every sheet of the new film next to it, and fix until it is at least as good. Do NOT read the other long files. The old rules are in `agents/CLAUDE_vecchio.md` (history only; this page wins).
Goals: 500-1,000 subscribers and one video with 10k views by year end; every video better than the last, up to the level of Ricks Clips.

## What Andrea decided
- **Tell him when a chat gets heavy** (Andrea, 24/12): after a delivered film, or when the chat has been summarised once, say in one line "questa chat e' pesante, aprine una nuova" (everything needed is in this repo).
- **Every finished video goes on GitHub, branch `scorta`** (step 11). The one list of what is scheduled is `QUANDO` in `indice.py` on that branch: "USCITO" = public, "GIÀ PROGRAMMATO" = he told us, only a date = PROPOSED, he has not confirmed it. When he says "ho programmato X" change it at once. If he asks "quali non ho programmato?": answer from that list, after a look at the public channel page (`youtube.com/channel/UC00qFM83PLHYoUE8tmCriCw/shorts`); what is scheduled inside YouTube Studio cannot be seen by us, so say which ones are only "not confirmed".
- **2-3 videos a day, one at a time** (Andrea, 24/12 12:57): silent film, his opinion, voice, then the next. Few tokens. If a story does not hold the viewer to the last second, drop it and find another.
- **He schedules everything himself** in YouTube Studio. Never publish or schedule. Propose a day and time.
- **Look:** as in `paper/videos/harbour.js`, which he called "molto bello" (23/12). Stick people are 2D; EVERYTHING else, animals included, is 3D low-poly from Blender.
- **Voice:** ElevenLabs "Mark - Normal" `WTUK291rZZ9CLPCiFTfh`, model `eleven_v4`.
- **Stories:** true, legend or invented, as long as they are gripping, and NOT only history (Andrea, 23/12 23:00): everyday scams, tricks and psychology too, always with our own plot. "Already done" means done by US: `ls` of the repo and `scorta`. True or invented does not matter (Andrea, 23/12 23:56): the only test is whether it keeps the viewer glued. No "as the story goes" in the voice: just tell it. Only limit: never write "true story" when it is not. `containsSyntheticMedia`: No.
- **Rick is the level, not the source:** never his characters, sets, shots, stories or voice. No material of his in this public repo.
- He types his passwords himself, never in chat. No mp4/wav/mp3/bin on `main`.

## The agent house (Andrea, 23/12 21:58: they must check EVERY video; no automatic videos, the scheduled tasks stay paused)
Separate subagents, so that nobody marks his own work. Each gets its own file, the material and "max 250 words, no commands, severe".
- **A. RICERCATORE** (`agents/creativo.md`, `agents/analista.md`), before the story: 3 candidates with copies found on Shorts, the strongest first.
- **B. HOOK MASTER** (`agents/hook_master.md`), on the script before the voice is paid, then on the stills of the first 3 seconds. He has a veto: no voice and no render until he says yes.
- **C. CRITICO** (`agents/critico.md`), on two contact sheets of stills next to the harbour sheet, then on the finished film.
- **D. PUBBLICO** (`agents/spettatore.md`), same sheets, without seeing the critic's answer: where he swipes away and why.
- **E. CACCIATORE DI BUG** (`agents/cacciatore_bug.md`), before the render and on the finished film: `node film.mjs <name> bugs` plus six yes/no questions per shot. Andrea sees jerks, trembling and empty backgrounds first.
Models (Andrea, 24/12: "vedi te"): D and E run on `model: "sonnet"`; A, B, C stay on the main model, because story, hook and look decide the views.
Fix what B, C, D, E find before the final render; if the finished film scores below harbour (7.1), one more round.
**Improvement loop, every film:** start by reading the last block of `agents/RESOCONTI.md` and doing its "per la prossima volta"; ask nothing, but if Andrea gave numbers or an opinion write them in `miglioramento/12_i_nostri_dati.md` first. End with step 12: the film is not finished until the new lessons are pushed, because the next chat knows only what is written here.

**See the previous film too:** the newest mp4 is on branch `scorta` (`curl -sL https://raw.githubusercontent.com/andreaprova2378-oss/dumb-but-true/scorta/scorta/<date>-<name>.mp4`): make one contact sheet of it and look at it before writing.

## Make a film
0. `./setup.sh` (installs everything, builds the 3D models, draws one test image). Look at the image.
1. **Story.** Next ideas: last block of `agents/IDEE.md` (`tail -20`). Already done: `ls` of this repo, `agents/REGISTRO.md`, and the titles on the channel. Search it on YouTube Shorts: more than 5 copies in the last month = change story. Best shapes: a secret in plain sight (the viewer knows, the others do not); an everyday psychology effect with our own story; one BIG object that is built, broken or moved. No device used in the last 5 films. (agent A)
2. **Script.** 160-175 words, about 50 s, models `harbour/script.txt` and `window/script.txt`. The danger or the question is inside the first sentence AND visible in frame 0. Plain, amused narrator; one everyday comparison; a last line that turns the story and leads back to the start. Write down 11-20 shots, 6-8 different places, day/dusk/night mixed. No silent gag unless the story needs it. Agent B approves before step 3.
3. **Silent film first** (Andrea, 23/12: no ElevenLabs credits before he has seen the pictures): `python3 agents/prova_tempi.py <name>` writes a words.json with Mark's pace, 0 credits; do steps 4-7, 9 and 10 with it (`anullsrc` as mix), send him the mute mp4 and wait. After his yes: **Voice.** `creative_generate_speech` ONCE (never repeat: it charges again), prompt = script with [casual, fast-paced] at the start of paragraphs and [deadpan] on the dry lines. Get `fallback_download_url` from `creative_get_flow_run_status` -> `<name>/voice/raw.mp3`. Then `python3 agents/eleven.py <name>/script.txt <name>/voice 1 0.24` -> `words.json` with exact times. About 530 credits.
4. **Models.** Prop kit with worn edges: `paper/city/kitp.py` (`wb()` instead of `Geo.box`; crate, barrel, safe, street lamp, bench, phone box, armchair). New places and objects in ONE file `paper/city/<name>.py` (example `port.py`); add it to the list in `setup.sh`. Animals: `beast(S, "cat", [x,y,z], {yaw, size})` from `paper/beasts.js` (cat, dog, rabbit, gull, pigeon, sheep), new ones in `animals.py`. **Animals ONLY when the story needs them (Andrea, 24/12): "3D from Blender" is how to make them, not an order to put a cat in every film.** Existing sets: city street, cars, rooms, garage, port, bomber, cockpit, corridor with bathroom.
5. **Film.** Copy `paper/videos/harbour.js` to `paper/videos/<name>.js`, write it whole in one go. `at(sentence, word)` gives the times.
6. **Look.** `paper/fermi.sh <name> 4,30,60,... out.jpg 8` = many stills in one image. 3-5 images in all; all fixes of a round in one script.
7. **Agents B, C, D** on the stills, together. Fix. C and D once more on the finished film.
8. **Sound.** Copy `harbour/audio/mix.py` (`from sound2 import *`), new tune each film. `master()` gives -14 LUFS. Do not add compressors or stretch the voice. You cannot hear: say so.
9. **Render.** `paper/pezzi.sh <name> /tmp/hb 0-250 250-500 ...` (12-25 min for 50-60 s; `done` in log.txt), then `python3 paper/join.py out.mp4 mix.wav /tmp/hb/0.mp4@0 ...`. One changed shot = render only that piece and join again. Never draw stills while it renders: memory runs out and it hangs.
10. **Check.** Contact sheet of the film, loudness, `agents/misura.py`, `agents/misura_vita.py` (life above 3.5%, pops under 8 a minute; harbour has 2.2% and 13).
11. **Deliver.** mp4 (max 95 MB) and texts (title, description, tags, first comment: model `harbour/harbour.txt`) with SendUserFile. On branch `scorta`: mp4 + txt as `scorta/<date>-<name>`, date in `QUANDO` of `indice.py`, `python3 indice.py`, push. Clone it with `--depth 1 --filter=blob:none --no-checkout`, `git read-tree HEAD`, check out what is not mp4, `touch` the other mp4 names, add only your files.
12. **Write down.** One line in REGISTRO, one per agent plus "per la prossima volta" in RESOCONTI, new lessons HERE (replace old lines, keep this page short). Commit and push `main`.

## Lessons that count most
- **Characters** (study 18): `setCast("stick", "long")` = longer legs, like Rick, and a calm body. Costumes in `engine.js`: shirt, vest, overalls, uniform, blazer, gown, knit, hats bobby/square/beanie, `wrap`, `freckles`, `beard` (sheet: `videos/zz_cast.js`). A new hero every film; three people in a shot = three outfits and three heads.
- **Stick people's outline is ALWAYS black, at night too** (Andrea, 23/12 23:58): never pass `rim: "#..."` to `actor()` in a new film; in `roof` and `harbour` it drew an orange or blue border around them in the evening shots. No extra lamp is needed: it is enough that the background is not pitch black (night = mid blue or violet, clearly lighter than the line), and a thick, well defined line, as Rick does. (`trim:` in the costumes is another thing and is fine.) Check before the render: `grep -n "[ {]rim:" paper/videos/<name>.js` must find nothing.
- **New stick people: `setCast("stick", 2)`** (Andrea, 24/12; sheet `videos/zz_hand.js`): legs 43% of the height and thinner, black line, head slightly crooked with the line thick low right and thin high left, always the same for the same `id`. Andrea, 24/12 00:05: "meglio", approved. `"long"` stays for `roof` only.
- **Faces, clothes, objects of `setCast("stick", 2)`** (24/12 11:30; sheet `videos/zz_hand.js`, image `miglioramento/immagini/personaggi_nuovi.jpg`: OPEN IT before writing the film, this is the level of the people). Still missing: different bodies (one big, one thin, one short). Eyes `half` (the usual one) `open angry wide happy closed squeeze`; mouths `flat smile smirk frown press half teeth o open laugh grit`; `look` -1..1 and `lookY` move the pupils under a still lid: look at the thing, then at the person, then back. One brow is always higher (fixed by `id`). Big face only on the punch.
  Who: `hat` kepi, hard, fedora, chef; `bags` tired eyes; `brows` thickness; `name` on the tag; `bits: [...]` = small details (pen name belt keys badge radio patch ruler stain chain square medal strap pin), each costume has its usual ones (`JOB`). Pose: `item` in the right hand (wrench cup clip torch bag phone). New job = add 1 hat, 2-3 bits, 1 item in `engine.js`, never a bare costume.
- **Signs and faces are checked at the first AND the last frame of every shot:** a camera that pushes in crops them. A close-up of a tool must show whose hand it is and why (the giant scissors confused all three agents).
- **Frame 0 = the strange thing itself, already happened** (BANG already on, the driver with folded arms): the first version showed an ordinary race start and got a veto. A flight over an empty road needs someone in the foreground first.
- Camera towards +z: screen right is -x; towards -z: +x; towards +x: +z; towards -x: -z. Check it before the first sheet, most framing errors come from this.
- **Only people, words and effects (smoke, speed lines, confetti) may be flat; every OBJECT is 3D** (Andrea, 24/12, on `lastcar`: the washing on the line was still 2D). Clothes, papers, money, food, tumbleweed: model them, a thin box is enough. Check: every `S.card(` in the film must be a person, a word or an effect.
- **Backgrounds need more detail** (same message: the church behind the start was too bare): whatever stays behind the heads for more than 3 s gets a clock with hands, windows, a door with steps, a cross or flag, ledges, one thing that moves; and something in front of it (trees, benches, stalls, bunting).
- **Still is fine.** Hold the pose, move eyes and one clear gesture. Who is not the subject hardly moves. Fast sines (over 3 a second) look like trembling. `kick: 1` only for who really kicks.
- **No street into nothing:** rows of houses at the ends, then hills and trees (`far()` in `city/roof.py`).
- Two signs or two people must never melt into each other: `a.cut` on every change of sign and on the last joke. If the big thing looks small in a wide shot, scale it up x1.9: nobody notices, everybody sees it.
- When people stare at something, one shot from ITS side, looking down at their faces.
- Frame 0 already shows the danger, with a face or a clear action. The big thing happens within 1.5 s.
- If the voice lists three things, three close-ups, one per word. Two similar places = signs on both from the start, each on its own place.
- Height, danger and size must be visible in frame 0, not told: look down past the hero with the street tiny below; a wall behind him kills the height.
- Look ALONG the street (camera towards -x or +x), not at the facade: sky, sun or moon behind the heads, `S.wet` on the ground. A front view of a building lit all over is our worst habit.
- The hero needs one bright sign (red cap) in every shot; extras with a job get a full costume, the same from the back.
- Cut hard after the last word of a joke: a dissolve on the punch word shows two pictures. A comparison shot (the couch) needs its own event in the middle.
- Day counter or list of days = a different pose and a different sky each day.
- One strong light per place, a third of the frame dark. Light a bit brighter than harbour (35 against Rick's 50). Fog colour = horizon colour. Shaded cards turn brown: set `shade` of the env.
- Faces above the caption (71% of the height). Objects in the hand are separate cards. Looking to +z, screen right is -x.
- Hard cuts only on punches (`a.cut`), the rest melts in 5 frames. Never two chest-height front shots in a row. At most 8 s in the same street.
- A new expression every 0.5-0.8 s with `beats()`, hands busy with something. This is our weakest point now.
- No second of black before the last joke: it looks like the end. The last picture stays about 1.3 s.
- Same person in two shots = same clothes and hair.

## State on 23/12, 23:50
- **`lastcar` (24/12, invented on an old riddle: the last car over the line wins a million, a grandma swaps cars): FINISHED with voice, delivered, proposed 28/12 17:30.** Critic 7.8, audience 7 (4 fixes after the vote). Andrea: "stai facendo passi da gigante". Next film in a new chat: change light or place every 8 s (here 26 s of orange sky on one road).
- **`movewall` (24/12, invented: a baker moves the bank's wall one inch a night; the guard does it to him in the end): FINISHED with voice, delivered, proposed 27/12 16:30.** Critic 7.6, audience 6.5. Next film: at least 3 places that are not the same room, and one big body action per shot, not only a new face.
- Andrea, 24/12: do not search for copies when the story is invented by us.
- `roof` (car on the roof): FINISHED with voice, delivered, proposed 26/12 16:30. Critic 7.9, audience 7.8 (before the last fixes). The airport idea is REJECTED by Andrea (he does not like the story; the 3D set stays usable). Next session: agent A brings 3 new candidates, chosen for tension, closer to a trickster with a plan than to a curious fact.
- Delivered: `window` (3D animals, proposed 24/12 16:30), `harbour` (proposed 25/12 16:30, agents 7.1). Calendar of the others: `indice.py` on branch `scorta`.
- **`chute` (parachute, first film of the new style) is the best of the channel: 5.5K views in 19 hours, 24/12 11:35, against 1-1.3K of its neighbours.** One film is not proof, but keep that style and shape: a contest where the wrong-looking one wins, a big visible danger, an everyday town.
- Waiting for the numbers of `chute`, `window`, `harbour`, `roof` (views, average % watched, "restano"): `miglioramento/12_i_nostri_dati.md` has the older ones.
- Cost of the evening of 23/12 (one film + one remade + new tools): about 2% of his weekly plan. ElevenLabs: 30,000 credits a month.
- Do not upload `rats` (duplicate) or old vidIQ drafts. The scheduled tasks are paused. vidIQ has almost no credits.
