---
name: roblox-comedy-editing
description: Editing style for fast, vertical Roblox-style family/school/office comedy videos (Shorts, Reels, long episodes). Use whenever the user asks to edit, storyboard, time or render a blocky-character comedy video, or mentions Zenost, Revost, Reyon or Zeyon episodes, even in Banglish.
---

# Roblox comedy video, A to Z (v5)

Status (v5): visual and loudness values marked "measured" come from ONE reference Short ("Someone knocked on our DOOR", 36.6 s). Structure and word rate are measured from the same Short. SFX names are suggestions, not identified by ear.

Use only the user's own characters, stories, sounds and artwork. Read the channel skill first (zenost-style-video / revost-style-video / reyon-style-video / zeyon-style-video) for cast, voice lock, staging and render rules, then apply this file's structure, SFX and workflow rules.

> **Integration lock (2026-12-23, editing-style repo): this is the UNIVERSAL
> skill read by all four channel skills. Where this file and a channel skill
> disagree, the channel skill wins on: exact cast/avatar IDs, sets, locked
> voice, Blender/Eevee pipeline, twist-boom recipe and final loudness.
> This file wins on: episode structure/timing table, workflow approval
> gates, SFX cue sheet, title pattern, safe zones and upload/QA steps.
> Conflicts resolved once here so nothing downstream guesses:**
> - **Loudness:** this v5 reference measures -16 LUFS, but the house ship
>   target stays **-13.5 LUFS TP -1.5** (measured on 4+ Xenost references).
>   -16 LUFS is that ONE video only — do not ship it.
> - **Music:** v5 says 18–22 dB under voice; house ship = soft pad-only
>   loop (no kick/hats) at **--music-db 18**, voice upfront. (The old
>   percussive bed at -12 dB was flagged "too loud" by the user — retired.)
> - **Captions:** v5 reference = ALL CAPS heavy geometric sans at ~15% from
>   top. House engine = one-word Fredoka lowercase at TOP (~9%, `base=0.09`).
>   Both agree it is top-center, never over faces — keep the engine style
>   unless the user explicitly asks for the ALL-CAPS restyle.
> - **Length:** v5 reference is 36.6 s (35–45 s); house target 40–60 s with
>   the v5 structure scaled proportionally (see timing table below).

## Workflow (stop for approval after steps 1, 3, 5 and 7)
1. Idea and title. 2. Script. 3. Voice. 4. Word timings. 5. Characters. 6. Sets. 7. First 10 s animated. 8. Full animation. 9. Captions, SFX, music. 10. QA. 11. Render. 12. Upload.

Approval gates apply to new-topic ideation. Exception: when the user just says a
channel name ("Zenost", "Revost", "Reyon", "Zeyon") asking for that channel's next
video, the channel skill's "make it immediately, no questions" rule wins — run the
gates silently and only stop if a real blocker appears (missing script/voice).

## Idea and title
- One everyday problem the whole family reacts to.
- Title pattern: "My [person] can [absurd thing]!", one word in CAPS.
- Offer 5 titles; let the user pick.

## Script
- Simple words, short sentences, family safe.
- Follow the timing table below. Write a new story; never copy the reference's lines or plot.
- Output a shot list: shot, line, characters, action, face, location, SFX.

## Voice and timing
- Record or generate the whole script in one take with a voice the user is licensed to use.
  House rule: the locked universal voice (assets/voice-reference/voice-preview.mp3,
  see zenost-style-video §1) for all channels; a user-supplied vo_raw.mp3 always wins.
- Get word timestamps (faster-whisper / engine timings.json). Every cut, face change and SFX lands on a word.

## Cast (keep looks identical in every video)
Shorthand only — exact avatar IDs and looks live in the channel skills, which win:
- ZENOST (family): zenost, zenost_girlfriend, zenost_dad, zenost_mom,
  zenost_little_brother, zenost_cat, zenost_grandpa, zenost_grandma (+ big brother, ivy).
- REVOST (office): revost_ceo, revost_dad_president, revost_female_pa,
  revost_female_secretary, revost_grandpa_chairman.
- REYON (friendship): reyon, reyon_girlfriend, reyon_best_friend, reyon_close_friend.
- ZEYON (school): zeyon, zeyon_crush, zeyon_english_teacher_pretty,
  zeyon_science_teacher_strict.
- Guests: any of the 33 town-story-cast characters, supporting only.
- Show a front-view contact sheet of the cast before animating.

## Sets
- Bright midday light, indoor fill lights, no dark rooms.
- Use only assets licensed for monetised use and keep a CREDITS.md.

## Poses
Proud, pointing, shocked, crying, sitting, waving, panicking, laughing, hands up, plus a small idle on top.

