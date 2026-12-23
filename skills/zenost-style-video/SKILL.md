---
name: zenost-style-video
description: Make Zenost-style vertical Roblox story Shorts (Town Story engine) matching Xenost, GreenBroRants, zastey-44 and Gorilla Dad channels — fast narration, cut every 1–2s, big expressions, twist boom sound, soft music pad under voice, and bold thumbnails. Use whenever the user wants a Zenost video, a story Short in this style, or mentions these channels.
---

# Zenost-Style Video (Xenost / GreenBroRants / zastey / Gorilla Dad style)

Make finished vertical Shorts in the **Town Story engine** (`Town-Story-FIXED-FINAL.zip`) with this
house style. Talk to the user like a beginner: short friendly lines, do the work, never dump errors.

## Style targets (measured from the reference channels)

| Channel | Video | Length | Cuts/sec | Narration speed | Loudness |
|---|---|---|---|---|---|
| Xenost | "My brother CAN'T feel pain!" | 42s | 1.6/s | ~5.2 words/s (very fast) | -13.4 LUFS, TP 0.0 |
| Xenost | banana-grow video | 60s | bursts every ~1.3s | ~3.8 words/s | hot peaks |
| GreenBroRants | "One Awake" | 156s | 1.25/s | 3.8 words/s | -17.0 LUFS |
| zastey-44 | "STRONGEST person" | 50s | **2.37/s** (fastest cuts) | 4.1 words/s | -16.1 LUFS |
| GorillaDadoffical | "my WIFE controls my muscles!" | 93s | 1.58/s | 3.0 words/s | -13.4 LUFS |
| Xenost | "my DAD is the weakest man alive!" (vdtc97lbbNI, measured 2026-12-20) | 60.5s | **45 hard scene cuts (0.74/s)** + in-scene cuts | **4.73 words/s** (286 words, auto-captions), narrator median F0 **200Hz** | **-13.23 LUFS**, TP +0.08 (hot), LRA 3.2 |
| Xenost | "A fake cop called my GRANDMA!" (A_YlyvnhLA0, measured 2026-12-20) | 49.6s | 30 hard cuts (0.60/s @0.35) — drastic reframing in ONE room | **5.06 words/s** (251 words), F0 ≈210Hz | -14.02 LUFS, TP +1.31 |
| Xenost | "teacher mic ON" (2BwIpT8956I, measured 2026-12-20) | 39s | **40 hard cuts (1.03/s @0.35)**, 54 @0.2 | fast, F0 — | -12.86 LUFS, TP +0.21 |

Aim for: **cuts every 0.7–2s, narration 3.8–5 words/s, loudness -13 to -14 LUFS (ship -13.5), soft pad music felt under voice at -18dB (never inaudible synth fallback, never loud percussive bed).**

## 🎬 Reference edit lock — measured from the Xenost dad video (2026-12-20, mandatory)

"The edit must look like this" (user, on vdtc97lbbNI). Measured craft — copy the
technique, never the footage/script/audio itself:

- **Place changes constantly:** street → bedroom → park → gym → zoo in 60s. Our v1
  pregnancy video failed this: 18/18 beats in one bedroom = only **7 hard cuts in
  30s** vs the reference's 45 in 60s. **Rule: ≥2 sets per video, and the place must
  change at least once mid-video even if the story stays in one house** (bedroom →
  driveway/hall counts). Verify with ffmpeg scdet on the final file at BOTH
  thresholds: `gt(scene,0.35)` counts only drastic background changes (reference
  Xenost dad: 45/60.5s = 0.74/s; our same-house v2: 11/28s = 0.39/s — the remaining
  gap is place variety, which the limited engine sets cap), while
  `gt(scene,0.2)` counts real angle cuts too (v2: 35/28s = 1.24/s vs reference
  58/60.5s = 0.96/s). Report both numbers honestly; ≥1.0/s at 0.2 plus ≥2 sets is
  the passing bar for a house story.
- **Characters fill the frame:** mostly full-body/medium action framing outdoors,
  faces readable. Never open on a distant wide where people are tiny for >1s —
  hook = medium follow on the moving character from frame 1.
- **Action per word, not talking heads:** falls, flexing, running, growing/shrinking
  per word, signs held to camera ("HELLO!", "SAY IT AGAIN!"), props carried (book,
  banana). Every beat needs motion + a gag/entrance/transformation, not just faces.
- **Escalation finale:** intro = 1-2 people, finale = crowd/giant (100 monkeys,
  gorilla dad). Our finale must be visibly bigger than the intro.
- **Narration 4.7 wps is the ceiling;** engine TTS tops out ~4.1 wps at speed cap
  1.25 --target (113 words → 27.7s). Always voice with `--target <words/4.2>` and
  report the achieved wps honestly.
