---
name: zeyon-style-video
description: Zeyon universe videos — college student & teacher comedy Shorts in the Town Story engine. Trigger: user says "Zeyon" (or Zeyon, college, teacher, class, exam, crush) and wants a video edited in this style. Strictly the Zeyon channel: zeyon, zeyon_crush, zeyon_english_teacher_pretty, zeyon_science_teacher_strict. Never mix Zenost/Revost/Reyon characters into a Zeyon video.
---

# Zeyon Style Video (college / teacher channel)

The user has 4 channels, one per universe. This skill is ONLY for the **Zeyon** channel.
When the user just says "Zeyon", make the video in this style immediately — no questions.

## Cast (use only these)

| Role | Avatar | Look |
|---|---|---|
| Zeyon (college student, main) | `zeyon` | Navy coat college student |
| Crush | `zeyon_crush` | College student, white shirt + navy pants |
| English teacher (pretty lecturer) | `zeyon_english_teacher_pretty` | Kind but sharp |
| Science teacher (strict) | `zeyon_science_teacher_strict` | Navy coat, rules above all |

## Town guest cast (supporting only)

Any of the 33 general Town Story characters (see the `town-story-cast` skill)
may appear as college staff/classmates — teacher & principal as staff cameos,
lunchlady (cafeteria), classmates as crowd leads, doctor (nurse-office gag).
The two named Zeyon teachers + Zeyon/crush always lead; guests never replace them.

## Sets (closest engine sets, in order)

- College building/street: `school_front`
- Classroom/corridor: `school_hall`, exam/desk scenes: `map_room`
- Cafeteria break: `cafeteria`
- Park after class: `park`, playground games: `playground`
- Never use office/maze/bedroom sets unless the line clearly is at home.

## Tone & script style

College comedy: strict science teacher catching cheating/phone use, English teacher
kind-but-sharp resets, crush misunderstandings, exam-day panic. Twist pattern:
student thinks he is safe → strict teacher appears → pretty teacher saves → twist.
Clean school humour only: no romance beyond shy/cute, no disrespectful teacher portrayal
that mocks real teachers harshly — funny, not mean.

## Shared house style (same measurements as zenost-style-video)
> Universal structure/SFX/workflow (v5): also read skills/roblox-comedy-editing/SKILL.md - channel rules above win on cast/voice/loudness (-13.5 LUFS)/music (soft pad -18dB)/pipeline.

Read the `zenost-style-video` skill first, then apply Zeyon differences below.
Essentials:

- Cuts every 0.7–2s, no shot >3s; classroom scenes can run 1.4 cuts/s
- Narration ~3.8–4.2 words/s, target 40–60s total
- Face at w0 for EVERY actor every beat (strict teacher = `furious`/`angry`,
  caught student = `terror`/`shock`, English teacher = `smug`/`happy`,
  crush shy = `blushing` where it fits, panic = `worried`)
- ⚠️ hop/jump forces joy face — remove hops where face must stay serious/caught
- Movement every beat: run to class, walk with books (hold homework item),
  point pose, hands_on_head panic, teacher arms_crossed authority
- Twist sound on reveal words ("caught!", teacher enter): sub boom + crack + growl
  + short riser (see shared skill). Phone buzz/ding for phone-caught beats.
- Music bed soft pad-only -18dB under voice, loudness -13.5 LUFS, music must be original/code-made
- Hook: student running to class / alarm face in first second

## Reference-level editing — ALL in Blender (mandatory)

Reference signatures to copy (measured): GreenBroRants one-word-rule concepts
("One Awake", "Sentence Finisher") — Zeyon episodes are built around ONE school
rule/German word trick per video, prop-carried (phone, homework, sign);
Xenost twist booms on every reveal ("caught!"); zastey fast-cut montages for
exam-day panic chains; GorillaDad grow-swells for strict-teacher entrance power.
Cut on the action word; face/transform exactly on the trigger word.

**Blender pipeline (all editing in Blender/Eevee, no external footage):**
- Compositor: exposure → bloom glare (final = High, threshold .85–.92) → sRGB →
  sat/contrast/lift Roblox-style. `hall` look for classroom/corridor (fluorescent,
  clean whites), `day` for school front, `room` for Zeyon's room. Plan `"look"`.