## Format
- Shorts: 1080x1920, 30 fps, 35-45 s (reference: 36.6 s) — scale the timing table for the house 40-60 s target. Long episodes are not covered by the reference; use the channel skill's Long (16:9) rules.
- Keep text and faces out of the top 10% and bottom 20% (captions sit in the top band, ~9-15% from top, never over faces).

## Structure and timing (measured from the reference; about 170 words, 4.5 words per second)
| Time | Beat | Job |
|---|---|---|
| 0-2 s | Hook | the problem, said at once, already on screen |
| 2-9 s | Everyone reacts | one family member per shot, each funnier |
| 9-13 s | Pressure rises | problem gets closer, visual sign gag |
| 13-18.5 s | Special character | baby uses her power |
| 18.5-23.5 s | Twist | a phone reveals the real cause |
| 23.5-30.5 s | Confrontation | narrator roasts the culprit |
| 30.5-34 s | Set-piece | strong dad, big physical payoff |
| 34-36.6 s | Comment prompt | ask viewers about their own family, then end |

Scale the times for other lengths. Narration is first person, past tense, short sentences.

## Cuts and camera (measured)
- About 32 shots in 36.6 s: average 1.15 s, mostly 0.7-1.9 s. First cut at 1.0 s.
- Hard cuts only; no dissolves or wipes seen.
- Slow push-in or drift inside shots; no still frames.
- Shot types: wide room, single-character medium or close, prop insert (phone screen), outside-house wide, low view for a lifted object.
- One new action per shot; the narrator's subject is on screen.

## Captions (measured)
- One word at a time, ALL CAPS, white, heavy geometric sans, soft/no thick outline.
- Centred horizontally, about 15% from the top; same place in every shot.
- Instant swap with the voice; no pop or colour highlight visible at 15 fps.

## Look and effects (measured)
- Saturated, flat bright colours: lilac walls, red door, navy rug, green sofa, blue sky.
- Door knock: thin white expanding rings on the door.
- Special ability (baby's "goo gaga"): pink pulsing concentric rings around the head, about 0.6 s.
- Phone buzz: close insert with short white vibration lines and a readable notification.
- Readable prop joke: large sign ("NOBODY HOME!").
- Set-piece: strong dad lifts a car, then boxes rain down.

## Audio (measured on the v5 reference; house ship values in Integration lock)
- Reference: integrated -16 LUFS, loudness range 3 LU (very even, heavily levelled).
  House ship: **-13.5 LUFS, TP -1.5** (channel skills win).
- Almost no silence: something plays from start to end.
- Music, voice and SFX were not separated; keep voice clearly on top.
- Music: soft pad-only code-made loop, --music-db 18 under voice (see lock above).

## SFX and visual cue sheet
Suggested pairings (only the cut whoosh and ability sound come from the third-party guide; none is confirmed from reference video). Use licensed or royalty-free sounds.

| Moment | SFX | Visual |
|---|---|---|
| Hook | impact boom | problem on screen from frame 1, slow push-in |
| Cut | short whoosh, quiet | hard cut |
| Special ability | same boing every time | pulsing colour rings |
| Key word | pop or click | instant caption swap |
| Hit, slap, fall | slap, bonk, thud | shake 6-10 frames |
| Roast | record scratch, then silence | snap close-up, shocked face |
| Awkward pause | crickets | still wide shot |
| Sad or regret | sad trombone or violin | black and white, slow push |
| Set-piece | riser then boom | low view of lifted object |
| Twist | ding or dramatic sting | hard cut to prop insert |
| Ending | short sting | comment prompt over the last shot |

Levels (house ship): final mix **-13.5 LUFS TP -1.5**; SFX peaks about 6-10 dB under
the voice (RMS ≈6 dB under voice RMS, plan gains ×1.6); music soft pad 18 dB under.
(The -16 LUFS / 18-22 dB figures above are the single v5 reference's measurements.)

## Before render
Check: hook in first 2 s, captions readable, same character looks as earlier episodes, ending cuts fast.

## Render
- Final: 1080x1920, 30 fps, H.264, AAC 192k.
- House pipeline on this laptop: master 720x1280 samples16 final → upscale lanczos
  1080x1920 crf18 (native 1080p ≈5h — channel skill §4/§5 wins over the CRF17 line).
- Test render a few frames first; check missing textures.

## Upload
- Title, two-line description, 3-5 hashtags, end question to invite comments.
- Series naming: Pt 2, Pt 3 for hits.
- After 48 hours check retention; note where viewers drop and adjust the next script.

## Verifying against video
From 3-5 reference videos: extract frames, detect cuts with ffmpeg, measure shot length, zooms, captions, transitions and loudness. Ask the user to note sounds with timestamps. Replace the values above with measured ones.
