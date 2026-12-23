# Dumb But True — the agent house (daily cycle)

YouTube Shorts channel "Dumb But True" (id UC00qFM83PLHYoUE8tmCriCw): cartoon true stories in English, in the style of "Ricks Clips".
Owner: Andrea (Italian). Write messages to him in Italian; write the videos in English.
Read first: agents/OBIETTIVI.md (goals), agents/CASA_AGENT.md (roles), GUIDA_STILE.md (lessons, the newest at the bottom), agents/REGISTRO.md (what has already been done), agents/IDEE.md.

## Setup in a new session (about 3 min)
1. `cd paper && npm i` (three, esbuild, puppeteer-core, caption font). Chrome is at /usr/bin/google-chrome.
2. Free voice: `pip install --break-system-packages kokoro-onnx soundfile sherpa-onnx scipy`. Then into /home/claude/tts download
   kokoro-v1.0.onnx (save it as kokoro.onnx) and voices-v1.0.bin (save it as voices.bin) from
   https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/ and unpack there
   https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-zipformer-small-en-2023-06-26.tar.bz2 (exact word times for the captions).

## The look: PAPER ENGINE (since 21/12, replaces the old Remotion engine in src/)
Our own style, NOT a copy of Ricks Clips: a pop-up paper diorama with cut-out puppets (coloured skin, white sticker border, brass pins), Lilita One captions, torn-paper transitions.
Why: YouTube can demonetise a whole channel whose videos look mass produced or copied. Keep from Ricks only what makes it work (pace, story shape,
one-word captions, a camera that never stops); world, colours, font and music are ours (Andrea loves the sound and the settings, 21/12).
**CLEAN LOOK (Andrea, 22/12 08:27: "I preferred the style just like Rick, this looks drawn on paper"): EVERY new video starts with `import "../clean.js";` as its FIRST import.**
It removes grain, white sticker borders and torn paper, and adds thick black ink lines, round head shading, out-of-focus background, richer colour and whip transitions
(all in `engine.js`, `post()`). `focus: <metres>` on an act moves the blur further back (default: distance camera -> look point; blur starts at 1.8x). Reference: `paper/videos/vasa.js`.
New videos use STICKMEN (`setCast("stick")`) until Andrea decides otherwise. Worlds, characters and stories stay ours: never copy a Ricks character, set or shot.
CAST, older rule (Andrea, 21/12: not convinced by the puppets): alternate, half and half. One video with stickmen (`setCast("stick")` at the top, as in videos/umbrella.js), the next with puppets (default, videos/wall.js).
Write the cast in REGISTRO; after about 6 videos compare the retention and keep the better one.
Also make each video look different from our last one: new sets, new palette, new cast, a different camera idea.
- `paper/engine.js`: materials, box/quad/sheet geometry, stickers, `puppet` (outfits, poses, faces), `Film` (camera paths, light, captions, transitions).
- `paper/videos/wall.js`: the reference video. Copy it to `paper/videos/<name>.js` and rewrite sets, envs, cast and acts. Times come from the voice: `at(sentence, word)`.
- `paper/sound.py`: instruments, effects and `master()`; example `wall/audio/mix.py`.
- `./sheet.sh <name> 60 out.jpg 12` (contact sheet) and `./finish.sh <name>` (full render + sound + loudness check + sheet). `paper/videos/whale.js` is the best example so far (3D paper whale, cars, explosion).
- `node film.mjs <name> stills 0,30,95 DIR` (1-2 s per frame), `node film.mjs <name> all out/<name>_v.mp4` (about 20 min, 2 workers, resumes finished parts).
- Looking towards +z flips x on the screen. The frame is narrow: at 4 m and fov 60 only about 2.6 m are visible across.

**MEASURE AGAINST RICK (Andrea, 22/12, "Version 6" video): read agents/RICK_MISURE.md before writing a film.** Biggest gap: we make 33-35 hard cuts per video, Rick 1-3. New films: 10-14 scenes of about 4 s with a travelling camera.
Copy HOW he does it (light, camera, pace, line), never WHAT (characters, sets, stories, shots). Run `python3 agents/misura.py film.mp4` on every finished film.