- DOF auto (close-ups ~6px@540 blur) + motion blur 0.5 ON — depth + smooth motion.
- Final quality: raytraced GI ON, shadow rays 3, fast GI, shadow scale 1.0.
- Master 720×1280 samples16 jobs4 → upscale 1080×1920. Native 1080p ≈5h — never.
- Engine post (vivid grade, captions, foley/music) then polish: zoom punch-ins
  at twists, twist-boom track, vignette (zenost-style-video §5).

## Camera / SFX / Expression / Blender visual (mandatory, best practice)

**🎬 Reference edit lock (measured from Xenost "my DAD is the weakest man alive!"
vdtc97lbbNI, 2026-12-20 — full rules in the zenost-style-video skill, mandatory here too):**
60.5s video = **45 hard scene cuts (0.74/s)**, 286 words = **4.73 wps**, narrator F0
≈200Hz, **-13.23 LUFS** hot peaks. Copy the craft, never footage/audio/script.
Non-negotiables: ≥2 sets with a mid-video place change (a one-room video measures
~0.25 hard cuts/s and feels static); characters fill the frame (no distant wide
hook >1s); action/gag/entrance per beat, finale bigger than intro; real generated
`audio/music.wav` at --music-db 18 soft pad (engine synth bed alone = inaudible, a fail; percussive -12dB bed retired as too loud);
every beat needs a shot at `at: 0`; no `prop:` close shots (camera inside the
actor); `medium` framing by default, `xclose` only for the climax reveal; verify
on the final file with ffmpeg scdet (≥0.7 hard cuts/s) + preview 0 empty frames.
Second reference A_YlyvnhLA0 (grandma, 5.06 wps, F0~210Hz): captions are TOP-center (engine word style base=0.09), cuts are drastic reframing (close<->medium<->top-down) even in one room; if voice lands <4.2 wps, atempo the voice stem 1.15x and scale timings.json. See zenost skill lock.

**Camera angles:** 2–3 shots per beat, never same az/size twice in a row. Strict teacher
entrance = low `ground` angle (powerful), caught student = `high` angle looking down,
reveal word = xclose face cut on that exact word, crush reaction from opposite az.
Runs to class = follow shots. Wide shots centre the group. Check = 0 problems.

**SFX:** twist boom (sub 115→37Hz punch + crack transient + growl + minor stab,
0.2s riser before) on "caught!"/teacher-enter/reveal words; phone `ding`/`ui_pop`
when phone is caught, `wood_knock` door knocks, `thud` desk-slam/fall impacts,
whoosh only on place changes, footsteps automatic. Gains ×1.6, ≈60+ events/video,
music soft pad -18dB under voice, loudnorm -13.5 LUFS TP -1.5. Original music only.

**Expression:** face at w0 for EVERY actor + re-assert at key words. Strict teacher =
`furious`, caught Zeyon = `terror`/`shock`, English teacher = `smug`/`happy`,
crush = `worried`/`shock`, exam panic = `worried`. ⚠️ hop/jump forces joy face —
remove hops on caught/panic beats. ⚠️ point *verb* turns body (BACK) — use pose
`point` (teacher pointing is the signature pose). Listeners always react.

**Blender visual:** Eevee final quality ON (raytraced GI, shadow rays 3, fast GI),
DOF auto + motion blur 0.5 ON (3D depth), master 720×1280 samples16 jobs4 then
upscale 1080×1920 lanczos+unsharp crf18. Native 1080p ≈5 hours here — never.
Vivid grade in post, no extra saturation stacking.

## Thumbnail (Zeyon style)

