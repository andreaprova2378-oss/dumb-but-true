# Virtual Critic: our cartoon Shorts vs "Ricks Clips"

Material reviewed: hook sheets (first 3 s at 5 fps) and 1 fps sheets for all 6 videos, the 3 scripts, GUIDA_STILE.md and stats.txt. I could not hear the audio, so the audio notes are inferred from the pictures and the stats only.

**Verdict in one line:** our sets and characters now look like Ricks at thumbnail size. The gap is in how the camera, edit and staging deliver each beat. Ricks moves through one living set. We slice a flat set into 55 pieces. And the trend is getting worse: hard cuts went **26 (gimli) -> 40 (nobel) -> 54 (clock)**.

---

## 1. Scorecard (1-10)

| Dimension | ricks1 jar | ricks3 teleport | ricks5 railroads | our1 gimli | our2 nobel | our3 clock |
|---|---|---|---|---|---|---|
| Hook (first 2 s) | 9 | 9 | 9 | 3 | 5 | 4 |
| Story / script structure | 9 | 9 | 9 | 6 | 8 | 6 |
| Visual clarity per beat | 8 | 9 | 8 | 6 | 6 | 5 |
| Character appeal & acting | 8 | 7 | 9 | 4 | 6 | 5 |
| Environment richness | 10 | 7 | 9 | 4 | 6 | 5 |
| Lighting & color | 9 | 8 | 9 | 4 | 6 | 5 |
| Camera work | 9 | 6 | 10 | 4 | 5 | 4 |
| Transitions / continuity | 9 | 8 | 9 | 5 | 4 | 3 |
| On-screen text / graphics | 8 | 9 | 7 | 6 | 6 | 5 |
| Ending | 9 | 9 | 10 | 6 | 6 | 4 |
| **Average** | **8.8** | **8.1** | **8.9** | **4.8** | **5.8** | **4.6** |

Why our three scored the way they did:
- **our1_gimli:** the hook is a date ("In 1983"), which GUIDA_STILE.md says never to do, over 3 s of an almost identical plane on a sky. The tarmac is grey and empty, the light is flat midday, and the characters are small and upright. Its strengths are the readable "x 1.77" clipboard and the KG/LB tags.
- **our2_nobel:** the best of ours. It has the best script, a dense jar shelf, a sunset street with an army, and a creative macro "acid molecules grab gold". Its weaknesses: the hook shows an empty jar for about 1.2 s before anything happens, and 40 cuts plus several muddy cross-fades give double exposures ("while", "they").
- **our3_clock:** newest, but it regressed on hook, transitions and ending. Details below.

---

## 2. Where Ricks beats our3_clock: what they do and how to do it in our engine

Ricks wins on all 10 dimensions. In order of impact:

### 2.1 Transitions / continuity (Ricks 9, ours 3)
**What Ricks does.**
- ricks1 has 7 hard cuts in 65 s. The picture still changes about every 2 s, because the camera is always travelling.
- Push-in from a medium shot to a macro of the dragon head (hook, 0.8-2.0 s).
- Pull-back past the jar, whose lid sweeps across the lens as a foreground wipe, into the throne room ("and / told the emperor").
- A 5-second orbit around the jar ("dragons around the jar, a ball, a frog's").
- A crane down from a huge army to the emperor on a balcony ("biggest in the world").
- A push into the frog's bowl ("even a").
- ricks5 links locations with whip pans smeared by motion blur ("And / first / whole" are three fully blurred frames), not cuts.
- ricks3 uses graphic match cuts: the booth stays in the **same screen position** while the background swaps from New York to Tokyo to the blueprint. It also uses white flash frames and a split screen.

**What we do.** About 54 hard cuts in 64 s, so the average shot lasts **about 1.2 s**. Nearly every caption phrase gets its own camera, even when the set does not change. In the experts room alone there are 5 re-angles in 4 s (frames 2-7). We also have 300 ms cross-fades that leave ghosted double exposures: frame 8 ("You"), the globe with Harrison's face ghosted in (frame 27), and the ship over the workshop (frame 47).