- **Second reference (A_YlyvnhLA0, grandma video): drastic reframing even in one
  room.** 30 hard cuts in a single bedroom/office set — top-down ↔ face close ↔
  over-shoulder ↔ full-body, seated/lying/fallen poses, mouth-open scream faces.
  Our medium-everything framing measured only 6 hard cuts (0.35) vs their 30.
  **Rule: alternate framing extremes per beat (close face ↔ medium ↔ high/top-down),
  put `close` on every reveal word, vary `height` ground/high/chest — subtle az
  drift does not count as a cut.** Seated beats: `sit` moves the actor onto the
  furniture seat and can cause overlap/BACK — only use with a check pass.
- **Captions TOP-center** (both references): engine `word` style base=0.09 in
  `bounce/tools/post.py`. Never over faces.
- **Voice tempo to reach reference pace:** if `--target` alone lands <4.2 wps,
  post-speed the voice stem with ffmpeg `atempo=1.15` (pitch-preserved) and scale
  `timings.json` times by 1/1.15 before rendering (135 words: 35.8s→31.1s = 4.34 wps).
  Keep the locked Roger pitch (user's own preview voice ≈190Hz); reference
  narrators measure 200-210Hz — report the gap, don't swap to a deep wrong voice.
  **Correction (2026-12-21, measured on the preview text itself):** clean Roger
  speech measures F0 median ≈149Hz (the old "190Hz" claim came from shouted lines
  in mixed audio). User's `voice-preview.mp3` measures median 190.5Hz / mean 189.8,
  centroid 936, 27 words in 7.36s — no free Edge voice matches it (tested 8 male
  voices: Roger closest centroid). Closest available match: rubberband pitch
  ×1.26 on Roger (full-narration median 180→187Hz), keep duration so burned
  captions stay in sync, remix stems (voice EQ/comp + soft pad @0.09 + twist @0.65)
  and mux into the polished video — no re-render needed. Exact clone needs an
  ElevenLabs key in `keys.env` (user pastes it, never in chat).
  **Update (2026-12-21): the preview IS the user's personal voice** (user-confirmed;
  same file already in `assets/voice-reference/voice-preview.mp3`). The key the
  user supplied authenticates but is scoped to TTS only (`voices_read`/`user_read`
  missing → voice list returns 401), so the clone's voice_id cannot be fetched.
  Tested on the preview text ("Hi, it's me... stuck in traffic", 27 words):
  preview = 7.36s, F0 median 190.5Hz, centroid 936. Edge candidates: Roger 149Hz/
  12.3s, Andrew 136Hz, Guy 158Hz. ElevenLabs premades: **Charlie
  (`IKne3meq5aSn9XLyUdCD`) closest — 213Hz median, centroid 877** (Liam 113Hz,
  Adam 126Hz, Antoni 157Hz). Ship Charlie (speed 1.2, stability 0.45, similarity
  0.8) via `audio/vo_raw.mp3` + vo_prep tidy to the same total duration so burned
  captions stay synced, remix stems, mux — no re-render. For the EXACT personal
  clone, ask the user for the voice_id from their ElevenLabs dashboard (Voice
  Library → his clone → copy ID) or a key with `voices_read`; never commit the
  key itself to any repo.
- **Whoosh on every beat start** in plan sfx (cut energy), twist boom+growl on
  every reveal word on top.
- **Third reference (2BwIpT8956I, teacher-mic): location-hopping + prop closeups is
  the visual signature.** Classroom → exterior → office → bathroom → hallway/stairs
  in 39s, with extreme insert closeups (mic pack, phone, book stacks) and readable
  signs. Our house-story equivalent: bedroom → driveway wide establishing →
  kitchen/dining (cafeteria set dressed as kitchen) → driveway finale. **Never
  shoot every beat front-on:** rotate camera az ±20-40 and height ground/high/chest
  per beat; in furniture rooms (bedroom/cafeteria) keep az ≤20 or the desk/table
  ends up between lens and actor (head-only framing — check tool passes it, preview
  sheet catches it). Relatable, named places beat abstract sets every time.
- **BG music must sit UNDER the voice:** user flagged the drum loop as "too loud"
  even at -14dB under voice. Ship a soft pad-only loop (no kick/hats/busy bass,
  RMS ≈0.16 ceiling 0.5) at --music-db 18, twist track at 0.65 in the polish mix.
  Voice upfront, music felt not heard.
- **Loudness -13.2 LUFS, hot peaks allowed** (ref TP +0.08). Our -13.5 clamp is fine;
  do not over-compress the life out of it.