1080×1920. Zeyon shocked face big center-left + strict teacher furious face top-right
(sticker collage, white borders). Huge Montserrat-900 text top: white, keyword in
**green** (#22C55E, chalkboard vibe). Bottom banner dark green:
`THE TEACHER SAW EVERYTHING?!` style question. Faces cropped BELOW the burned
caption line (TOP of frame, base=0.09 — start stickers below ~15% height) — no caption fragments, no cut-off chins.
Saturation ×1.12, sharpness ×1.4.

## ⚠️ Strike / channel-safety rules (mandatory, every video)

1. **Original renders only** — never download and reuse clips/audio from Xenost,
   GreenBroRants, zastey, Gorilla Dad or anyone else. Style inspiration only.
2. **Original music only** — code-generated bed or synth loop. No copyrighted songs.
   This is the #1 strike cause.
3. **Thumbnail must show a real moment** from the video (real teacher/student
   faces from the actual render). Misleading thumbnails = policy strike risk.
4. **No identical re-uploads** — vary script, camera, music, expressions every video
   (YouTube "reused content" policy). Never copy another channel's script.
5. **Family-friendly / school-safe** — no profanity in captions/title/thumbnail,
   no cheating glorified as a how-to, no bullying content. Keep it clean comedy.
6. **One universe per channel** — Zeyon videos: Zeyon cast/sets/clothing only.
   Same file on multiple channels risks reused-content flags.
7. Titles unique per video; describe the actual twist, no fake claims.

## Voice

**🎙️ UNIVERSAL VOICE LOCK (2026-12-19 — supersedes the old unique-voice lock):**
the exact reference voice in `assets/voice-reference/voice-preview.mp3`
(user-supplied `Downloads/voice-preview.mp3`; 7.36s, 32kHz mono MP3, SHA256
`E25D669B55ACE3C9CCCF8CB8113FA11997E484122180CEA682291F870654B4AF`) is the voice
for **ALL FOUR channels** — Zenost, Revost, Reyon and Zeyon use this same voice.
Measured from that file: median F0 ≈190.5Hz, mean ≈189.8Hz (p25 150.9 / p75 219.2Hz),
integrated loudness -19.23 LUFS, true peak -2.08 dBTP, LRA 1.8. Closest measured
free TTS match is edge `en-US-RogerNeural` (≈190Hz; Alex mp3 ≈186Hz, Xenost ≈200Hz).
Zeyon speed = **1.1**. Channels now differ by pacing only: Reyon 1.25 (fastest),
Zenost 1.15, Zeyon 1.1, Revost 1.0 (slowest).
Auto-voice is the default (no user recording needed); user's own Zeyon recording
always wins if provided. Retired (do not use unless the user re-opens): Kokoro
`am_adam`, `en-GB-OliverNeural`, `en-US-EricNeural`, `en-US-GuyNeural`, and
ElevenLabs-Alex-as-Zenost-only. Set settings before voicing to this locked voice
at speed 1.1, and say which voice was used.

## Formats: Shorts (9:16) AND Long (16:9) — both mandatory

Default Shorts; Long when the user says "long video / 16:9 / full video".
- **Shorts:** 1080×1920 final (720p master upscale), 35–60s, cuts 1.6–2.4/s,
  hook <1s, vertical thumbnail (above).
- **Long:** 1920×1080, 2–6 min (GreenBroRants-style longer episodes OK),
  cuts 1.0–1.6/s, one-word-rule hook in first 5s, pattern interrupt every
  15–25s, end screen last 20s dialogue-free.
  Render: preview `story_render --res 854x480 --samples 8` (make_video preview is
  vertical-only), master `--res 1280x720 --samples 16 --quality final`, upscale
  1920:1080 lanczos+unsharp crf18. Landscape = classroom rows side-by-side,
  xclose on caught/terror faces at reveal words.
- **Long thumbnail:** 1280×720 — Zeyon/teacher faces left, text right,
  bottom-right clear (duration badge), green chalkboard style.
  Description with chapters + pinned question. Loudness -14 LUFS both formats.
- Naming: `Zeyon_<Topic>_1080p.mp4` / `Zeyon_<Topic>_Long_1080p.mp4`, thumbnails likewise.

## Delivery

Same as shared skill: check = 0 problems → preview sheets looked at → final →
1080p polished file in Downloads, named `Zeyon_<Topic>_1080p.mp4`,
thumbnail `Zeyon_<Topic>_Thumbnail.png`. Report measured loudness + duration.
