# Dumb But True — the agent house (daily cycle)

YouTube Shorts channel "Dumb But True" (id UC00qFM83PLHYoUE8tmCriCw): cartoon true stories in English, in the style of "Ricks Clips".
Owner: Andrea (Italian). Write messages to him in Italian; write the videos in English.
Read first: agents/OBIETTIVI.md (goals), agents/CASA_AGENT.md (roles), GUIDA_STILE.md (lessons, the newest at the bottom), agents/REGISTRO.md (what has already been done), agents/IDEE.md.

## Setup in a new session (about 5 min)
1. Put the repo at /home/claude/shorts. The scripts use that path: `ln -s "$PWD" /home/claude/shorts`, or clone it there.
2. `cd /home/claude/shorts && npm ci`. Chrome is at /usr/bin/google-chrome. Render with `--gl=swangle`, 2 workers maximum (OOM with more).
3. Free voice: `pip install --break-system-packages kokoro-onnx soundfile`. Then into /home/claude/tts download
   kokoro-v1.0.onnx (save it as kokoro.onnx) and voices-v1.0.bin (save it as voices.bin) from
   https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/

## Daily cycle (one video)
1. CREATIVO: take the first story in agents/IDEE.md that is not in REGISTRO.md. If fewer than 3 are left, run agents/creativo.md as a subagent.
2. CREATORE:
   - Script ~140-150 words, 45-60 s, following GUIDA_STILE.md, in <name>/script.txt + SCRIPT.md (facts + sources).
   - Voice: `python3 agents/tts.py <name>/script.txt <name>/voice <voice> 1.1`. Rotation: liam -> michael -> adam. Note the voice in REGISTRO.
   - Video: copy the closest folder in src/videos/ (rats is the most recent and is a template with 4 sets, rat cards, screen-space POPS, focus and sun per act) into src/videos/<name>, rewrite story.ts / cast.ts / world.ts and register it in src/Root.tsx.
   - `npx remotion bundle src/index.ts --out-dir build_<name>`, about 15 stills with stills_*.sh (copy and rename it). Check them yourself.
3. CRITICO + SPETTATORE (2 subagents with agents/critico.md and agents/spettatore.md) on the stills, then fix the problems.
4. Full render with render_*.sh (2 workers, about 35-45 min; poll it in the same turn with sleep ≤ 600 s, because background programs die when the reply ends).
   Audio: copy rats/audio/mix.py (no saturation, -14 LUFS), concat the parts + mix, then QA: flick.sh, ebur128 ~-14, contact sheet.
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

## Pending (updated 21/12)
- The old Napoleon draft 27e70054-... must NOT be published: Andrea uploaded Napoleon himself (scheduled 23/12 15:30) and Emu War (24/12 15:30). Publishing the old draft would make a duplicate.
- 8-soda-jet (cycle 21/12, APPROVED 6.8) is on the `pronti` branch: it was NOT scheduled because this scheduled task's repo set does not include andreaprova2378-oss/dumb-but-true-media (push denied). It was sent to Andrea for 22/12 19:30. Andrea is scheduling it himself (21/12): check with vidiq_user_videos and, only if it is not on the channel, schedule it in the first free slot.
- vidIQ free limit: 3 YouTube uploads a day (reset at midnight Pacific = 09:00 Italy). Andrea's manual uploads through vidIQ count too.
- containsSyntheticMedia: always false (non-realistic cartoon, Andrea's answer).

## Backlog (20/12)
All backlog videos are already scheduled: Napoleon 23/12, Emu War 24/12 (done by vidIQ 21/12); Great Stink 25/12, Eiffel 26/12, Clock 27/12 are being scheduled by Andrea himself in YouTube Studio. Do NOT upload any of them.

## Publishing slots (rule for EVERY video, daily or bonus)
- Two slots a day: 15:30 and 19:30 Europe/Rome. Schedule each finished video in the FIRST FREE slot from tomorrow on
  (check scheduledPublishAt and publishedAt with vidiq_user_videos, channel UC00qFM83PLHYoUE8tmCriCw; until 27/12 the 15:30 slots are taken by the backlog).
- vidIQ limit: 3 uploads a day (reset 09:00 Italy). If the limit is reached, put the video in `scorta` (see below) and
  the next cycle uploads the oldest video in `scorta` first, then its own.

## Stock (bonus cycle)
- The "bonus" cycle makes an extra video with the same full process (reviews included, PERMANENT GOAL included) and schedules it like the daily one, in the first free slot.
  Only if the vidIQ limit is reached it puts the mp4 + txt (title/description/tags) on the `scorta` branch of this repo (`scorta/<date>-<name>.mp4` + `.txt`) and records it in REGISTRO as "in scorta".
- If the daily cycle cannot finish its own video (errors, usage limit, render failed), it takes the oldest video in `scorta`, schedules it in its place and marks it as used in REGISTRO.
- Andrea can also take videos from the stock and schedule them himself.

## Calendar
- 19:30 Europe/Rome: the daily video from the cycle (scheduled for the next day).
- 15:30 Europe/Rome: the backlog videos of 20/12 (branch `pronti`) until 27 December (see the section above). Do not use the 15:30 slots for anything else until then.
- The finished mp4s are not on main: if you need them, they are on the `pronti` branch (`git clone --depth 1 -b pronti ...`).