**How to replicate.**
- **One act = one set = one continuous shot.** Put every location of an act into the same three.js scene, about 30-50 m apart. Drive the camera along a `CatmullRomCurve3` with hold-move-hold keyframes snapped to word timestamps. You get a new composition every 1.5-2.5 s with no cut.
- **Push-through:** dolly into an object until it fills the frame (clock face, porthole, the king's pocket watch). On the frame where it covers the screen, swap to the next set. That set starts from the same object.
- **Match cut on shape:** this story has a built-in circle motif. Pocket-watch face -> sun disc -> globe -> moon -> ship's porthole -> the king's watch. Keep the circle at the same screen position and size across the cut, like Ricks' booth.
- **Whip pan:** rotate the camera about 90° in 4-6 frames. Fake the motion blur by rendering 4-6 sub-frames per output frame and averaging them, only on whip frames, so the CPU cost stays small. Hide the set change in the middle frame.
- **Foreground wipe:** a mast, sail, character or table edge passes within 0.5 m of the lens. Swap scenes while it covers the frame.
- **White flash:** 2 frames, kept only for time jumps (the "81 DAYS" flash is right).
- **Remove cross-fades entirely.** None of the reference videos shows a blended double exposure except ricks5's single "halfway" dissolve.

### 2.2 Camera work (Ricks 9-10, ours 4)
**What Ricks does.**
- The camera sits low (knee or track height) with a wide lens: ricks5's rails converge to a vanishing point, and the character is shot from below with the train behind him.
- There is almost always a near foreground element, blurred by depth of field: the jar lid, the candle bowl, the rail, the throne arm.
- The camera orbits while the character acts (ricks5 hook: a 180° arc around the man sawing while the train headlight grows).
- Top-down cutaway inside the seismometer (ricks1 rows 7-8), and a drone fly-over of the canyon bridge in the ricks5 finale.

**What we do.**
- Eye-level, frontal, centred, almost static. The hook is a passport photo of Harrison with a slow zoom.
- Our only foreground element is a mast, and it reads as a purple slab covering half the frame (frames 29-31, 42-44).

**How to replicate.**
- Set the default `fov` to 65°. Put the camera at y = 0.6-1.0 m (below the characters' heads), tilted up 5-10°.
- Give every shot a `fg` slot: a prop placed 0.8-1.5 m from the lens, off-centre, covering at most 25% of the frame, and blurred by the depth of field. A mast must be thin, curved and lit, not a flat box.
- Hero props get macro shots: the H4 watch fills 70% of the frame, the camera orbits it and the balance wheel turns.
- Never leave a frame static. Use a minimum 2-3%/s drift, plus a decisive move on the key word of each sentence.
- Add a "crane-down" preset (from a wide crowd or ship to a character) and an "orbit" preset (±35° around the hero).

### 2.3 Hook (Ricks 9, ours 4)
**What Ricks does in 0-2 s.**
- The character is already *doing* the absurd action, with the prop in hand: ricks1 pushes a ball into a dragon's mouth, ricks5 saws a rail with a train coming.
- The camera move reveals the strange object in macro by about 1 s.
- In ricks3, the premise pays off inside 2 s: he walks into the booth, there is a flash, and he steps out in Tokyo.

**What we do.**
- Harrison stands frontal and **grinning** while the line says "the smartest men in England laughed at him", so the emotion contradicts the line.
- He holds a watch on his chest, which plays a confusing "shatter" burst at 1.0-1.4 s.
- The word caption sits **on top of the watch face**, so it hides the hero prop.
- Nothing moves until a cut at 2.2 s.

**How to replicate.**
- Open on the action: Harrison on a rolling deck in a storm, holding up a pocket watch while a giant pendulum clock beside him swings wildly and topples.
- Or do the mockery in the first frame: an expert's laughing face fills the foreground and Harrison is small behind him with the watch. That is the camera telling you he is the underdog.
- Add a lint rule: the shot under word 1 must contain motion of the character or prop, not only of the camera.
- Add a second lint rule: the caption rect must not overlap the hero prop's screen rect. Project the prop's bounding box and nudge the caption or recompose.

### 2.4 Ending (Ricks 9-10, ours 4)
**What Ricks does.** The last shot is the payoff spectacle, timed to the last word:
- ricks5: the rails warp sideways, the train goes over and the video ends on a fireball frame.
- ricks1: a cross-section of the earth with a glowing crack under the empire.
- ricks3: gravestones "HERE LIES YOU", then a 5-star "PERFECT!" review card, an ironic contrast.

**What we do.** We push in on an old man smiling ("eighty years old"). That is a fact, not a payoff, and the image restates the audio.

**How to replicate.**
- End on an image that changes the meaning (see the script section): a modern phone's blue location dot, a ring of satellites whose clocks tick, a match cut from H4's face to a phone's clock.
- Alternatively, reverse the opening: the same experts' faces, now silent and purple.
- The final frame sits on the last word, with the camera still moving.

### 2.5 Environment richness (Ricks 10/9, ours 5)
**What Ricks does.**
- The throne room has stained glass, candelabra, red drapes, patterned rugs, a throne with crest and guards.
- The aerial shot shows thousands of soldiers in ranks and a full city.
- The canyon has strata, telegraph poles and a station hall with banners and newspapers.
- Every set is full to the frame edge and the props are oversized (the dragon heads, the jar).

**What we do.**
- The workshop is good (clocks on the wall, bench).
- The experts room is a white wall with three red banners and five men in a row; the top 40% of the frame is empty wall.
- The ships are box hulls with flat grey square sails, no rigging and 3-4 tiny crew.
- The wreck is a dark-blue blob with "CRASH!" stamped three times.
- The throne room is a red curtain, an orange chair and a small king.
- The analogy cuts to a generic green field with a red car from another world.

**How to replicate.**
- **Prop budget:** at least 25 distinct props per set, filling the frame edges.
- **Instanced crowds** (InstancedMesh of character cards): ≥15 experts around a long table with candles and papers, ≥30 courtiers and guards, 8-10 sailors on deck plus rigging lines (thin cylinders), barrels, lanterns, coiled rope, and foam/whitecap cards on the sea.
- **Scale:** the hero prop at 1.5-2x real size (H4 as big as Harrison's head in close-up; the giant longcase clock on deck).
- **Wreck:** rocks breaking the surface with splash cards, ships tilting 30°, tiny sailors in the water, and a lightning flash of 1-2 frames. This is the stakes moment and it currently has no people in it.
- **Analogy in-world:** stage the analogy inside the story world, not in a new one. If the analogy becomes the phone-call one (section 4), show two clocks side by side on the ship's table.

### 2.6 Lighting & color (Ricks 9, ours 5)
**What Ricks does.**
- Motivated, colored light: candle glow with bloom, light shafts through windows, a backlit sunset sun disc, a moonlit night in blue and violet with warm windows.
- Glowing yellow-to-magenta rails show heat in ricks5.
- Strong value contrast and complementary pairs (orange/blue, purple/gold).

**What we do.**
- Orange-on-orange in the workshop, white-on-white in the experts room, flat blue at sea. Little value separation.
- Characters do not separate from backgrounds (no rim).
- The night and sunset shots (frames 12-15 and 48-49) are our best and prove the presets work.

**How to replicate.**
- Add a rim term to the toon shader: a fresnel band, color = complementary to the key light.
- Add emissive candles and lanterns with a bloom pass.
- Add light-shaft cards: additive gradient quads or cones from windows.
- Assign each act a palette: workshop = warm candle and teal shadows; sea = cold day; disaster = night storm with lightning; vindication = golden hour; ending = cool blue screen-light.
- Keep at least 40% of each frame in a darker value band so characters and captions pop.

### 2.7 Character appeal & acting (Ricks 8-9, ours 5)
**What Ricks does.**
- Characters lean, crouch, saw, sit on a beam with legs dangling, and grip a cane with a hand on the hip.
- Faces change every 0.5-1 s (sly -> wink -> smirk in the ricks5 hook).
- Angry characters go purple with steam (we copied this, and it works in frames 55-56).
- Characters often fill half the frame, shot in 3/4 view.

**What we do.**
- Ramrod-straight frontal cards with the arms down. Expressions sit for 2-3 s.
- In the experts room the characters are about 25% of frame height.
- The billboards always face the camera, so any orbit looks fake.

**How to replicate.**
- Add 3/4-left and 3/4-right card variants and pick by camera azimuth relative to the character's facing. Otherwise lock the card yaw to world space and limit orbits to ±35°.
- Add per-card lean (z-rotation ±15°), squash-stretch on accent words, and a "holding prop" pose with the prop parented to the hand.
- Add an expression keyframe on every sentence. Animate the mouth on quoted lines (the guide already asks for this).
- Dialogue framing: the speaker's head is 40-60% of frame height.

### 2.8 Visual clarity per beat (Ricks 8-9, ours 5)
Ricks gives each sentence one readable idea in the frame centre: a counter ticking past 1.2 billion, a booth, a blueprint arc with a red X.

Our unclear beats:
- **Map card (frames 33-34):** cropped and illegible, with green blobs.
- **"They went crazy" (43-44):** a static clock on a deck. Nothing goes crazy.
- **"The Earth spins at a steady speed":** a still globe.

**Fix:** every beat must show the verb. The deck rolls ±15°, the pendulum swings out of phase and the clock face spins. The globe visibly rotates under a sun with a noon marker. A diagram must be diegetic: draw it on the ship's chart table or as a Ricks-style blueprint overlay on the real ship.

### 2.9 On-screen text / graphics (Ricks 7-9, ours 5)
Ricks' graphics are diegetic or designed: a "TELEPORTS TODAY" board, a "FIRST LINE IN GETS IT ALL!" banner, a newspaper, a blueprint with labels, a phone review card. Pop text is rare.

Ours:
- "HA!" is clipped by the top edge (frames 3-4, hook 12-14).
- "CRASH!" is repeated on three static frames.
- The "£20,000 REWARD" poster and "81 DAYS" are good: more of this.

**Fix:**
- Pop FX go only inside a safe area (y between 12% and 60%) and use an overshoot animation. One pop per beat, never the same pop twice in a row.
- Add a diegetic counter for the stakes (sailors lost: 0 -> 1,400 ticking on a harbour board).
- Show the two times side by side (ship clock 12:00 vs home watch 15:00) with a distance line on the globe. These are the clock video's equivalent of the teleport counter.

---

## 3. Transition classification (from consecutive 1 fps frames)

### ricks1_jar (65 s, 7 hard cuts)
- **Hook 0-2 s:** continuous push-in from the medium shot to the dragon macro. At about 2.4 s a pull or whip back past the jar lid, a foreground wipe into the throne room.
- **Frames 2-7:** same set, re-angles joined by a dolly; 5-6 are motion-blurred (a whip).
- **Frames 8-13:** continuous orbit around the jar.
- **Frames 13-17:** a blurred push, then an aerial crane over the army down to the balcony.
- **Frames 20-26:** push-through into the bowl and reflection. The emperor/banquet/throne beats are probably cut.
- **Frames 27-32:** tracking through the city gate, then a sunset tracking shot. Likely 1-2 cuts.
- **Frames 33-45:** the night jar orbit, a push-in through the prison bars, a pan along the wall walk.
- **Frames 46-48:** a cut to the morning, then a tilt up the smoke.
- **Frames 49-57:** top-down rotate in the cutaway interior, then a dolly to the side view and onto the ball.
- **Frames 58-64:** a dissolve or cut to the mountains, a crane to the jar, then a push down into the earth cross-section.

**Mix:** about 75% continuous camera moves (orbit, push, crane, track), about 10% whips with blur, about 15% hard cuts. **Average shot between hard cuts ≈ 8 s; a new composition about every 2 s.**

### ricks3_teleport (54 s, 2 hard cuts by the detector)
Flat 2D, so many changes are designed transitions the detector does not count:
- **Hook:** pan, then a white flash, then a graphic match (booth fixed in place, New York -> Tokyo), then a swap or zoom-out to the counter hall.
- **Body:** horizontal slides between rooms (airport, office, grandma, sushi); a split screen (Tokyo over New York, frames 23-31) with the booth matched in both halves; a push-in on the booth (20); a match from the street booth to the blueprint booth in the same position (37-44); the gravestones (46-47) to the phone close-up to the review card (50-51), probably cuts.

**Mix:** about 40% match cuts or graphic swaps, 25% pans or slides, 15% flashes or wipes, 20% plain cuts. **Average shot ≈ 2 s per composition; true continuous takes run 5-15 s.**

### ricks5_railroads (65 s, 7 hard cuts)
- **Hook:** a 180° orbit while he saws, then the camera backs down the track while he stands and walks.
- **Frames 3-11:** a long fly-over: canyon wall, bridge, then three frames of heavy-blur whip ("And / first / whole") into the station.
- **Frames 12-14:** a tracking shot along the workers sitting on the beam.
- **Frames 15-23:** low on the track with the character, a whip to the purple-face reaction, then a two-shot dolly.
- **Frames 24-31:** a crane down the platform, a pan through the carriage windows, a pull-out to the station with newspapers. Probably 1-2 cuts.
- **Frames 32-47:** a macro dolly along a rail that glows hotter from May to July, then a dolly back to the two-shot.
- **Frames 48-55:** low push down the converging rails (time-lapse colour), then a push-in on the boss's face.
- **Frames 56-64:** a rail-level dolly into heat haze, a dissolve ("halfway"), a drone over the bridge, the rails warp, the train goes over, then the fireball.

**Mix:** about 70% continuous moves, 15% whips with blur, 5% dissolve, 10% cuts. **Average shot between hard cuts ≈ 8 s; a new composition about every 2 s.**

### our3_clock (64 s, about 54 hard cuts)
- **Frames 0-1:** a static push-in.
- **1 -> 2, 2 -> 3, 3 -> 4, 4 -> 5, 5 -> 6:** hard cuts, all inside the same experts room.
- **7 -> 8:** a cross-fade (ghost), then a cut to the ships.
- **11 -> 12:** a cut to night; **14 -> 15:** a cut to a closer angle.
- **Frames 16-21:** a cut, then cuts inside the storm.
- **21 -> 22:** a cut to the reward room; **24 -> 25:** a cut to the workshop; **26 -> 27:** a cross-fade to the globe (ghost).
- **Then a cut on nearly every second:** deck, map, car, workshop, pendulum, deck, workshop, a cross-fade to the sunset ship (ghost), a flash, the night ship, the sailor, the experts, the king, Harrison, and the close-up.

**Mix:** about 85% hard cuts, about 8% cross-fades with visible double exposure, about 5% slow push or drift, 1 flash, **0 whips, 0 match cuts, 0 push-throughs, 0 orbits.** **Average shot ≈ 1.2 s; a new composition about every 1-2 s**, so the information rate is similar to Ricks but delivered as a slideshow instead of a ride.

**Key insight:** Ricks and we change the picture at about the same rate. Ricks spends 85-90% of those changes on camera motion, we spend 85% on cuts. Cutting less does not mean slower; it means moving the camera to the next composition.

---

## 4. Script: clock vs the Ricks formula (GUIDA_STILE.md)

| Formula step | Clock script | Verdict |
|---|---|---|
| 1. Hook: "He" + absurd action, no name or date | "He built a clock to save sailors' lives, and the smartest men in England laughed at him." | Correct form, weak content. Building a clock is not absurd and cannot be seen. Ricks hooks are a weird physical act: sawing gaps in a railroad, a ball in a dragon's mouth, gold into acid. |
| 2. Mockery in quotes | "A clock? On a ship? The first wave will smash it!" + "Pure luck." | Good. The second mock is buried; give it a reaction-shot beat. |
| 3. Stakes | Fog, four warships, more than a thousand drowned | Present but abstract: no character we follow onto that ship, shown as "CRASH!" text. |
| 4. "You see," | Line 3 | OK. |
| 5. Everyday analogy | "Like knowing how far a car went just by checking how long it's been driving." | **Weak and partly wrong.** Elapsed driving time needs speed. The real mechanism is a *time difference* between two places. Better: "It's like calling a friend abroad: if it's noon for you and three for them, you know you're far apart, and exactly how far." One idea, everyday, correct. |
| 6. Escalation | "So he spent thirty years building one that didn't." | **Missing.** Thirty years in one line. Ricks spends a third of the runtime escalating (ricks5: May -> July, coin test, boss thrilled, "your gaps are wrong", hottest day). Use the real arc: a huge brass clock, "not good enough"; a second and third clock, more years; he is old; then the twist that the winner is **small**, a pocket watch. Shrinking clocks are an escalation you can show. |
| 7. Mocked -> proven right | Test: 5 seconds in 81 days | The payoff happens off the mockers' faces. Cut back to the same experts' room: silence, a dropped quill, purple faces. That visual rhyme is the "HA RAGIONE" moment. |
| 8. Twist ending | "He finally got his prize. He was eighty years old." | Bittersweet fact, not a twist. **Fact risk:** per the sources, Parliament paid £8,750 in 1773. That is not the Longitude prize, which the Board never formally awarded him. "Got his prize" is loose; check before you publish. A stronger last line: "Today your phone finds you the exact same way: by comparing clocks." This is true of GPS, it ties to the viewer, and it ends on an image (blue dot on a map, satellites ticking). Or the guide's question ending: "Would you have kept going for thirty years?" |

Also missing:
- **A second voice-acted character line in the middle.** Ricks uses 1-3 lines spread through the video, and our middle (lines 5-10) is pure narration.
- **A bottom-of-the-pit moment.** Harrison is old, the money is refused, and the clock is taken away. In real history the Board seized his clocks and made him take them apart; verify before using.

Suggested hook rewrites (all visual):
- "He tried to beat the ocean... with a pocket watch."
- "The smartest men in England said a clock would kill sailors. A carpenter built one anyway."

The other two scripts, briefly: gimli breaks rule 1 (it opens with "In 1983" and a company name). Nobel follows the formula best (action hook, quoted mockery, a pickpocket analogy, a "Same gold. Second Nobel Prize." twist). Use nobel as our internal template.

---

## ENGINE CHANGELIST

The 10 highest-impact changes, in order. Each has a check.

1. **[edit] Cut budget.** At most 10 hard cuts per 60 s (Ricks: 2-7). Each act is a single continuous shot; a new composition every 1.5-2.5 s comes from camera hold-move-hold keyframes snapped to word timestamps, not from cuts.
   *Check:* `ffmpeg -vf "select='gt(scene,0.3)'"` gives ≤10 events. Our current value is 54.

2. **[edit] Transition library replaces cuts and cross-fades.** Implement `pushThrough(object)`, `matchCut(shapeA, shapeB)` (same screen position and size), `whip(dir)` with 4-6 sub-frame motion blur, `fgWipe(prop)`, and `flash(2f)` for time jumps only. Remove all cross-fades.
   *Check:* no rendered frame contains a blended double exposure; each act boundary uses one of the 5 types.

3. **[script] Rewrite the clock script to the formula.** Visual absurd hook; stakes with one named-by-role sailor; 3-step escalation with shrinking clocks; a mid-video quoted line; vindication shot in the experts' room; the phone/time-zone analogy; a GPS-phone or question ending. Fix "got his prize".
   *Check:* the script has ≥3 quoted lines, ≥3 escalation sentences, and the last line is an image or a question, not a statistic.

4. **[camera] New camera defaults.** FOV 65°, height 0.6-1.0 m, tilt up 5-10°, a mandatory `fg` prop within 1.5 m (blurred by depth of field) in ≥70% of shots, never a static frame, plus `orbit(±35°)`, `craneDown` and macro hero-prop presets.
   *Check:* the shot JSON has an `fg` field; zero shots with camera velocity 0 for more than 0.5 s.

5. **[character] Acting upgrade for billboards.** 3/4-view card variants chosen by camera azimuth (or yaw-locked cards); lean ±15°; squash-stretch on accent words; props parented to hands; mouth flaps on quoted lines; a new expression every sentence; speaker head 40-60% of frame height in dialogue beats. Add a lint rule that rejects an expression contradicting the line (a grin on "laughed at him").
   *Check:* in the hook, the hero is acting with a prop and their expression matches the line.

6. **[set] Density and scale pass.** At least 25 props per set; instanced crowds (≥15 experts, ≥30 courtiers or guards, 8-10 crew on deck); ships with rigging lines, barrels, lanterns and whitecap foam; hero prop at 1.5-2x scale; the wreck with rocks, splash cards, tilted hulls and people in the water.
   *Check:* prop count per set in the set definition; no frame with more than 30% empty flat wall or sky unless it is a deliberate establishing shot.

7. **[set] Lighting kit.** Fresnel rim light in the toon shader (complementary color); emissive candles and lanterns with bloom; window light-shaft cards; a new "storm" preset (lightning flashes of 1-2 frames) and a "candle interior" preset; one palette per act (warm/teal, cold day, storm night, golden vindication, blue ending).
   *Check:* each act's average hue differs by ≥40°, and characters separate from the background in a grayscale thumbnail.

8. **[fx] Show the verb, diegetically.** Every beat animates what the narration says: deck roll ±15° with the pendulum swinging out of phase, a globe rotating under a noon marker, two clock faces side by side (12:00 vs 15:00), a stakes counter on a harbour board, a blueprint overlay on the real ship. No standalone analogy worlds (the green field with a car).
   *Check:* zero static diagram cards; every analogy shot reuses a story set or character.

9. **[fx] Text-pop and caption rules.** Pops only inside the safe band (y 12-60%), with an overshoot animation, at most 1 per beat, no identical pop twice in a row. Captions at ~70 px (per the guide) must not overlap the hero prop's projected screen rect: auto-shift the caption or recompose.
   *Check:* zero clipped pops; zero caption-over-hero-prop frames. Currently "HA!" is clipped at the top edge and the hook caption covers the watch face.

10. **[audio] Sound the camera.** A whoosh on every whip or push-through, an impact on every match cut, a tick motif tied to the clock, a riser into the vindication beat and the ending, music ducked under quoted lines, an SFX on every pop. Keep speed-up ≤1.15x so the quoted lines can be acted.
    *Check:* SFX count ≥ number of transitions plus pops; this is inferred, since I could not listen.

Not checked: I could not hear audio (voice acting, music, SFX), so audio judgments are inferred from the pictures and stats.txt. Ricks transition types were read from 1 fps and 5 fps frames, so cut vs. fast whip is uncertain on a few beats, and ricks3's low detector count likely misses flat-2D cuts. The Harrison "prize" wording and the clocks-seized detail need checking against your sources before publishing.

---

# Review 2: our4_eiffel (after the ENGINE CHANGELIST)

Material: our4_eiffel_hook.jpg, our4_eiffel_1fps.jpg (61 frames), script_eiffel.md, and the stats line (61.0 s, -14.1 LUFS, about 8 hard cuts = 7 whip pans + 2 foreground wipes). As before, I could not hear the audio.

**Verdict:** a real step up. our3_clock averaged 4.6; this one averages 6.1. The slideshow is gone, nothing is ghosted, the night palette has glowing lamps and candles, and the faces finally act the line (suspicious, then shocked, then pink and sweating). What still separates us from Ricks is **staging**: the main subject isn't recognisable or big enough, the interiors are half empty, the camera only drifts, and pop-up text gets cut off at the frame edge.

## R2.1 Scores

| Dimension | our3_clock | **our4_eiffel** | Ricks average | What decided the our4 score |
|---|---|---|---|---|
| Hook (first 2 s) | 4 | **6** | 9.0 | Strong line. Low-angle night street, a deed in hand, the tower lit behind, a "SOLD!" stamp. But it's two men standing and grinning with no action, the tower is small in the background, and "SOLD!" is cut off at the right edge (hook frames 13-14). |
| Story / script | 6 | **7** | 9.0 | Action hook, 2 voice-acted quotes, the bribe logic, and the "sold it again" twist. But the hook gives away the payoff ("too embarrassed" is said twice), and the last line ("he was already gone") is weaker than "sold the Eiffel Tower again". |
| Visual clarity per beat | 5 | **6** | 8.3 | Most beats read. But the tower looks like an orange ladder (frames 5-7), dinner-table faces are 15-25% of frame height, the bribe is a tiny coin icon, and "on a train out of the country" is a train standing still. |
| Character acting | 5 | **6** | 8.0 | Expressions now match the lines and change: smile, suspicious, shock (frames 29-32); embarrassed pink with sweat (3-4, 48-50). Props are held (deed, money bag). Still upright, front-on and arms down; no three-quarter views and no leaning. |
| Environment richness | 5 | **6** | 8.7 | The street is good (facades, lamps, trees, extras). The hotel is medium (chandelier, curtains, candles, window onto the tower) but with big empty ceiling and tablecloth areas. The train is bare: no platform, steam or movement. |
| Lighting & color | 5 | **6** | 8.7 | Glow halos work, and the night/sunset palettes are attractive. But navy and red fill about 80% of the runtime, there is no rim light (characters are flat white), and there are no light shafts. |
| Camera work | 4 | **6** | 8.3 | Low and wide in the street, with foreground candles and glasses in the hotel. The movement is gentle drifts and pans only: no orbit, crane, close-up of the hero prop or push through an object. |
| Transitions / continuity | 3 | **7** | 8.7 | 8 cuts, whip pans with blur (frame 47), no cross-fades and no double exposures. Missing: match cuts and push-throughs. "SOLD! -> SOLD AGAIN!" is a callback, not a matched transition. |
| On-screen text / graphics | 5 | **5** | 8.0 | Good in-world ideas: the "LE JOURNAL: TOO COSTLY TO FIX!" paper, the FAKE panel, "MERCI" on the empty table. But **every second pop is cut off**: SOLD!, UGLY!, "?", "7,000 TONS", "MERCI !". The FAKE/REAL explanation is a small poster with no REAL counterpart in frame. |
| Ending | 4 | **6** | 9.3 | The police find an empty table with a MERCI note, a good gag. But it is static, low-energy, the card is cut off, and the last word is not the twist. |
| **Average** | **4.6** | **6.1** | **8.6** | |

## R2.2 Changelist status (judged only from the frames)

| # | Item | Status | Evidence |
|---|---|---|---|
| 1 | [edit] At most 10 hard cuts | **Done** | About 8 cuts; acts are continuous drifts. |
| 2 | [edit] Transition library, no cross-fades | **Partly** | Whips with blur, foreground wipes and no cross-fades: done. Push-through and match-on-shape: not used. |
| 3 | [script] Formula rewrite | **Partly** | Action hook, 2 quotes, logic beat, twist. But the hook spoils the payoff, there is no everyday analogy ("Think about it" is logic, not a comparison), and the last line is not the punch. |
| 4 | [camera] Low/wide defaults, foreground prop, signature moves | **Partly** | Low and wide in the street; candle and glass foregrounds in the hotel. Hotel shots are eye-level with an empty ceiling; no orbit, crane or hero-prop close-up. |
| 5 | [character] Acting upgrade | **Partly** | Expressions match the lines; props in hand; quoted lines show open mouths (flaps can't be confirmed at 1 fps). Not done: three-quarter views, lean, squash-stretch, and faces at 40-60% of frame height. |
| 6 | [set] Density and hero scale | **Partly** | Street dense, hotel medium, train bare. The hero prop (the tower) is neither recognisable nor hero-sized. |
| 7 | [set] Lighting kit | **Partly** | Glow halos done; night preset good. No rim light, no light shafts; the palette barely changes between acts. |
| 8 | [fx] Show the verb inside the story | **Partly** | The newspaper and FAKE panel are in-world. "Rusting" isn't shown, the bribe is a tiny icon, and the escape train doesn't move. |
| 9 | [fx] Safe-area pops, caption collisions | **Not done** | SOLD!, UGLY!, "?", 7,000 TONS and MERCI are cut off at the frame edge; the hook caption sits over the deed. |
| 10 | [audio] Sound on camera moves, ≤1.15x | **Unknown** | Can't hear it. The 1.12x speed is within the limit. |

## R2.3 The 6 most important remaining gaps vs Ricks, each with an engine fix

1. **The hook has no action; two men grin at the camera.** Ricks opens mid-act: sawing a rail, a ball into a dragon's mouth.
   *Fix [script/character/camera]:* open on the con man nailing a "FOR SALE" price tag to a tower leg, or slapping an oversized deed into the dealer's hands (the deed fills 40% of the frame), then pull back and crane up to reveal the whole tower. Give the hook-lint rule teeth: word 1 must sit on a prop or character animation (a hand moving, the paper changing hands), not only on camera drift. Make the two faces contrast (con man sly, buyer dazzled), not both grinning.

2. **The hero prop isn't iconic.** The tower is a stack of orange boxes and reads as a ladder or scaffold. Ricks' hero props (dragon jar, booth, rails) are big, detailed and recognisable at a glance.
   *Fix [set]:*
   - Build it from 4 curved legs (an extruded Bézier profile, splayed and meeting at the 1st platform), an arch between the legs, 3 platforms, a tapering shaft and an antenna top.
   - Put the lattice on with a canvas-drawn X-pattern alpha texture on tapered planes, not solid boxes.
   - Bronze-brown base colour with orange rust patches, since the script says "rusting".
   - In the hook and finale it takes 60-80% of frame height, shot from below.

3. **The interiors are half empty and the faces are small.** Hotel frames are 30-40% plain navy ceiling plus a bare tablecloth slab across the bottom third; dealers' heads are 15-25% of frame height.
   *Fix [camera/set]:*
   - Auto-framing: for dialogue beats, solve camera distance so the speaker's head bounding box covers ≥35% of frame height.
   - Over-the-shoulder shots: a blurred dealer's head and shoulder as foreground in every con-man shot, and the reverse.
   - Fill the ceiling (a coffered ceiling, curtain swags, the chandelier kept in the top third) and dress the table (plates, wine bottles, cigars, the forged documents spread out, a seating card per dealer).
   - Add a lint rule: no shot may have more than 25% of the frame in one flat colour.

4. **The camera only drifts.** Continuity is fixed, but there is no signature move per act.
   *Fix [camera/edit]:* one scripted signature move per act.
   - Act 1: crane down the tower to the street.
   - Act 2: a ±35° orbit around the table during "Gentlemen…", with yaw-locked cards.
   - Bribe: a close-up push into the money envelope, then a push-through into the train window.
   - Escape: a tracking shot beside the **moving** train (scroll the platform and posts past the camera, steam cards, wheel rotation).
   - Finale: a match cut from the "SOLD!" stamp to "SOLD AGAIN!" at the identical screen position and size.

5. **Pop-up text is cut off, and the explanation graphic is weak.** Changelist #9 was not applied, and the FAKE/REAL beat shows only a small FAKE poster.
   *Fix [fx]:*
   - Before rendering, compute each pop's screen bounding box at its **peak overshoot scale** and clamp it to x within 6-94% and y within 10-60%. Fail the build on any clip.
   - Clamp in-world cards (MERCI) to the frame too, or recompose.
   - Rebuild FAKE/REAL as two large side-by-side panels (each about 35% of frame width): FAKE official = hands off the money, red X; REAL official = hand out for a bribe, green tick. The con man steps from one to the other as the camera dollies across, so the logic is staged the way Ricks stages its blueprint.

6. **The bodies still don't act.** Upright, front-on, arms down; a con artist with no con-artist body language.
   *Fix [character]:*
   - Add three-quarter-left and three-quarter-right card variants chosen by camera azimuth.
   - Add pose presets: `leanIn` (15° toward the listener, hand beside mouth, for the whisper line), `hatTip`, `rubHands`, `hunch` (embarrassed buyer, shoulders up, head down), and `waveFromTrain` with the body moving with the carriage.
   - Squash-stretch of 5-8% on accent words.
   - Change the palette per act so the bodies separate from the backgrounds: warm gold hotel interior instead of navy, a grey dawn station for the escape, the street at night for the return.

Script notes for the next pass (not in the top 6, but cheap):
- Cut "and the buyer was too embarrassed to call the police" from the hook and replace it with a curiosity line, e.g. "…and the buyer thanked him." That keeps "too embarrassed" for the payoff.
- End on the twist: move "This time, the buyer called the police. But he was already gone." *before* the return, and make the final line "…and sold the Eiffel Tower. Again." over the matched SOLD AGAIN stamp.

Not checked: the audio and the actual mouth-flap motion (1 fps can't show either); camera speed is inferred from frame-to-frame change.

---

# Review 3: our5_emu (Emu War) and our6_bunny (Napoleon vs the Rabbits)

Material:
- The 1 fps and hook sheets for both videos.
- 12 full-resolution frames I pulled from each mp4.
- Both SCRIPT.md files.
- My own probe: emu is 58.6 s at -14.1 LUFS; bunny is 54.5 s at -13.7 LUFS. A scene-cut detector at threshold 0.3 finds only 2 hard cuts in each, so the other transitions are whip pans or defocus moves.

I still could not hear the audio.

## R3.1 Scores

| Dimension | our4_eiffel | **our5_emu** | **our6_bunny** | Ricks average |
|---|---|---|---|---|
| Hook (first 2 s) | 6 | **6** | **5** | 9.0 |
| Story / script | 7 | **8** | **8** | 9.0 |
| Visual clarity per beat | 6 | **6** | **7** | 8.3 |
| Character acting | 6 | **6** | **7** | 8.0 |
| Environment richness | 6 | **6** | **5** | 8.7 |
| Lighting & color | 6 | **7** | **4** | 8.7 |
| Camera work | 6 | **6** | **7** | 8.3 |
| Transitions / continuity | 7 | **7** | **7** | 8.7 |
| On-screen text / graphics | 5 | **5** | **6** | 8.0 |
| Ending | 6 | **7** | **8** | 9.3 |
| **Average** | **6.1** | **6.4** | **6.4** | **8.6** |

## R3.2 our5_emu: notes

**What works**
- **Script.** Strong hook line. A real escalation chain: the flock splits, the dam ambush, the gun jams, the truck, the bullets per bird. A good everyday analogy (dropped marbles), the major's quote as the twist, and the "And the emus? They're still there." callback. This is the best structure we have made so far.
- **Lighting changes by act.** Sunset desert, bright farm daytime, sunset again. The smug half-lidded emu close-up (about 1 s in) is our first truly appealing character. The emu crowds are dense, and the scoreboard "BIRDS: 1 ARMY: 0" is a good in-world idea.

**What fails**
- **The hook has no action.** Two soldiers stand frontal with the machine gun lying idle at their feet, and the emus stroll in. Nobody fires, and nothing scatters. The line promises a war; the picture shows a queue.
- **Depth of field focuses on the wrong layer.** In the dam shot ("emus") the major in the foreground is blurred while the background is sharp. The "9,860 bullets / 986 emus" sign, which is the punchline number, is blurred too ("bullets").
- **Text is cut off at the edges again.** "ARMY: 0", "1 MAJOR", "2 SOL…", "…PER BIRD". This is the third video in a row; changelist #9 is still not applied.
- **The key verbs are never animated.** "Split into tiny groups and ran" shows soldiers standing among standing emus. "Outran the truck" is a static wide shot of a truck with one emu by a wheel. The marbles in the analogy are tiny in the bottom corner.
- **The soldiers act only with their faces.** They stand upright; nobody aims, ducks or chases.

**Fact check**
- The major's line is paraphrased as "he could **beat** any army in the world". Meredith said a division with the birds' bullet-carrying capacity "would **face** any army in the world". Change it to "take on" or "face".
- "This will take a few days" is invented dialogue. That is acceptable as dramatization, but it is not a historical quote.
- "After a month": the operation ran in two phases, early November to about 10 December 1932. That is fine.
- The 986 kills and 9,860 rounds are Meredith's own claims. Fine to use as "he reported".

## R3.3 our6_bunny: notes

**What works**
- **The ending is the best payoff image we have made:** a rabbit wearing Napoleon's bicorne in front of the palace at golden hour, with "BUNNIES: 1". It is visual, funny and on the last word.
- **Strong foreground-depth shot:** a rabbit's head in macro in the foreground with Napoleon shocked behind it ("ran straight at him").
- **The explanation is staged in the story world:** the barn, the farmer with lettuce, rabbits gathering, and the "LUNCH!" thought bubble with Napoleon's face.
- **The swarm is dense,** with rabbits climbing his body.
- **The source is hedged** ("according to one of his own generals").
- **The camera varies:** a high crane shot for the "split in two" manoeuvre, low angles, and a defocus transition.

**What fails**
- **The hook contradicts the line.** "Chased off a field by an army of bunnies," while Napoleon stands frontal with an open mouth and the rabbits sit calmly in a row behind him.
- **Napoleon is not recognisable.** Wide flat hat, white crossbelts: he reads as a generic soldier, the same uniform as his guards.
- **Lighting regressed.** Flat high-key midday for about 85% of the runtime: lime-green grass plane, grey palace facade with a window grid, no shadows worth the name. Only the ending has warm light.
- **Thin environment.** The palace is a flat facade, the lawn is an empty plane, and the tent is magenta boxes.
- **Text cut off again:** "HUNDREDS" at the left edge, "BUNNIES: 1" at the top edge, and "LUNCH!" overlapped and cut ("UNCH!").
- **The high wide "split in two" shot** makes the subjects tiny. "Jumped into the carriage after him" shows a carriage with rabbits under the wheels and no Napoleon.

**Fact check:** OK. Tilsit, July 1807; Berthier as chief of staff; tame rabbits bought from farmers; the swarm and the carriage. The only source is Thiébault's memoirs, and the script hedges that correctly. "Hundreds" is the safe end of the estimates (some go up to 3,000).

## R3.4 What improved vs Eiffel
- **Scripts:** both have escalation chains, an analogy or reframe ("just a guy with lunch"), and an image ending. The structure score went from 7 to 8.
- **Crowds:** instanced emus and rabbits make dense swarms.
- **Endings:** the payoff image sits on the last word (the rabbit in the bicorne, the smug emu).
- **Lighting by act:** emu changes palette between acts (bunny did not).
- **Foreground macro shots:** the bunny macro, and the emu close-up in the hook.
- **Explanations staged in the story world:** the barn plus the thought bubble.

## R3.5 Top 5 fixes for the next video (ranked by impact on retention)

1. **[edit/script] Open on the money shot.** Frame 1 shows the absurd climax already happening: Napoleon running with rabbits on his legs, or the machine gun firing while emus scatter. Then cut back with "You see,". Add a lint rule: the first 1.5 s must contain the protagonist doing the hook verb.

2. **[fx] Hard safe-area clamp, and fail the build.** Clamp each pop's bounding box at peak overshoot to x 6-94% and y 10-60%. Do the same for scoreboards and thought bubbles. Three videos in a row now have cut-off text.

3. **[fx/character] Animate the verb with crowd motion.**
   - A boids-style steering helper on the instanced crowds: scatter into groups, stream toward the target, overtake the truck.
   - Muzzle-flash and dust-puff cards, and speed lines.
   - A truck chase shot that tracks beside the truck while emus pass it.
   - Rabbits that hop with squash-and-stretch.

4. **[camera] Depth-of-field autofocus on the subject.** Set the focus distance to the distance of the shot's tagged subject (the speaker or hero prop) every frame. That fixes the blurred major and the blurred punchline sign.

5. **[character/set] Make the protagonist iconic, and ban flat midday light.**
   - Napoleon gets a sideways bicorne, a grey greatcoat, a hand in the waistcoat, and a distinct colour from his guards.
   - No more than one act at flat midday: use morning haze or golden hour with rim light.
   - Give the palace depth (wings, steps, fountain, statues) and give the lawn texture (tufts, paths, hedges).

---

# Review 4: our7_pig (The Pig War)

Material:
- our7_pig_hook.jpg and our7_pig_1fps.jpg.
- 25 full-resolution frames I pulled from "Pig War v1.mp4".
- SCRIPT.md.
- My own probe: 58.0 s; a scene-cut detector at threshold 0.3 finds 4 cuts.

I could not hear the audio.

## R4.1 Scores

| Dimension | our5_emu | our6_bunny | **our7_pig** | Ricks average |
|---|---|---|---|---|
| Hook (first 2 s) | 6 | 5 | **6** | 9.0 |
| Story / script | 8 | 8 | **8** | 9.0 |
| Visual clarity per beat | 6 | 7 | **7** | 8.3 |
| Character acting | 6 | 7 | **7** | 8.0 |
| Environment richness | 6 | 5 | **6** | 8.7 |
| Lighting & color | 7 | 4 | **7** | 8.7 |
| Camera work | 6 | 7 | **6** | 8.3 |
| Transitions / continuity | 7 | 7 | **7** | 8.7 |
| On-screen text / graphics | 5 | 6 | **8** | 8.0 |
| Ending | 7 | 8 | **8** | 9.3 |
| **Average** | **6.4** | **6.4** | **7.0** | **8.6** |

**Why each score:**
- **Hook 6.** Faces fill half the frame, the light is low-sun from the side, the expressions alternate shout and shock, and the flags read at once. But the first words are "In 1859" with a "1859" pop, which breaks GUIDA_STILE rule 1. The two soldiers stand side by side facing the camera, not nose-to-nose. Their muskets don't move, and the pig only enters at about 3 s.
- **Story 8.** A clean escalation ladder (64 soldiers, then 3 warships, more soldiers, more ships, then 461 soldiers and 14 cannons against 2,000 troops and 5 warships), the admiral's refusal, the 12-year stalemate, holiday parties, the Kaiser, and the "only casualty was the pig" payoff. Sentence 2 uses a proper name (Lyman Cutlar), and there is no "You see" or everyday analogy.
- **Clarity 7.** The counters make the escalation readable. The shooting is only a gun barrel sliding in, then a blurred transition frame. The ships are flat side-on silhouettes.
- **Acting 7.** Iconic factions (redcoats, blue kepis, the admiral's bicorne, the crowned Kaiser), an appealing pig, the admiral's close-up push-in, dazed spiral eyes on the waiting soldiers. Bodies are still upright and frontal.
- **Environment 6.** Forest, fenced potato field, cabins, a lantern-lit party at night, the Kaiser's red room. The cone trees repeat, the armies are static rows, and the ships reuse the clock-video models.
- **Lighting 7.** Sunset side light (hook, ships, admiral), night lanterns with glow, a warm interior. The farm and the "64 soldiers" daytime scenes are still flat and high-key (about 35% of runtime).
- **Camera 6.** Mostly frontal medium shots with push-ins, one high establishing shot of the island, and depth of field now correct. No orbit, track, crane-reveal or match cut.
- **Text/graphics 8.** Every pop sits fully inside the frame and is readable: $10 / $100, the force counters, "1 PIG", the calendar plus "12 YEARS", and "CASUALTIES: 1". The calendar content is wrong, though (see facts).
- **Ending 8.** An R.I.P. PIG grave, then the ghost pig with a halo winking over "CASUALTIES: 1", on the last word.

## R4.2 Which R3.5 fixes landed

| R3.5 fix | Status | Evidence |
|---|---|---|
| 1. Money shot from frame 0 | **Partly** | Shouting soldiers from frame 0. But there is no physical action, no pig in the first 2 s, and the line leads with a date. |
| 2. Safe-area clamp | **Landed** | No cut-off pop anywhere in 58 s. First time in 4 videos. |
| 3. Animate the verb with crowd motion | **Not landed** | Armies stand in rows and the ships sit still. The escalation lives in the counters, not on screen. The shooting is hidden in a blur frame. |
| 4. Depth-of-field autofocus on the subject | **Landed** | Speakers and the pig are sharp with soft backgrounds in every frame I checked. |
| 5. Iconic cast, no flat midday light | **Mostly** | The factions, admiral and Kaiser read instantly; low sun in the hook, ships and admiral shots. The farm and drill scenes are still flat midday. |

## R4.3 Top 5 next fixes

1. **[script] Hook lint for the script, not only the picture.**
   - Sentence 1: no date and no proper name. Move "1859" and "Lyman Cutlar" later or drop them.
   - The pig must be on screen at frame 0, between the two shouting soldiers.
   - Example: "America and Britain almost went to war... over one pig."
   - Add one everyday analogy ("like two neighbours calling the police over a dog, and the police bringing tanks").

2. **[fx/character] Show the escalation as movement, not counters.**
   - Each "sent" verb brings a force into frame: troops march in with a walk cycle and a bob, ships sail in with wake cards, cannons roll into place.
   - The frame fills up a little more at each step of the ladder.
   - Keep the counters, but let them ride on the arriving forces.
   - Show the shot itself: musket flash plus smoke card, the pig's X-eyes, then the cut.

3. **[character] Profile staging and body acting.**
   - "Nose-to-nose" needs side-view cards facing each other, leaning in (±15°), with fist shakes and pointing.
   - The admiral turns away from the island ("I will not…"); the Kaiser stamps the map.
   - Front-facing cards should be the exception.

4. **[camera] One signature move per act.**
   - Escalation: from the pig in close-up, crane up and back each time a force is added, ending on the whole standoff from above.
   - Admiral: a slow orbit.
   - Ending: a match cut from the pig in the hook to the R.I.P. PIG grave at the same screen position.
   - Still no orbit, track or match cut in 4 videos.

5. **[set] A "period props" QA checklist in the build.** This video has three visual anachronisms or errors (see facts).
   - Each act's props (flags, insignia, calendars, uniforms) are checked against the script date.
   - Also vary the forest (2-3 tree species, rocks, stumps, undergrowth) and stop reusing the clock ships.

## R4.4 Fact issues
- **The Kaiser's flag is black-red-gold.** That is the 1848 and modern German flag. The German Empire (1871-1918) used **black-white-red**.
- **The calendar stops at 1867 under "12 YEARS".** The joint occupation ran from 1860 to 1872, so the calendar should flip to 1872. The script's "twelve years" is fine.
- **The admiral's quote is in quotation marks but is a paraphrase.** Baynes said he would not "involve two great nations in a war over a squabble about a pig". Use those words, or drop the quotation marks.
- **The admiral wears a red/white/blue roundel cockade.** It reads as the RAF roundel (1915 onward); a British 1859 cockade was black. Minor.
- **"Decided the island was American":** the 1872 arbitration awarded the San Juan **Islands**. Minor.
- **"Two thousand British troops":** 2,140, mostly aboard ships, not landed. Fine as written.
- **Style, not fact:** the date and the name in the opening break GUIDA_STILE rule 1.

---

# Review 5: our8_bear (Wojtek, the soldier bear)

Material:
- our8_bear_hook.jpg and our8_bear_1fps.jpg.
- 14 full-resolution frames I pulled from "Wojtek v1.mp4".
- SCRIPT.md.
- My own probe: 47.0 s; a scene-cut detector at threshold 0.3 finds 2 cuts.

I could not hear the audio.

## R5.1 Scores

| Dimension | our7_pig | **our8_bear** | Ricks average |
|---|---|---|---|
| Hook (first 2 s) | 6 | **5** | 9.0 |
| Story / script | 8 | **6** | 9.0 |
| Visual clarity per beat | 7 | **7** | 8.3 |
| Character acting | 7 | **7** | 8.0 |
| Environment richness | 6 | **5** | 8.7 |
| Lighting & color | 7 | **5** | 8.7 |
| Camera work | 6 | **6** | 8.3 |
| Transitions / continuity | 7 | **7** | 8.7 |
| On-screen text / graphics | 8 | **8** | 8.0 |
| Ending | 8 | **6** | 9.3 |
| **Average** | **7.0** | **6.2** | **8.6** |

**Why each score:**
- **Hook 5.**
  - The script opens with a date ("In World War Two…") and the picture adds a second one ("ITALY, 1944"), breaking GUIDA_STILE rule 1 again.
  - The line is built as a reveal ("…a soldier… He was a bear"), but the bear fills the frame from frame 0, so the twist is spoiled before it is spoken.
  - The bear stands still holding the "25 PDR" crate like a placard: no carrying, no weight, no battle.
- **Story 6.**
  - The material is charming, but there is no conflict. There is no stakes beat (Monte Cassino is mentioned, never felt), no mockery or doubter, and the escalation is one step: one crate, then promotion.
  - At 47 s it is the shortest of ours, and it drops the strongest kicker in the sources: after the war he lived out his life in Edinburgh Zoo.
- **Clarity 7.** Each beat reads: the "NO PETS!" sign, RANK / SERIAL NUMBER / PAY BOOK with the paybook prop, "4 MEN" struggling against one bear, "DROPPED: 0". The bottle-feeding beat shows no bottle.
- **Acting 7.** The bear is appealing (smug, laughing, winking, sleeping with Zs, wrestling with dizzy stars). The crate never has weight: no walk cycle, no strain, no lift arc beyond one overhead pose.
- **Environment 5.**
  - The Iran camp's tents are yellow cones that read as pyramids (Egypt).
  - The ship is a flat white wall with a plank.
  - Monte Cassino has the monastery silhouette, which is good, but it is a calm postcard: no smoke, shell bursts or craters, and soldiers stand idle.
- **Lighting 5.** A regression from pig. Iran and the ship are flat midday high-key; Cassino is a low-contrast mustard haze. The low-sun, side-lit rule from R3.5 was not applied to two of the three acts.
- **Camera 6.** Frontal medium shots and push-ins; depth of field is correct. Still no orbit, track, crane or match cut.
- **Text 8.** Every pop is inside the safe area. "DROPPED: 0" and "4 MEN" are good in-world ideas. The "ITALY, 1944" and "IRAN, 1942" labels only repeat the narration.
- **Ending 6.** The badge reveal (a bear carrying a shell in a roundel) is a real visual payoff. But the video then ends on a smiling, winking close-up with no kicker line.

## R5.2 Biggest 3 gaps

1. **[script] No conflict, and the hook gives away its own reveal.**
   - Hide the bear until the reveal: open on a figure seen from behind or in silhouette, hauling a shell crate through smoke and shell bursts. Orbit around to his face on "He was a bear."
   - Drop the date opener: "One soldier at Monte Cassino carried shells no man could lift alone. He was a bear."
   - Add stakes (the shells are needed, the men are exhausted, under fire) and a doubter ("A bear? On the front line?").
   - End on the kicker: after the war he spent the rest of his life in Edinburgh Zoo.

2. **[fx/character] The core verb has no weight or danger.**
   - The crate needs a carry: walk cycle with body bob, crate parented to the arms, a dust puff on every step.
   - Show 4 soldiers straining in the same shot, side by side.
   - Cassino needs shell-burst and smoke-column cards, craters, ducking soldiers, and flash-lit night or dawn light.
   - The battle is the climax and currently plays as a picnic.

3. **[set] Lighting and set regression in acts 1 and 2.**
   - Apply the low-sun or side-light rule to every act, with no flat midday act.
   - Replace the cone tents with ridge or bell tents, add camp props (jerrycans, trucks, laundry lines), and make the port a real dockside (cranes, crates, gangway, troops queuing).
   - The current sets read as Egypt and a white wall.

## R5.3 Fact issues
- **The Cassino shell-carrying is mostly soldiers' recollection.** The script hedges it ("the men said"), which is right. Keep "crates that usually took four men" inside that hedge (e.g. "crates they said took four men").
- **"No pets on the ship" is in quotation marks but is a paraphrase** of the transport rule against animals. Acceptable as dramatization; drop the quotes if you want to be strict.
- **The bottle-feeding is accurate** (condensed milk from an old vodka bottle), but no bottle is on screen.
- **Visual geography:** the Iran camp's pyramid-shaped tents read as Egypt. Not wrong history (the unit did pass through Egypt), but it contradicts the "IRAN, 1942" label.
- **No other errors found.** Iran 1942, bought from a boy, enlisted with a rank, serial number and paybook, promoted to corporal, and the bear-with-shell badge all match the sources.

---

# Review 6: our10_rats ("The Rat Tail Bounty", Hanoi 1902), CRITICO

Material:
- our10_rats_hook.jpg and our10_rats_1fps.jpg.
- About 30 full-resolution frames I pulled from "Rat Tails v1.mp4".
- script.txt and SCRIPT.md.
- My own probe: 45.0 s; a scene-cut detector at threshold 0.3 finds 3 cuts; loudness **-15.3 LUFS** (target -14).

This is the first short with the Kokoro am_adam voice. I could not hear the audio, so I can't judge the voice.

## R6.1 Scores

| Dimension | our7_pig | **our10_rats** | Ricks average |
|---|---|---|---|
| Hook (first 2 s) | 6 | **6** | 9.0 |
| Story / script | 8 | **7** | 9.0 |
| Visual clarity per beat | 7 | **6** | 8.3 |
| Character acting | 7 | **6** | 8.0 |
| Environment richness | 6 | **5** | 8.7 |
| Lighting & color | 7 | **6** | 8.7 |
| Camera work | 6 | **6** | 8.3 |
| Transitions / continuity | 7 | **7** | 8.7 |
| On-screen text / graphics | 8 | **8** | 8.0 |
| Ending | 8 | **7** | 9.3 |
| **Average** | **7.0** | **6.4** | **8.6** |

**Why each score:**
- **Hook 6.** A strong paradox line with no date and no name: the guide's rule is finally respected. Frame 0 has an action: a tail handed over a counter for a coin while rats gather and multiply ("MORE RATS?!").
  - But the tail is a thin pink line held up at the man's mouth, so he reads as slurping spaghetti, not handing in a tail.
  - Both men just grin; the camera is static and frontal.
- **Story 7.** A clean cause-and-effect chain with two escalations (tails cut off and rats released, then rat farms) and a callback ending. It is also the thinnest of our scripts:
  - 45 s long, with no quoted line (the guide asks for 1-3).
  - No "You see," and no everyday comparison.
  - The plague is set up as the stakes and never paid off. The sources say plague broke out anyway in 1903, which is the real twist, and it is left out.
- **Clarity 6.** The **tail is the hero prop and is almost invisible.**
  - The tails are thin lines; the "no tails" rats look like every other rat.
  - The "NEW TAILS" baby rats show no visible tails.
  - The sewer act is a dark purple box with tiny figures.
  - What works: "1 TAIL = 1 CENT", "20,000 RATS IN 1 DAY", the stamped REWARD poster, and the "RAT FARMS" pens.
- **Acting 6.** The rats are appealing (smug half-lidded eyes, the wink at the end). The humans stand frontal and upright. The tail-cutting is a scissors icon beside a man holding a rat, with no cutting action.
- **Sets 5.**
  - No Hanoi or 1902 identity: generic facades, a flat orange ground plane, the same lollipop trees.
  - Nothing colonial or Vietnamese (no tube houses, French signage, pith helmets or conical hats).
  - The sewer has no brick, no water channel and no lantern glow.
- **Lighting 6.** Night sewer, warm town, sunset over the farms: the acts are varied. But the town ground is one flat orange and the sewer has a dull, flat key light.
- **Camera 6.** Push-ins, one deep-perspective sewer shot, and focus on the subject. Still no orbit, track or match cut.
- **Transitions 7.** 3 cuts, whips and defocus moves. The fully blurred frame I found (about 31.5 s) is mid-whip, *after* "tails." is spoken sharp, so it does not trigger the block rule.
- **Text 8.** Every pop is inside the safe area and readable.
- **Ending 7.** The smug rat winking over "RATS: 1" lands on the last word. But this is the third "X: 1" scoreboard in a row (BUNNIES: 1, CASUALTIES: 1, RATS: 1). The formula is becoming a template.

## R6.2 Verdict: **APPROVED** (low)

None of the block conditions in critico.md is met:
- No cut-off text.
- No fully blurred frame on a key word (the whip blur falls after "tails.").
- No false fact found.
- No easy-to-spot anachronism. The setting has *no* period identity, which is a weakness, not an error.

Publish only if the schedule needs it. The fixes below would lift it to about 7.

## R6.3 Top 5 fixes (by impact on retention)

1. **[set/fx] Make the tail the hero prop.**
   - Make the tail thick, about 1.5x scale, and pink with ring stripes. Hold it by the tip and dangle it, never near a mouth.
   - Hook: a close-up of the tail slapped on the counter, a coin dropping, then pull back to reveal the rats multiplying.
   - Tailless rats get a visible stump with a bandage. The baby rats get long, exaggerated tails.

2. **[script] Add the real twist and a voice.**
   - End on: "…and a year later, the plague came anyway." Drop the third "X: 1" scoreboard.
   - Add one quoted line (an official: "One cent per tail! No questions asked!").
   - Add one everyday comparison (e.g. "like paying a kid per weed: soon he's growing weeds").

3. **[set] Give it Hanoi 1902 identity.**
   - Colonial yellow facades with green shutters and balconies, narrow tube houses, a French street sign, French officials in white uniforms with pith helmets, catchers in conical hats.
   - The sewer: a brick tunnel with a water channel and lantern glow.

4. **[character] Act the cut and the farm.**
   - A side view of a catcher with scissors, a snip, a tail-pop burst, and the rat scampering away.
   - Farmers feeding pens and counting tails into baskets.
   - Inspectors gasping in a reaction close-up.

5. **[audio] Bring the loudness from -15.3 to -14 LUFS.** Every other short is at -14 ±0.3. Check that the new Kokoro voice still varies its tone on quoted lines; I can't hear it.

## R6.4 Fact issues
- **None blocking.** The 1902 plague fear, the sewer hunters, "over twenty thousand" in one day (the sources give 20,000+ on a single day in June 1902), one cent per tail with no body needed, tailless rats, rat farms on the outskirts and the cancelled bounty all match the sources.
- **"Made the rat problem worse"** is the historians' reading (M. Vann). Fine.
- **Omission, not an error:** plague broke out in 1903 anyway. That is the strongest true ending available.
