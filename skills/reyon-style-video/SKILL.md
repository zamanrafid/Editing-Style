---
name: reyon-style-video
description: Reyon universe videos — young-adult friendship/hangout comedy Shorts in the Town Story engine. Trigger: user says "Reyon" (or Reyon, best friend, girlfriend, hangout) and wants a video edited in this style. Strictly the Reyon channel: reyon, reyon_best_friend, reyon_close_friend, reyon_girlfriend. Never mix Zenost/Revost/Zeyon characters into a Reyon video.
---

# Reyon Style Video (friends / hangout channel)

The user has 4 channels, one per universe. This skill is ONLY for the **Reyon** channel.
When the user just says "Reyon", make the video in this style immediately — no questions.

## Cast (use only these)

| Role | Avatar | Look |
|---|---|---|
| Reyon (main, young adult) | `reyon` | Grown-up main character, relaxed |
| Best friend (hype man) | `reyon_best_friend` | Loud, loyal, terrible advice |
| Close friend | `reyon_close_friend` | Calm friend, dry jokes |
| Girlfriend | `reyon_girlfriend` | Bright, brutally honest |

## Town guest cast (supporting only)

Any of the 33 general Town Story characters (see the `town-story-cast` skill)
may join the friend group as classmates/cameos — red, kai, remy (selfie kid),
jax (rival), tess (camera), skye (influencer), teacher/principal as authority bits.
Reyon + his named friends always lead; guests support the gag, never replace them.

## Sets (closest engine sets, in order)

- Hangout/cafe street: `school_front`
- Park hangout: `park`, playground: `playground`
- Cafeteria/food scenes: `cafeteria`
- Reyon's room: `bedroom`
- Never use office/maze/north_pole sets for Reyon.

## Tone & script style

Young-adult friendship comedy: best-friend trust-me disasters, girlfriend catching lies,
group-chat plans gone wrong, small money/food bets. Twist pattern: plan sounds easy →
friend ruins it → girlfriend saves/reveals. Light slang OK, zero swearing,
no romance beyond playful/family-friendly.

## Shared house style (same measurements as zenost-style-video)
> Universal structure/SFX/workflow (v5): also read skills/roblox-comedy-editing/SKILL.md - channel rules above win on cast/voice/loudness (-13.5 LUFS)/music (soft pad -18dB)/pipeline.

Read the `zenost-style-video` skill first, then apply Reyon differences below.
Essentials:

- Cuts every 0.7–2.5s (Reyon can be slightly calmer than Zenost: aim ~1.6 cuts/s), no shot >3s
- Narration ~3.8–4.2 words/s, target 40–60s total
- Face at w0 for EVERY actor every beat (best friend panic = `terror`,
  girlfriend caught-you = `scream`/`angry`, Reyon smug = `smug`, friend deadpan = `sus`)
- ⚠️ hop/jump forces joy face — remove hops where face must stay serious/shocked
- Movement every beat: walk/run to meet, wave, point pose, hands_on_head panic,
  dance/jump only on celebration beats
- Twist sound on reveal words: sub boom + crack + growl + short riser (see shared skill)
- Music bed soft pad-only -18dB under voice, loudness -13.5 LUFS, music must be original/code-made
- Hook: friend group running/arguing in first second, big motion

## Reference-level editing — ALL in Blender (mandatory)

Reference signatures to copy (measured): zastey-44 fastest cutting (2.37 cuts/s) —
Reyon targets that energy on montage/disaster chains; Xenost twist booms on every
reveal word; GreenBroRants held signs/props carry the joke ("SAY IT AGAIN" signs);
GorillaDad growth swells for best-friend power moments. Reyon rule: cut on the
action word, transformation/reaction exactly on the trigger word, never after.

**Blender pipeline (all editing in Blender/Eevee, no external footage):**
- Compositor: exposure → bloom glare (final = High, threshold .85–.92, strength ~0.4) →
  sRGB → sat/contrast/lift. `day` look for park/street, `hall` for cafeteria,
  `room` for Reyon's room. Pick via plan `"look"`.
- DOF auto (close-ups ~6px@540 background blur) + motion blur 0.5 — keep both ON.
- Final quality: raytraced GI ON, shadow rays 3, fast GI, shadow scale 1.0.
- Master 720×1280 samples16 → upscale 1080p (native 1080p ≈5h here, never).
- Engine post (vivid grade, captions, foley/music mix) then polish pass:
  zoom punch-ins at twists, twist-boom track, vignette (zenost-style-video §5).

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

**Camera angles:** 2–3 shots per beat, never same az/size twice in a row. Trust-me disaster
reveals = xclose on Reyon's/best friend's face at the reveal word, girlfriend reaction
cut from the opposite az, hangout wides = `high` angle group shots, runs = follow shots.
Wide shots centre the group. Check must be 0 problems (BACK/BLOCK/INSIDE/EDGE).

**SFX:** twist boom (sub 115→37Hz punch + crack transient + growl + minor stab,
0.2s riser before) on reveal/"caught" words; pops on jumps/landings (`thud`),
phone `ding`, sparkle on plan reveals, whoosh only on place changes, footsteps
automatic. Gains ×1.6, ≈60+ events/video, music soft pad -18dB under voice,
loudnorm -13.5 LUFS TP -1.5. Original/code-made music only.