- **Music bed must be a real generated loop** (`audio/music.wav`, code-made, 122 BPM
  pattern in gen_music style), shipped as a **soft pad-only loop at --music-db 18**
  (no kick/hats/busy bass; user flagged the percussive -12 dB bed as too loud —
  that setting is retired, see BG-music rule above and roblox-comedy-editing lock).
  The engine synth bed alone rendered at -44 dB RMS = inaudible in v1 — that is a
  fail too. Check the render log line `bed_rms_db` and the preview stats before final.

### Pitfalls learned on the pregnancy-test video (v1 → v2, do not repeat)

- **Every beat needs a shot at `at: 0`** — otherwise the engine reuses the previous
  camera on the new staging and you get back-of-head shots (v1 beat 8).
- **No `prop:<box>` close shots** — camera ends up inside the character (flat red
  frames). Show held items with a **medium shot on the holder**; a `props` box also
  triggers placeholder warnings. Small held items read badly: use the biggest
  hand item available and get faces/reactions to carry the beat.
- **`xclose` on most characters = camera inside the head/torso.** Default to
  `medium`; reserve one `close` for the climax reveal only.
- **Wide group shots in `bedroom` put furniture between lens and actors** (mom
  behind the desk = blank/flat frames). Keep actors off furniture lanes, verify in
  preview sheets at the actual key-word frames, and keep people ≥4.2 studs apart.
- **Group `medium` over a >14-stud spread puts cameras inside walls** (driveway
  house wall blank frames). Tighten the group or shoot a single subject.
- **`look`/`walk` turns can flip a character to BACK** on the next shot — re-check
  after any turn/walk gag; `check` must be 0 problems AND preview must have
  0 empty frames before the final render.

## v5 universal addendum — roblox-comedy-editing (added 2026-12-23, mandatory)

Full text: `skills/roblox-comedy-editing/SKILL.md`. Measured from ONE more reference
("Someone knocked on our DOOR", 36.6 s, ~170 words, 4.5 wps, ~32 shots). Copy the
craft, never the lines/plot/footage. Where it conflicts with the locks above, the
locks above win (loudness -13.5 TP -1.5, locked voice, twist recipe, Blender pipeline,
engine captions) — the v5 items below plug the gaps:

- **Episode structure (scale proportionally to 40–60 s):** 0–2 s hook (problem on
  screen at once) → everyone reacts (one member/shot, funnier each) → pressure rises
  (visual sign gag) → special-character power moment → twist (phone reveals real
  cause) → confrontation/roast → set-piece (big physical payoff) → comment prompt
  ending. First-person past-tense narration, short sentences.
- **Cutting:** ~32 shots/36.6 s = avg 1.15 s, mostly 0.7–1.9 s, first cut ≈1.0 s.
  Hard cuts only, slow push-in/drift inside shots, no still frames, no dissolves.
  Shot types to rotate: wide room, single medium/close, prop insert (phone screen),
  outside wide, low view for a lifted object. One new action per shot; narrator's
  subject on screen.
- **Workflow gates:** idea+title → script → voice → word timings → cast contact
  sheet → sets → first 10 s animated → full → captions/SFX/music → QA → render →
  upload. Stop for approval after idea/title, voice, characters and first-10 s —
  EXCEPT a bare channel-name request ("Zenost"/"Revost"/…) still means make it now.
- **Titles:** "My [person] can [absurd thing]!", one word in CAPS; offer 5, user picks.
- **Look/effects (v5 signatures):** saturated flat bright colours, bright midday +
  indoor fill, no dark rooms; door-knock = thin white expanding rings on the door;
  ability = pink pulsing concentric rings ~0.6 s; phone buzz = close insert, white
  vibration lines, readable notification; readable prop sign ("NOBODY HOME!");
  set-piece = strong dad lifts a car, boxes rain. Keep faces/text out of top 10%
  and bottom 20%. Poses: proud, pointing, shocked, crying, sitting, waving,
  panicking, laughing, hands up + small idle.
