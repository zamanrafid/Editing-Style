---
name: revost-style-video
description: Revost universe videos — CEO/president old-money office comedy Shorts in the Town Story engine. Trigger: user says "Revost" (or Revost, CEO, president, office, boss) and wants a video edited in this style. Strictly the Revost channel: revost_ceo, revost_dad_president, revost_female_pa, revost_female_secretary, revost_grandpa_chairman. Never mix Zenost/Reyon/Zeyon characters into a Revost video.
---

# Revost Style Video (CEO / President channel)

The user has 4 channels, one per universe. This skill is ONLY for the **Revost** channel.
When the user just says "Revost", make the video in this style immediately — no questions.

## Cast (use only these)

| Role | Avatar | Look |
|---|---|---|
| CEO (main) | `revost_ceo` | Old-money navy suit, calm/handsome |
| President dad | `revost_dad_president` | Burgundy suit, father's authority |
| Female PA | `revost_female_pa` | White shirt PA, efficient |
| Secretary | `revost_female_secretary` | Knit sweater, sharp |
| Chairman grandpa | `revost_grandpa_chairman` | Grandpa chairman, final boss energy |

## Town guest cast (supporting only)

Any of the 33 general Town Story characters (see the `town-story-cast` skill)
may cameo as outside-office encounters — mayor (city business), principal
(donor-school gag), doctor, pizza_guy/fogg (deliveries), santa (Christmas episode).
The Revost family always leads; guests never take the twist away from them.

## Sets (closest engine sets, in order)

- Office/desk scenes: `map_room` (desk) or `dining_room` (long boardroom table)
- Office corridor/meeting arrival: `school_hall`
- CEO home/lounge: `bedroom`
- Outside the office tower: `school_front`
- Never use classroom/playground/maze sets for Revost.

## Tone & script style

Deadpan rich-CEO comedy: money, meetings, luxury problems, boss vs PA/secretary,
president dad overruling the CEO, grandpa chairman ending every argument.
Short punchy lines. Twist pattern: employee/PA thinks CEO is broke/soft →
reveal (black card / president arrives / grandpa owns the building).
Family-friendly, no swearing, no insults about real people.

## Shared house style (same measurements as zenost-style-video)
> Universal structure/SFX/workflow (v5): also read skills/roblox-comedy-editing/SKILL.md - channel rules above win on cast/voice/loudness (-13.5 LUFS)/music (soft pad -18dB)/pipeline.

Full pipeline, staging, sound and render rules live in the `zenost-style-video` skill —
read it first, then apply Revost differences below. Essentials:

- Cuts every 0.7–2s, no shot >3s, hook motion in first second
- Narration ~4 words/s, target 40–55s total
- Face at w0 for EVERY actor every beat (furious/annoyed = `furious`/`angry`,
  smug CEO = `smug`, PA panic = `worried`, chairman = `sus`/`smug`)
- ⚠️ hop/jump forces joy face — remove hops where face must stay serious
- Movement every beat: walk, point pose, arms_crossed, facepalm for CEO frustration
- Twist sound on reveal words: sub boom + crack + growl + short riser (see shared skill)
- Music bed soft pad-only -18dB under voice, loudness -13.5 LUFS, music must be original/code-made

## Reference-level editing — ALL in Blender (mandatory)

Reference signatures to copy (measured): Xenost twist booms on reveal words;
zastey fastest cuts (2.4/s) for montage moments; GorillaDad growth = sub-bass swell
per transformation; GreenBroRants prop-carried gags (signs, cards, sticky notes).
Revost version: CEO entrance = slow low-angle push-in, black-card/reveal twist hits
on the exact word, PA panic reaction cuts, chairman grandpa = final wide + boom.

**Blender pipeline (all editing in Blender/Eevee, no external footage):**
- Compositor per look: exposure → bloom glare (High quality final, threshold .85–.92) →
  sRGB → sat/contrast (Roblox ColorCorrection style). `hall` look for office corridors,
  `room` for CEO lounge, `day` exteriors. Pick via plan `"look"`.
- DOF auto (wide sharp → close-up ~6px@540 blur) + motion blur 0.5 — background melt
  is the luxury-3D feel. Never disable.
- Final quality: raytraced GI ON, shadow rays 3, fast GI, shadow scale 1.0.
- Master 720×1280 samples16 → upscale 1080p (native 1080p ≈5h on this laptop).
- Engine post: vivid grade, one-word captions, foley + music mix, then polish pass
  (zoom punch-ins at twists, twist-boom track, vignette) from zenost-style-video §5.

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

**Camera angles:** 2–3 shots per beat, never same az/size twice in a row. CEO/President
reveals = low `ground` xclose (powerful), PA panic = `high` angle looking down,
signature moments cut to xclose face exactly on the reveal word. Wide shots centre
the group, follow on walkers. Check must be 0 problems (BACK/BLOCK/INSIDE/EDGE).

**SFX:** twist boom (sub 115→37Hz punch + crack transient + growl + minor stab,
0.2s riser before) on reveal words; `ding` card/approval moments, `ui_pop`
small accents, `whoosh` only on place changes, `thud` impacts. Gains ×1.6,
≈60+ events/video, music soft pad -18dB under voice, loudnorm -13.5 LUFS TP -1.5.
Original/code-made music only — never copyrighted tracks.