**Expression:** face at w0 for EVERY actor + re-assert at key words. Reyon smug =
`smug`, best-friend panic = `terror`/`shock`, caught lying = `scream`/`angry` on
girlfriend, deadpan friend = `sus`, celebration only = joy hop faces allowed.
⚠️ hop/jump forces joy face — remove hops on shock/scream beats. ⚠️ point *verb*
turns the body (BACK) — use pose `point`. Listeners always react visibly.

**Blender visual:** Eevee final quality ON (raytraced GI, shadow rays 3, fast GI),
DOF auto + motion blur 0.5 ON (3D depth), master 720×1280 samples16 jobs4 then
upscale 1080×1920 lanczos+unsharp crf18. Native 1080p ≈5 hours here — never.
Vivid grade in post; bright Reyon colours come from grade, not extra filters.

## Thumbnail (Reyon style)

1080×1920. Reyon + best friend big shocked faces (two-shot sticker collage),
huge Montserrat-900 text top: white, keyword in **sky blue** (#38BDF8).
Bottom banner in teal: `BRO TRUSTED THE WRONG FRIEND?!` style question.
Faces cropped BELOW the burned caption line (TOP of frame, base=0.09 — start stickers below ~15% height) — no caption fragments.
Saturation ×1.15, sharpness ×1.4. Keep it youthful/bright, not luxury-dark.

## ⚠️ Strike / channel-safety rules (mandatory, every video)

1. **Original renders only** — never download and reuse clips/audio from Xenost,
   GreenBroRants, zastey, Gorilla Dad or anyone else. Style inspiration only.
2. **Original music only** — code-generated bed or synth loop. No copyrighted songs.
   This is the #1 strike cause.
3. **Thumbnail must show a real moment** from the video. Misleading thumbnails
   (fake money, fake characters not in video) = policy strike risk.
4. **No identical re-uploads** — vary script, camera, music, expressions every video
   (YouTube "reused content" policy). Never copy another channel's script.
5. **Family-friendly** — no profanity in captions/title/thumbnail, no risky
   behaviour shown as cool (no stealing/fighting glorified), keep it Roblox-safe.
6. **One universe per channel** — Reyon videos: Reyon cast/sets/clothing only.
   Same file on multiple channels risks reused-content flags.
7. Titles unique per video; no fake claims in title/thumbnail.

## Voice

**🎙️ UNIVERSAL VOICE LOCK (2026-12-19 — supersedes the old unique-voice lock):**
the exact reference voice in `assets/voice-reference/voice-preview.mp3`
(user-supplied `Downloads/voice-preview.mp3`; 7.36s, 32kHz mono MP3, SHA256
`E25D669B55ACE3C9CCCF8CB8113FA11997E484122180CEA682291F870654B4AF`) is the voice
for **ALL FOUR channels** — Zenost, Revost, Reyon and Zeyon use this same voice.
Measured from that file: median F0 ≈190.5Hz, mean ≈189.8Hz (p25 150.9 / p75 219.2Hz),
integrated loudness -19.23 LUFS, true peak -2.08 dBTP, LRA 1.8. Closest measured
free TTS match is edge `en-US-RogerNeural` (≈190Hz; Alex mp3 ≈186Hz, Xenost ≈200Hz).
Reyon speed = **1.25** (fastest of the four). Channels now differ by pacing only:
Reyon 1.25, Zenost 1.15, Zeyon 1.1, Revost 1.0 (slowest).
Auto-voice is the default (no user recording needed); user's own Reyon recording
always wins if provided. Retired (do not use unless the user re-opens): Kokoro
`am_adam`, `en-GB-OliverNeural`, `en-US-EricNeural`, `en-US-GuyNeural`, and
ElevenLabs-Alex-as-Zenost-only. Set settings before voicing to this locked voice
at speed 1.25, and say which voice was used.

## Formats: Shorts (9:16) AND Long (16:9) — both mandatory

Default Shorts; Long when the user says "long video / 16:9 / full video".
- **Shorts:** 1080×1920 final (720p master upscale), 35–60s, cuts 1.8–2.4/s
  (Reyon keeps zastey energy), hook <1s, vertical thumbnail (above).
- **Long:** 1920×1080, 2–5 min, cuts 1.2–1.8/s, tease hook in first 5s,
  pattern interrupt every 15–25s, end screen last 20s dialogue-free.
  Render: preview `story_render --res 854x480 --samples 8` (make_video preview is
  vertical-only), master `--res 1280x720 --samples 16 --quality final`, upscale
  1920:1080 lanczos+unsharp crf18. Landscape = hangout group shots side-by-side,
  xclose still on caught/shock faces.
- **Long thumbnail:** 1280×720 — Reyon/best-friend faces left, text right,
  bottom-right clear (duration badge), sky-blue/teal Reyon style.
  Description with chapters + pinned question. Loudness -14 LUFS both formats.
- Naming: `Reyon_<Topic>_1080p.mp4` / `Reyon_<Topic>_Long_1080p.mp4`, thumbnails likewise.

## Delivery

Same as shared skill: check = 0 problems → preview sheets looked at → final →
1080p polished file in Downloads, named `Reyon_<Topic>_1080p.mp4`,
thumbnail `Reyon_<Topic>_Thumbnail.png`. Report measured loudness + duration.