- **SFX cue additions** (engine names; v5 pairings are suggestions, not ear-ID'd):
  hook=impact boom on frame-1 problem, cut=quiet whoosh, ability=same boing every
  time, slap/fall=bonk/thud + 6–10f shake, roast=record scratch then silence + snap
  close-up, awkward=crickets + still wide, sad=sad trombone/violin + B&W slow push,
  twist=ding/sting + hard cut to prop insert, ending=short sting on comment prompt.
  Twist boom recipe above still owns every reveal word.
- **Upload/QA:** title + 2-line description + 3–5 hashtags + end question; "Pt 2"
  naming for hits; at 48 h check retention drops and feed them into the next script.
  Before render: hook <2 s, captions readable, cast looks unchanged, ending cuts fast.
- **Verify against any new reference the same way:** extract frames, ffmpeg cut
  detection, measure shot length/zooms/captions/transitions/loudness; user notes
  sounds with timestamps; replace values with measured ones (SFX names stay
  "suggested" until ear-confirmed).

## Xenost copy checklist (beat the original, don't just copy it)

Measured from Xenost's "can't feel pain" + banana videos — copy the *craft*, never the footage/script:
- [ ] Twist word lands with boom+growl hit AND face/zoom cut on that exact word
- [ ] Physical gag per beat (fall, crash, chase, prop drop) — no talking-only beats
- [ ] Scene/angle changes every 1–2s AND at least one real place change mid-video (see Reference edit lock below — one-room videos measure as ~0.25 hard cuts/s and feel static)
- [ ] Escalation: finale bigger than intro (more people, bigger faces, crowd)
- [ ] Narration as fast as engine allows (target 38s per ~160 words; Xenost ~5wps is the ceiling to chase)
- [ ] One-word captions pop word-by-word (engine default) — never sentence blocks
- [ ] Thumbnail = the single most shocking real frame + 3–5 word hook text
- [ ] Twist sound also at the *second* reveal (owner behind) — Xenost stacks hits per reveal chain

Beating it: add our zoom punch-ins + vignette polish + felt-not-heard soft pad bed on top of the Xenost formula.

## 1. Story + voice (speed matters most)

- User script: use word for word. One clear sentence = one beat.
- Length: 40–60s of narration is ideal.
- Voice normally: `python make_video.py voice <name> --target 38`.
  Engine speeds up to 1.25× max and tightens pauses. Target ~4 words/s.
- **🎙️ UNIVERSAL VOICE LOCK (2026-12-19 — supersedes the old unique-voice lock):**
  the exact reference voice in `assets/voice-reference/voice-preview.mp3`
  (user-supplied `Downloads/voice-preview.mp3`; 7.36s, 32kHz mono MP3, SHA256
  `E25D669B55ACE3C9CCCF8CB8113FA11997E484122180CEA682291F870654B4AF`) is the voice
  for **ALL FOUR channels** — Zenost, Revost, Reyon and Zeyon use this same voice.
  Measured from that file: median F0 ≈190.5Hz, mean ≈189.8Hz (p25 150.9 / p75 219.2Hz),
  integrated loudness -19.23 LUFS, true peak -2.08 dBTP, LRA 1.8. Closest measured
  free TTS match is edge `en-US-RogerNeural` (≈190Hz; the user's Alex mp3 ≈186Hz,
  Xenost ≈200Hz, Christopher 110Hz is wrong pitch — never use).
  Zenost speed = **1.15**. Channels now differ by pacing only: Reyon 1.25 (fastest),
  Zenost 1.15, Zeyon 1.1, Revost 1.0 (slowest).
  The user must NOT need to supply voice each time — automatic is the default, at
  this locked pitch. A user recording at `bounce/clips/<name>/audio/vo_raw.mp3`, if
  supplied, always wins over TTS. Retired (do not use unless the user re-opens):
  Kokoro `am_adam`, `en-GB-OliverNeural`, `en-US-EricNeural`, `en-US-GuyNeural`,
  and ElevenLabs-Alex-as-Zenost-only. Set the `settings.json` voice block to this
  locked voice + the Zenost speed before voicing, and say which voice was used.

## 2. Staging rules (plan.json) — expressions first

Cast for Zenost universe (all 9 family members + town guests):

| Avatar | Role |
|---|---|
| `zenost` | Main character (black tee energy) |
| `zenost_girlfriend` | Girlfriend, red bob hair |
| `zenost_dad` | Dad — brown short hair, no glasses/beard |
| `zenost_mom` | Mom — bun hair, glasses, real boss |
| `zenost_little_brother` | Small kid brother, chaos |
| `zenost_big_brother` | Elder brother, messy hair |
| `zenost_grandpa` | Grandpa, long beard, old stories |
| `zenost_grandma` | Grandma, slipper energy |
| `zenost_cat` | Family cat (Zip, orange) |
| `ivy` | **Zenost's best friend (from 2026-12-19)** — teal hoodie classmate girl; use Ivy for every "best friend" beat/call in Zenost videos |
| `teacher` | Guest: gf's dad disguised as hotel owner / school teacher |
| `principal` | Guest: real owner / authority figure |

Any other Town Story character (33 more: mayor, doctor, santa, classmates…)
can cameo via the `town-story-cast` skill — Zenost always stays the lead.

**Every beat must have movement + a face for every actor on screen:**
- Set a face at **w0** for *every* character in the beat (speaker + listeners), then re-set at the
  key word. Default classic-avatar faces are smiling — if you don't set a face, people smile through
  serious lines. This was the #1 bug in the first hotel video.
- Correct face choices (engine textures in `assets/generated/faces/`):
  - Shouting/reveal: `furious` (dad scolding), `scream` (scream lines, final punchline)
  - Shock: `shock` (O mouth) or `terror` (wide eyes + sweat)
  - Suspicious/calm authority: `sus` or `smug` (half-lidded) — owners, smug mom
  - Laughing: `joy` (closed eyes) — only on actual laugh words
  - Scared listening: `worried`
- **⚠️ hop/jump verbs force a `joy` (laughing) face while airborne.** Never use hop/jump on a beat
  whose face must stay shock/terror/scream — use the `shock` verb or `pose` (hands_on_head,
  hands_on_face hides the face — avoid on face shots; use hands_on_head instead) instead.
  If a jump is needed, re-set the face right after the landing word.
- **⚠️ `point` verb turns the whole body** → BACK shots. Use pose `"point"` (arm only) instead.
- Movement per beat: walk/run short lane moves, wave, pose, nod, look (≤45°), hop only where joy fits.
  No standing-still beats. People ≥4.5 studs apart (smaller room = overlap flags).
- Shots: explicit `shots` with close/xclose on the speaker at key words, az within ±25,
  cuts at least every ~2s, never >3s. Centre wide shots on the group, not the speaker.
- Hook (beat 1): big motion from frame 1 — run toward camera, fall, reveal. Check measures
  2.5+ studs movement in the first second.
- Places: every line in the place it names. No hotel set exists — `bedroom` set is the hotel room
  (bed/desk/beanbag). `life: [0,0]` for private-room scenes.

## 3. Sound design (the twist sound is the signature)

Continuous music + hits on twists + whooshes on cuts. Engine gives footsteps/foley automatically.

**Twist hit recipe** (from Xenost banana/pain videos: 49Hz sub thump + sharp crack + growl):
synthesised 0.8s hit, placed at every reveal word with a 0.2s riser before it:
- Sub punch: sine sweep 115→37Hz, `exp(-t*5.2)` decay, gain 1.25 (scaled ×0.3 overall to avoid clipping).
  **User correction (2026-12-20): ×0.3 read as boomy/thumpy on the pregnancy video — ship at ×0.17
  with riser ×0.7. Boom should punch under the voice, never mask the next word.**
  User correction 2 (same day): post-hoc `atempo` on the voice sounds worse than a
  slower clean take — prefer a fresh native-prosody regen (edge speed 1.22,
  `--target` near the tidy duration so engine speedup ≤1.15) at 3.6-3.8 wps over an
  atempo-stretched 4.3 wps. Polish chain for narration clarity: highpass 75Hz,
  mud -2dB @180Hz, presence +3dB @3.2kHz, compressor 3:1 from -18dB, then loudnorm.
  Twist hit shipped at ×0.12 / riser ×0.5 after the ×0.3→×0.17 steps still read boomy.
- Crack: high-passed noise burst `exp(-t*48)` + click sweep 1400→280Hz — the sharp transient
- Growl: sawtooth pitch drop 230→68Hz, tanh soft-clip, `exp(-t*4.2)`, gain 0.38
- Minor stab: triangle stack 165+233+330Hz, `exp(-t*8)`, gain 0.13
- Riser: sine sweep 200→1800Hz over 0.18s before the hit, gain 0.07

Place hits at the exact twist words from `timings.json` (reveal word, "behind", "screamed",
phone ring, final punch word). Full track code: see `make_twist2.py` pattern (numpy, 44.1kHz stereo).

**Levels:** music bed **soft pad-only loop, -18dB under voice** (`--music-db 18`;
the old percussive bed at -12dB was flagged too loud by the user and is retired —
but never the engine synth fallback either: bed RMS -42dB = inaudible = fail),
SFX gains boosted ×1.6 in plan, SFX peaks ~6–10dB under voice, final loudnorm
**-13.5 LUFS, TP -1.5**. Music: use `audio/music.wav` (code-made loop, no singing);
if absent, generate one — synth fallback alone is not shippable.

## 4. Render pipeline (this laptop is slow — follow this exactly)

Eevee on this machine is CPU/iGPU-bound: 1080p samples24 ≈ 85s/frame (≈5 hours) even with
NVIDIA forced. **Render the master at 720×1280, samples 16, `--quality final`**, then upscale.
Expected ~25s/frame/job at jobs=4, ~100 min for 42s. Timeout must exceed the render
(shell timeout ≥4h) or the tool kills it at 1h.

```
python make_video.py new <name> --text "<script>"
# put user's mp3 at bounce/clips/<name>/audio/vo_raw.mp3
python make_video.py voice <name> --target 38
# write plan.json (faces at w0 for everyone, movement, shots)
python make_video.py check <name>        # repeat until "0 problem(s)"
python make_video.py preview <name> --jobs 4
# look at sheet_*.jpg yourself, fix staging, check again
python bounce/tools/story_render.py bounce/clips/<name> --res 720x1280 --samples 16 --quality final --jobs 4 --music-db 18
# if a segment fails: retry only it, then post completes automatically:
python bounce/tools/story_render.py bounce/clips/<name> --res 720x1280 --samples 16 --quality final --jobs 1 --segs <n> --music-db 18
```

Failure modes seen: segment crash mid-render (retry that `--segs` alone), missing frames in post
("segment N has X frames, expected Y" → render that segment), shell timeout kill (restart with
bigger timeout; finished segment frames stay on disk and `--segs` reuses the rest).

## Reference-level editing — ALL in Blender (mandatory)

Everything is edited/rendered in **Blender** (Town Story engine bake → Eevee render →
engine post). No external footage, no Premiere/CapCut cuts. Match the reference
channels' editing signatures, then beat them on polish:

| Reference | Signature to copy |
|---|---|
| Xenost (pain/banana) | Twist-word boom+growl on EVERY reveal word; scene/action change per word; dad grows = sub-bass swell + sleeves-rip moment poses |
| GreenBroRants | One-word-rule concepts ("One Awake"); prop carries the gag (clocks, money, signs); longer runtimes OK (90–150s) when story needs it |
| zastey-44 | Fastest cutting (2.4 cuts/s): cut on EVERY action word, transformation chains, held signs ("SAY IT AGAIN") as story props |
| GorillaDadoffical | Muscle-control gags: body grows/shrinks per line, wife/ma controls dad — use `sink`/girth + pose combos for Dad beats |

House rules distilled from all four:
- **Cut on the action word**, never after it. Whoosh only on place change.
- **Transformations on words**: size/pose/face change exactly at the trigger word
  (banana word, dad reveal, scream) — never before/after.
- **Held signs/props tell the twist** (sticky note, sign, phone): hold item must be
  visible in the shot that names it (check PICTURE enforces this).
- **Crowd/chaos escalation** at climax (extras, followers) — finale bigger than intro.
- Captions: engine one-word Fredoka lowercase at the **TOP of frame** (base≈0.09 in
  `bounce/tools/post.py` STYLES["word"]) — measured on BOTH Xenost references
  (vdtc97lbbNI + A_YlyvnhLA0): captions sit top-center above the action, never over
  faces. The old 61% position was wrong; do not revert it.

### Blender visual pipeline (exact settings that make it look 3D/pro)

Render is **Eevee (Blender 5.3)** via `bounce/render/blender_render.py`:
- **Compositor (built per look):** Exposure → **Bloom/Glare** (threshold 0.85–0.92,
  strength 0.35–0.6, size 0.5–0.6, Quality High in final) → sRGB → saturation/contrast/lift
  (Roblox ColorCorrection style) → back to linear. Bloom gives the glowing-windows pop.
- **Looks per set** (`render/sets.py` LOOKS): `room` (warm lamp + window, sat 1.05,
  bloom 0.4) for bedroom/hotel; `hall` (bright fluorescent, clean whites) for corridors;
  `day` (sun 2° penumbra shadows + distance haze) outdoors; `dusk` (low warm sun,
  long shadows) for dramatic entrances. Pick look by beat mood via `"look"` in plan.
- **DOF auto by shot size:** wide 0px blur, medium ~3px, close-up 5.5–6px (@540w, ×2 @1080).
  Faces stay sharp, backgrounds melt — this is the depth. Never disable.
- **Motion blur 0.5 shutter, 2 steps** — moving characters smear naturally.
- **Final quality:** raytraced GI/reflections ON, shadow rays 3, fast GI (distance 6),
  shadow resolution scale 1.0, TAA samples 16 @720p master → upscale 1080p (see below).
- Spring (Potemer-style) animation from the bake — bouncy easing on every move;
  camera follow/kick/punch on falls and reveals is automatic in shots.
- Post in engine: vivid grade → one-word captions → foley/music mix -13.5 LUFS.
  Then polish pass (section 5): zoom punch-ins at twists, twist-boom track, vignette,
  1080p upscale. No step may be skipped for a "final file".

## Camera angles, SFX, expression & Blender visual — best practice (mandatory)

### Camera angles (never the same twice in a row)
- Every beat gets 2–3 shots: mix `size` (wide → medium → close/xclose) and `height`
  (`ground` = low heroic angle for dad/boss reveals, `chest` = normal, `high` = looking
  down on a scared kid/student) and `az` (−50…+50). Never repeat the same az/size twice in a row.
- Twist/reveal word = cut to **xclose on the speaker's face** at that exact word (`at: "w<reveal>"`).
- Listener reaction cut right after (shock/scream face, az from the opposite side).
- Runners/walkers: `follow: true`. Falls/impacts: add a low `ground` shot.
- Wide shots must centre the group (camera x=0), never the speaker, or neighbours crop out.
- Check must stay 0 problems: BACK (>80° from lens), BLOCK, INSIDE, EDGE/TINY all fail the render.

### SFX (layered, on action words — not just twists)
- Twist hits (boom recipe in section 3) on every reveal word, riser 0.2s before.
- Action sounds on the word they happen: `wood_knock` (knocks), `door_open`/`door_close`
  (door beats), `ding` (phone), `sparkle` (pop-in reveals), `boing` (falls/screams),
  `thud` (impacts/landings), `whoosh` (place changes only), `ui_pop` (small accents).
- Footsteps/cloth/landings are automatic foley — walking beats get sound for free.
- Gains: plan sfx ×1.6 (cap 1.8). Target ≈63+ events per 45s, sfx RMS ≈ −24dB
  (about 6dB under voice RMS), peaks hitting −1.5dBTP after loudnorm −13.5 LUFS.

### Expression (best way)
- Face at w0 for EVERY actor + re-assert at key words. Default avatar faces smile —
  an unset face is a wrong face.
- Pair face with pose where it helps: `pose` verb accepts `"face"` — e.g.
  hands_on_head + shock, point pose + furious, both_arms_up + scream/joy.
- Listeners always react (shock/terror/scream/worried) — never leave a bystander neutral-smiling.
- ⚠️ hop/jump forces joy face in the air — remove hops on shock/scream beats or re-set
  the face on the landing word. ⚠️ `point` *verb* turns the body (BACK) — use pose `point`.
- Look direction: small `look` turns (≤45°) toward the speaker; never turn backs to lens.
- Verify in preview sheets at the actual key-word frames, not beat midpoints only.

### Blender visual (best quality that actually finishes on this laptop)
- Engine is Eevee. **Final quality ON** (`--quality final`): raytraced GI/reflections,
  shadow rays 3, fast GI, shadow resolution scale 1.0 — set in `blender_render.py`.
- DOF auto (on by default): wides sharp, mediums slight bg blur, close-ups stronger blur —
  this is the "3D" depth feel. Motion blur 0.5 shutter on. Don't disable either.
- **Render master 720×1280 @ samples 16, jobs 4**, then upscale to 1080×1920
  (lanczos + unsharp, crf18). Native 1080p samples24 = ~85s/frame ≈ 5 hours on this
  laptop (Intel iGPU software path) — never promise it; upscale looks planted-identical
  after YouTube recompression.
- Ray tracing resolution stays `"2"` (half-res traces). `"1"` (full-res) is 2–3× slower
  for invisible gain. Anisotropic filtering 16× is already set (crisp textures).
- Grade: engine post `vivid` preset — do not stack extra saturation filters.

## 5. Polish pass (after the 720p master, no re-render)

1. **Upscale to 1080p:** `scale=1080:1920:flags=lanczos,unsharp=5:5:0.8:5:5:0.0`, libx264 crf18 slow.
2. **Zoom punch-ins at twists:** split video at twist times; zoom pieces use
   `crop=iw/(1+0.005*n):ih/(1+0.005*n):centered,scale=1080:1920` (no commas in expressions —
   ffmpeg splits filters on commas). Twist windows: reveal word −0.4s … +1.1s.
3. **Vignette** `vignette=PI/5` on all pieces.
4. **Audio:** mix twist-hit track, loudnorm I=-13.5 TP=-1.5, alimiter 0.95.

## 6. Thumbnail (Xenost style, 1080×1920 PNG)

References are frame-grabs: huge character, one-word top text. Our stronger version:
- Big furious/shocked dad face top-center sticker (white border), gf scream bottom-left,
  Zenost shocked bottom-right — crops from the final video frames
- **Never crop through the burned-in caption** (now TOP of frame, ~9% height):
  start sticker crops below ~15% of frame height, and view the finished thumbnail
  to confirm no caption fragments or cut-off faces/text
- Text top: Montserrat 900, white with thick black stroke; keyword in yellow (`DAD?!`)
- Bottom red banner, auto-fit font so text never overflows: `WHO'S THE REAL OWNER?!`
- Saturation ×1.12, sharpness ×1.4
- Save to `Downloads\<Name>_Thumbnail.png`; user uploads via YouTube Studio custom thumbnail

## Formats: Shorts (9:16) AND Long video (16:9) — both mandatory

The user publishes in **both** formats. Default is Shorts; make Long when asked
("long video", "16:9", "full video"). Same story system, different specs:

### Shorts (vertical 1080×1920)
- Final: 1080×1920 (720p master upscale), 35–60s, cuts 1.6–2.4/s, hook <1s.
- Thumbnail: 1080×1920 vertical (section 6 recipe). Title ≤100 chars, hook first.

### Long video (landscape 1920×1080)
- Final: 1920×1080, 2–6 min (script 400–900 words), cuts 1.0–1.6/s —
  same-room scenes can breathe wider; pattern interrupt every 15–25s.
- Hook: question/tease in first 5s, title-card moment, then story.
  End screen last 20s: no critical dialogue there.
- Render: preview via `story_render --res 854x480 --samples 8` (make_video preview
  is hard-coded vertical), master `--res 1280x720 --samples 16 --quality final`,
  upscale `scale=1920:1080:flags=lanczos,unsharp…` crf18. Same segment-retry rules.
- Camera: landscape fits 2–3 people side-by-side — use medium/wide group shots more,
  still xclose on twist faces. Captions land lower-third automatically.
- Thumbnail: **1280×720 landscape** — faces left third, big text right two-thirds,
  keep bottom-right corner clear (duration badge), same fonts/banner style.
- Description: chapters (00:00 timestamps), pinned-comment hook question.
- Loudness: -14 LUFS both formats (YouTube normalises anyway).

### Naming (all formats)
`<Character>_<Topic>_1080p.mp4` Shorts · `<Character>_<Topic>_Long_1080p.mp4` long ·
thumbnails `<Character>_<Topic>_Thumbnail.png` / `<Character>_<Topic>_Long_Thumbnail.png`.

## 7. Delivery checklist

- [ ] check = 0 problems, preview sheets looked at by me (faces correct per beat, nobody cropped)
- [ ] Final file 1080×1920, ~40–60s, loudness ≈ -13.5 LUFS measured with ffprobe/loudnorm
- [ ] Twist hits land on reveal words (timings.json), music audible under voice
- [ ] **Reference lock measured on the final file:** ffmpeg scdet at 0.2 ≥1.0 cuts/s
      (and report the 0.35 hard-change rate honestly), ≥2 different sets used,
      `audio/music.wav` present (not synth fallback), narration wps reported
      (target ≥4.0, ceiling ~4.7)
- [ ] Thumbnail viewed by me, no caption fragments, no cut-off faces/text
- [ ] Tell user exactly: file path, duration, and that voice/music balance should be ear-checked
- [ ] Honest limits: characters are engine puppets (no lip-sync beyond captions),
      one-room stories can't scene-hop like reference channels

## ⚠️ Strike / channel-safety rules (mandatory, every video)

The user runs 4 channels (Zenost / Revost / Reyon / Zeyon), one universe each.
When the user just says a name — "Revost", "Reyon", "Zeyon", "Zenost" — use ONLY
that character's skill and cast. Never mix universes in one video.

1. **Original renders only** — never download and reuse clips/audio from Xenost,
   GreenBroRants, zastey, Gorilla Dad or anyone else. Style inspiration only.
2. **Original music only** — code-generated bed or synth loop. No copyrighted songs.
   This is the #1 strike cause.
3. **Thumbnail must show a real moment** from the video. Misleading thumbnails
   (fake money, characters not in the video) = policy strike risk.
4. **No identical re-uploads** — vary script, camera, music, expressions every video
   (YouTube "reused content" policy). Never copy another channel's script.
5. **Family-friendly** — no profanity in captions/title/thumbnail, no gore/detail
   violence, no real-person likeness claims. Roblox-style blocky world is fine.
6. **One universe per channel** — same file on multiple channels risks
   reused-content flags. Zenost videos: Zenost cast/sets/clothing only.
7. Titles unique per video; no fake claims ("100% real", fake money/gore bait).

## Reference channels

- Xenost: https://www.youtube.com/@Xenost-j3i — boom twists, fastest narration, huge close-ups
- GreenBroRants: https://www.youtube.com/@GreenBroRants — longer stories, prop-heavy frames
- zastey-44: https://www.youtube.com/@zastey-44 — fastest cuts (2.4/s)
- GorillaDadoffical: https://www.youtube.com/@GorillaDadoffical-h3z — muscle/grow transformations