**Expression:** face at w0 for EVERY actor + re-assert at key words. CEO = `smug`
calm control, furious only at the twist (`furious`), President dad = `angry`→`furious`,
PA panic = `worried`/`terror`, secretary = `sus`, chairman = `smug` final-boss calm.
⚠️ hop/jump forces joy face — remove hops on serious beats. ⚠️ point *verb* turns
the body (BACK) — use pose `point`. Listeners always react, never default-smile.

**Blender visual:** Eevee final quality ON (raytraced GI, shadow rays 3, fast GI),
DOF auto + motion blur 0.5 ON (the 3D depth feel), render master 720×1280
samples16 jobs4, then upscale 1080×1920 lanczos+unsharp crf18. Native 1080p on
this laptop ≈5 hours — never do it. Vivid grade in post, no extra saturation filters.

## Thumbnail (Revost style)

1080×1920. CEO or President big face center (angry/smug), huge Montserrat-900 text top:
white, keyword in **gold yellow** (#FFD400). Bottom banner in navy/black (not red):
`MY BOSS IS BROKE?!` style question. Faces cropped BELOW the burned caption line
(TOP of frame, base=0.09; start stickers below ~15% height) so no caption fragments appear. Saturation ×1.12, sharpness ×1.4.

## ⚠️ Strike / channel-safety rules (mandatory, every video)

1. **Original renders only** — never download and reuse clips/audio from Xenost,
   GreenBroRants, zastey, Gorilla Dad or anyone else. Style inspiration only.
2. **Original music only** — code-generated bed or synth loop. No copyrighted songs,
   no movie/TV audio. This is the #1 strike cause.
3. **Thumbnail must show a real moment** from the video (true face/character).
   Misleading thumbnails = policy strike risk.
4. **No identical re-uploads** — vary script, camera angles, music and expressions
   every video (YouTube "reused content" policy). Never copy another channel's script.
5. **Family-friendly** — no profanity in captions/title/thumbnail, no gore/violence
   detail, no real-person likeness claims. Roblox-style blocky world is fine.
6. **One universe per channel** — Revost videos: Revost cast/sets/clothing only.
   Cross-posting the same file to multiple channels risks reused-content flags.
7. Titles unique per video; no ALL-CAPS spam beyond 1–2 words, no fake ("100% real" etc).

## Voice

**🎙️ UNIVERSAL VOICE LOCK (2026-12-19 — supersedes the old unique-voice lock):**
the exact reference voice in `assets/voice-reference/voice-preview.mp3`
(user-supplied `Downloads/voice-preview.mp3`; 7.36s, 32kHz mono MP3, SHA256
`E25D669B55ACE3C9CCCF8CB8113FA11997E484122180CEA682291F870654B4AF`) is the voice
for **ALL FOUR channels** — Zenost, Revost, Reyon and Zeyon use this same voice.
Measured from that file: median F0 ≈190.5Hz, mean ≈189.8Hz (p25 150.9 / p75 219.2Hz),
integrated loudness -19.23 LUFS, true peak -2.08 dBTP, LRA 1.8. Closest measured
free TTS match is edge `en-US-RogerNeural` (≈190Hz; Alex mp3 ≈186Hz, Xenost ≈200Hz).
Revost speed = **1.0** (slowest of the four). Channels now differ by pacing only:
Reyon 1.25 (fastest), Zenost 1.15, Zeyon 1.1, Revost 1.0.
Auto-voice is the default (no user recording needed); a user's own Revost recording
always wins if provided. Retired (do not use unless the user re-opens): Kokoro
`am_adam`, `en-GB-OliverNeural`, `en-US-EricNeural`, `en-US-GuyNeural`, and
ElevenLabs-Alex-as-Zenost-only. Set settings (provider+voice+speed) to this locked
voice at speed 1.0 before voicing, and say which voice was used.

## Formats: Shorts (9:16) AND Long (16:9) — both mandatory

Default Shorts; Long when the user says "long video / 16:9 / full video".
- **Shorts:** 1080×1920 final (720p master upscale), 35–60s, cuts 1.6–2.4/s,
  hook <1s, vertical thumbnail (above).
- **Long:** 1920×1080, 3–8 min (CEO stories can run longer), cuts 1.0–1.6/s,
  tease-question hook in first 5s, pattern interrupt every 15–25s,
  end screen last 20s with no critical dialogue.
  Render: preview `story_render --res 854x480 --samples 8` (make_video preview is
  vertical-only), master `--res 1280x720 --samples 16 --quality final`, upscale
  1920:1080 lanczos+unsharp crf18. Landscape fits PA+CEO+President side-by-side —
  use group mediums/wides, xclose still on twist faces.
- **Long thumbnail:** 1280×720 — faces left, text right, bottom-right clear
  (duration badge), navy/gold Revost style. Description with chapters + pinned question.
- Loudness -14 LUFS both formats. Naming: `Revost_<Topic>_1080p.mp4` /
  `Revost_<Topic>_Long_1080p.mp4`, thumbnails likewise.

## Delivery

Same as shared skill: check = 0 problems → preview sheets looked at → final →
1080p polished file in Downloads, named `Revost_<Topic>_1080p.mp4`,
thumbnail `Revost_<Topic>_Thumbnail.png`. Report measured loudness + duration.