## Daily cycle (one video)
0a. HOOK MASTER (since 22/12): agents/hook_master.md, before the script and on the stills.
0. ANALISTA (since 22/12): if agents/NICCHIA.md has no block with today's date, follow agents/analista.md first. CREATIVO and CREATORE read the newest block.
1. CREATIVO: take the first story in agents/IDEE.md that is not in REGISTRO.md. If fewer than 3 are left, run agents/creativo.md as a subagent.
   STORIES (Andrea, 22/12: "even if it is not completely true or half fantasy the story is fine, you can create them yourself, as long as they are engaging"):
   legends, disputed and half-true stories are fine (e.g. coffee/Gustav III): in the description write "as the story goes" / "legend says".
   Fully invented stories are fine too, but as open fiction ("What if...", "Imagine...", like Ricks' teleportation video): never tagged #truestory or "True story".
2. CREATORE:
   - Script ~150-165 words, 45-52 s, following GUIDA_STILE.md, in <name>/script.txt + SCRIPT.md (facts + sources).
   - **Voice (22/12, PAID ElevenLabs Starter: 30,000 credits a month, about 750 per video = up to ~40 videos):** every NEW video uses ElevenLabs model `eleven_v4`,
     voice **Sebastian, voice_id `CPs397O3uFoJBBgEwAcs`** (it IS the old voice of Nobel, Pig War and Wojtek: voiceprint match 0.82, next best 0.50).
     1. `creative_generate_speech` with generations_count 1 and an ACTED prompt: audio tags on every line ([shocked], [deadpan], [panicking], [whispers], [innocent]...), CAPITALS on the punch words, short dialogue lines in quotes. Never call it twice to retry: it charges again (it can stay "pending" for several minutes).
     2. `creative_get_flow_run_status`: download `fallback_download_url` (storage.googleapis.com works, elevenlabsusercontent.com is blocked) to <name>/voice/raw.mp3.
     3. Write <name>/script.txt = the same words WITHOUT tags, then `python3 agents/eleven.py <name>/script.txt <name>/voice 1.18 0.26` (caps pauses, speeds up, free word times). "..." ends a sentence in words.json.
     No Scribe transcription (costs ~275 credits). Example: wrongway/SCRIPT.md. If ElevenLabs fails or credits run out: free voice `python3 agents/tts.py <name>/script.txt <name>/voice am_fenrir 1.12`.
   - Sound (Andrea, 22/12: "not 100% clean"): no compressor on the final mix, music 4 dB lower, light one on the voice only (already in sound.py and eleven.py). Do not add others.
   - Andrea, 22/12 13:33: the videos in `scorta` will be published AS THEY ARE, with the free voice: do NOT revoice them. Only NEW videos use ElevenLabs, once he has the paid plan.
   - NO SCHEDULING for now (Andrea, 21/12: "just make the videos, do not lose time scheduling them"): finished videos go to `scorta` (mp4 + txt) and in REGISTRO as "in scorta". Skip step 6.
     All times follow words.json, so changing the voice later is only a new mix and a new render.
   - Video with the paper engine: at least 40 stills over the whole film, looked at in a sheet, fixed and redrawn until every one is right.
     Every round: put our sheet next to a Ricks sheet, name the biggest gap, fix it, repeat.
3. CRITICO + SPETTATORE (2 subagents with agents/critico.md and agents/spettatore.md) on the stills, then fix the problems.
4. Full render with `node film.mjs <name> all ...` (poll it in the same turn: background programs die when the reply ends).
   Audio: `<name>/audio/mix.py` with paper/sound.py, then `ffmpeg -i video -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest`. QA: ebur128 about -14, contact sheet.
   You cannot hear: never stretch, boost or distort the voice to match numbers.
5. CRITICO + SPETTATORE on the finished video. Lessons go at the bottom of GUIDA_STILE.md. Never publish a REJECTED video.
6. PUBBLICATORE (agents/pubblicatore.md):
   - Upload (this repo is PUBLIC since 21/12, tested): clone the `pronti` branch (`git clone --depth 1 -b pronti`), copy in the mp4 as <N>-<name>.mp4 (next number, max 95 MB) + <N>-<name>.txt, commit + push,
     then call vidiq_video_upload with url = https://raw.githubusercontent.com/andreaprova2378-oss/dumb-but-true/pronti/<N>-<name>.mp4 -> status "ready" + uploadId.
     (No need for the media repo any more. localFile does NOT work: the cloud network blocks storage.googleapis.com.)
   - Then vidiq_social_post_draft_create: YOUTUBE destination, platformAccountId UC00qFM83PLHYoUE8tmCriCw, privacyStatus "public", title/text/tags,
     media [{type: "video", id: uploadId}], publishAt = the first free slot (see Publishing slots); then vidiq_social_post_publish. Andrea has given permission to schedule.
   - Only if this route fails too: send Andrea the mp4 and the text file with SendUserFile (status proactive) and tell him in Italian the date and time to schedule it at in YouTube Studio.
7. Commit + push here: script, code, GUIDA_STILE, REGISTRO, IDEE, REVIEW. Never commit mp4/wav/build files.
8. AGENT REPORT: each agent (CREATIVO, CREATORE, CRITICO, SPETTATORE, PUBBLICATORE) writes 2-3 lines: where it had trouble, what improved compared with the previous video, and one piece of feedback for next time. Add them, dated, to agents/RESOCONTI.md, together with the cycle's start and end times (for the cost estimate).
9. Send Andrea a short message in Italian: title, voice, CRITICO score, SPETTATORE estimate, publishing time + the agent report in short.
PERMANENT GOAL: every video must be better than the one before, until we match and then beat Ricks Clips.

## STUDY PHASE (Andrea, 22/12 20:40, wins over EVERYTHING below)
- **CHEAP WAY TO MAKE ONE FILM (23/12 evening, Andrea wants few tokens): copy `paper/videos/harbour.js` + `harbour/audio/mix.py`.** One new chat per film. Order: (1) story, script, voice; (2) new models in ONE `paper/city/<name>.py`; (3) the whole film in one file, one write; (4) `paper/fermi.sh <film> 4,30,60 out.jpg` = many stills in ONE image (look at 3-5 images in all, never at single frames); fixes in one python script of replacements; (5) one agent = CRITICO + SPETTATORE together, reads two sheets, answers in 250 words; (6) `paper/pezzi.sh <film> <dir> 0-250 250-500 ...` (50 s of film = 12 min) + `paper/join.py`. Sound: `from sound2 import *` (band instruments and effects).
- **ANIMALS ARE ALWAYS 3D (Andrea, 23/12 20:12): low-poly from Blender, `paper/city/animals.py` -> `beast(S, "cat", [x,y,z], {yaw, size})` in `paper/beasts.js` (cat, dog, rabbit, gull, pigeon, sheep). Only the stick people stay 2D.**
- **Production reopened by Andrea on 23/12 09:36: ONE video at a time.** Finish it, send it to him, wait for his analysis (and the retention numbers), write the lessons, only then start the next. Never batches. The scheduled tasks stay paused.
- **NEWEST REFERENCE FILM (23/12, 18-19h): `paper/videos/window.js` (script `window/`), read `miglioramento/16_storie_di_rick_e_nicchie.md` first.** Rules that came out of it: (1) before writing, SEARCH THE STORY ON YOUTUBE SHORTS: more than 5 copies in the last month = change story, or invent our own story on top of a real effect; (2) best niche for us now: everyday psychology; (3) choose the sun for EVERY shot (`dir`) so that the visible walls are lit and the light runs along a street; (4) hard cuts only on punches (list in `a.cut`), everything else melts in 5 frames; (5) one silent story that the voice never mentions (here the lost cat); (6) things held in the hand are cards of their own, the drawing cuts them at the border. (7) the caption sits at 71% of the height: in every close-up eyes and mouth stay ABOVE it (lower the camera target); (8) after a change render ONLY that shot (`node film.mjs <name> part <from> <to> piece.mp4`) and join with `python3 paper/join.py`; (9) `wide.js` turns on `FAST` (FXAA, half the render time); never draw stills while the 2 render workers run (8 GB: the kernel kills one Chrome and the job hangs silently). **NIGHT + WET ROAD ready: `paper/night.js`, `S.wet = 0.9`, example `paper/videos/zz_night.js`, read `miglioramento/17_notte_e_strada_bagnata.md`: at least a third of the next film at night or indoors.** **NEXT FILM, in order of value (final test: we 6.8, Rick 7.4 and 8.4):** one strong light per place with a third of the frame in the dark; a story with ONE big object that is built, broken or opened, shown in five states; never two chest-height front shots in a row; 45-50 s, at most 8 s in the same street.
- **INTERIORS + ACTING (23/12, 17h): read `miglioramento/15_luoghi_e_recitazione.md`.** Dark room + shaped sun (`paper/gobo.js`), rooms in `paper/city/places.py`, a new pose every 0.2-0.4 s in close-ups, one hand always on a real object. Always set `env.lift` (colour of the blacks) and `env.face`: the old violet veil came from the default. One readable written joke per shot (`paper/signs.js`), real lamps with `lamp()`.
- **LIFE LAYER (23/12, 15-16h): read `miglioramento/14_vita_e_auto.md`.** `import "../wide.js"` also turns on `paper/live.js` (springs, anticipation, blinks, breath): write only the pose, one new expression every 0.5-0.8 s with `beats()`. Never move a character to another place inside a shot: walk or cut. Run `python3 agents/misura_vita.py film.mp4` on every film: pops under 8 a minute, vita% above 3.5. Next story draft with shot list: `miglioramento/prove/aquila_inquadrature.md` (waits for Andrea's yes).
- **CITY PIPELINE (23/12 afternoon): read `miglioramento/13_sessione_citta.md` before the next film.** True 3D sets: `paper/city/*.py` (Blender) -> .bin -> `paper/world.js`, `paper/cars.js`, `paper/wide.js`. The .bin files are not in git: `cd paper/city && for f in cars props garage rooms places eagle city street animals port; do python3 $f.py; done`. Example `paper/videos/corner.js`. Next film needs 6-8 real places, written into the script.
- **FORMULA (23/12, from our real YouTube Studio data): read `miglioramento/12_i_nostri_dati.md` before choosing a story.** "A secret in plain sight": the viewer knows, the enemy walks past it. Next candidate: `prove/FINALE_aquila.txt` (golf moved back). VOICE CHOSEN by Andrea 23/12 15:12: "Mark - Normal" WTUK291rZZ9CLPCiFTfh (replaces Sebastian for new videos), eleven_v4, `agents/eleven.py script voice 1 0.24`. Wait for the parachute numbers before producing.
- Voice: ElevenLabs connector works (0.5 credits per character, Sebastian, tags [casual, fast-paced], no speed-up: `agents/eleven.py script voice 1 0.28`). `clear()` in sound.py removes the boxy 700 Hz. Reference film: `paper/videos/chute.js`.
- Target: the same LEVEL as Ricks Clips in style, colour, shadows, cuts, music and voice; stories are ours. Never his characters, his sets, his shots or his voice recordings.
- Read agents/STUDIO_22-12.md (measured gaps) before anything else. New agent HOOK MASTER (agents/hook_master.md) works before the script and has a veto.
- Every hero object is a textured 3D model from `paper/blender/`; no box ships, no flat cards for big things. Captions: plain white, smaller, like Rick (done in `caption()`).
- Before a render: `agents/misura.py`, `agents/misura_audio.py`, `agents/misura_vuoto.py`.
- Setup adds: `pip install --break-system-packages bpy`; CC0 props: clone the three KayKit repos into /tmp/kk (see `paper/blender/things.py`).
- **Night study 22-23/12: read `miglioramento/` (DIARIO first, then 08, 09).** When Andrea reopens production start from `miglioramento/prove/FINALE_golf.txt` and the still test `paper/videos/zz_golf.js`. New helpers: `paper/shots.js`, `paper/models.js`. Script check: `python3 agents/misura_copione.py`. A story device never returns within 5 videos.

## UPDATE 22/12 evening (wins over older lines in this file)
- Andrea schedules EVERYTHING himself in YouTube Studio: 15:30 / 19:30 / 22:30 Rome until at least 1 January, extras at 13:30. Do not call a video "scorta" with him: every finished video gets a proposed day and time (dates in REGISTRO and in indice.py QUANDO, branch `scorta`).
- Voice in chat sessions: ElevenLabs WEBSITE in his Chrome (Sebastian, Eleven v4), about 1,100 credits per video (1 credit per character). He types passwords himself, only in the page.
- Look: `engine.js` + `parts.js` (brush outline, wedge eyebrows, shade that follows the sun). In clean films a change of act is a 5-frame dissolve; `cut: true` = hard cut, `dis: false` = old whip.
- Film shape: 8 worlds, one travelling camera each, 1-2 hard cuts. Models: `videos/truce.js`, `lemon.js`, `carrots.js`, `samoa.js`. Signs go ABOVE the head of the character, on a tall post: they stay in frame in every close-up.
- One CRITICO subagent can judge several films in one run (cheaper).

## Pending (updated 21/12)
- The old Napoleon draft 27e70054-... must NOT be published: Andrea uploaded Napoleon himself (scheduled 23/12 15:30) and Emu War (24/12 15:30). Publishing the old draft would make a duplicate.
- 8-soda-jet (cycle 21/12, APPROVED 6.8) is on the `pronti` branch: it was NOT scheduled because this scheduled task's repo set does not include andreaprova2378-oss/dumb-but-true-media (push denied). It was sent to Andrea for 22/12 19:30. Checked 22/12 07:50 with vidiq_user_videos: it IS on the channel, scheduled 22/12 19:30 (done).
- bats (bonus 21/12, "The Bat Bomb That Burned Its Own Base", APPROVED 6.5, old Remotion engine, Kokoro am_michael) is IN SCORTA (branch scorta, scorta/2026-12-21-bats): vidIQ limit reached, and by the new rule a free-voice video is NOT scheduled ("pronto, aspetta la voce"). A vidIQ draft 2b15aa78-5fc9-479f-aad7-bd33a1ca323b is saved but must NOT be published unless Andrea asks (duplicate risk). Andrea may take it from scorta himself.
- vidIQ free limit: 3 YouTube uploads a day (reset at midnight Pacific = 09:00 Italy). Andrea's manual uploads through vidIQ count too.
- containsSyntheticMedia: always false (non-realistic cartoon, Andrea's answer).

- **Stock week (Andrea, 22/12 13:37: 3 videos a day this week):** scheduled through vidIQ: whale 22/12 22:30, lake 23/12 22:30, maple 24/12 19:30.
  Andrea schedules the other ten HIMSELF in YouTube Studio: ghost 24/12 22:30, babymail 25/12 19:30, robot 25/12 22:30, marathon 26/12 19:30, jack 26/12 22:30, meat 27/12 19:30, vasa 27/12 22:30, dagenh 28/12 15:30, coffee 28/12 19:30, umbrella 28/12 22:30.
  vidIQ drafts for these ten exist: do NOT publish them unless he asks (duplicates).
- **rats is a DUPLICATE story**: "Why Paying for Rat Tails Made More Rats" is on the channel since 21/12. Do not schedule it. Before choosing a story ALWAYS check the titles on the channel too (vidiq_user_videos), not only REGISTRO and IDEE.

## Backlog (20/12)
All backlog videos are already scheduled: Napoleon 23/12, Emu War 24/12 (done by vidIQ 21/12); Great Stink 25/12, Eiffel 26/12, Clock 27/12 are being scheduled by Andrea himself in YouTube Studio. Do NOT upload any of them.

## Publishing slots (rule for EVERY video, daily or bonus) — PAUSED since 21/12: see "NO SCHEDULING" in step 2
- Two slots a day: 15:30 and 19:30 Europe/Rome. Schedule each finished video in the FIRST FREE slot from tomorrow on
  (check scheduledPublishAt and publishedAt with vidiq_user_videos, channel UC00qFM83PLHYoUE8tmCriCw; until 27/12 the 15:30 slots are taken by the backlog).
- vidIQ limit: 3 uploads a day (reset 09:00 Italy). If the limit is reached, put the video in `scorta` (see below) and
  the next cycle uploads the oldest video in `scorta` first, then its own.

## Stock (bonus cycle)
- The "bonus" cycle makes an extra video with the same full process (reviews included, PERMANENT GOAL included) and (while scheduling is paused, always) puts the mp4 + txt (title/description/tags) on the `scorta` branch of this repo (`scorta/<date>-<name>.mp4` + `.txt`) and records it in REGISTRO as "in scorta".
- If the daily cycle cannot finish its own video (errors, usage limit, render failed), it takes the oldest video in `scorta`, schedules it in its place and marks it as used in REGISTRO.
- Andrea can also take videos from the stock and schedule them himself.
- After adding a video to `scorta` run `python3 indice.py` on that branch (update the dates in QUANDO) and push: it rebuilds the README page Andrea uses, https://github.com/andreaprova2378-oss/dumb-but-true/tree/scorta

## Calendar
- 19:30 Europe/Rome: the daily video from the cycle (scheduled for the next day).
- 15:30 Europe/Rome: the backlog videos of 20/12 (branch `pronti`) until 27 December (see the section above). Do not use the 15:30 slots for anything else until then.
- The finished mp4s are not on main: if you need them, they are on the `pronti` branch (`git clone --depth 1 -b pronti ...`).
