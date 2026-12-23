# Editing Style — Zenost / Revost / Reyon / Zeyon Video Skills

AI agent skills for making vertical Roblox-style story Shorts in the
[Town Story engine](https://github.com/zamanrafid/Editing-Style) style, matched to
four YouTube channels — one character universe per channel — plus one universal
editing skill (`roblox-comedy-editing`, v5, added 2026-12-23) that all channel
skills read for episode structure, SFX cues and workflow:

| Say this | Skill | Channel style |
|---|---|---|
| **Zenost** | `skills/zenost-style-video/` | Family comedy, dad/mom twists, hotel/room scenes |
| **Revost** | `skills/revost-style-video/` | CEO / President old-money office comedy |
| **Reyon** | `skills/reyon-style-video/` | Young-adult friendship / hangout comedy |
| **Zeyon** | `skills/zeyon-style-video/` | College student & teacher comedy |
| *(universal)* | `skills/roblox-comedy-editing/` | Structure/timing table, SFX cue sheet, workflow gates, title pattern, upload/QA — read by all four channels |

Just say the name (e.g. *"Revost video banao"*) and the matching skill drives the whole
edit — script staging, expressions, camera angles, SFX, twist sound, Blender render,
polish and thumbnail. Universes are never mixed in one video.

## 🎙️ Universal voice lock (2026-12-19)

One exact voice for **all four channels** — `assets/voice-reference/voice-preview.mp3`
(user-supplied `Downloads/voice-preview.mp3`; 7.36s, 32kHz mono MP3, SHA256
`E25D669B55ACE3C9CCCF8CB8113FA11997E484122180CEA682291F870654B4AF`).
Measured: median F0 ≈190.5Hz, mean ≈189.8Hz (p25 150.9 / p75 219.2Hz),
-19.23 LUFS integrated, -2.08 dBTP, LRA 1.8. Closest measured free TTS match:
edge `en-US-RogerNeural` (≈190Hz). This supersedes the old unique-voice-per-channel
lock (Kokoro `am_adam` / Oliver / Eric / Guy / Alex-only-Zenost are retired).
Channels now differ by pacing only:

| Channel | Voice | Speed |
|---|---|---|
| Reyon | universal reference voice (≈190.5Hz) | 1.25 |
| Zenost | universal reference voice (≈190.5Hz) | 1.15 |
| Zeyon | universal reference voice (≈190.5Hz) | 1.1 |
| Revost | universal reference voice (≈190.5Hz) | 1.0 |

## Style targets (measured from reference channels)

| Reference | Cuts/sec | Narration | Loudness |
|---|---|---|---|
| Xenost | 1.6 | ~5 words/s | -13.4 LUFS |
| GreenBroRants | 1.25 | 3.8 words/s | -17.0 LUFS |
| zastey-44 | 2.37 | 4.1 words/s | -16.1 LUFS |
| GorillaDadoffical | 1.58 | 3.0 words/s | -13.4 LUFS |
| Xenost "weakest dad" (vdtc97lbbNI) | 0.74 hard cuts/s (45/60.5s) | 4.73 words/s, F0 ≈200Hz | -13.23 LUFS |

House style: cut every 0.7–2s on the action word, big close-up expressions
(blocky faces: furious / terror / scream / sus / smug), twist boom sound
(sub punch + crack + growl + riser) on reveal words, soft pad-only music bed
-18dB under voice (felt, not heard; the old percussive -12dB bed was flagged
too loud and is retired), -13.5 LUFS master, Blender Eevee final quality
(raytraced GI, DOF auto, motion blur, bloom compositor) → 1080×1920 output.
Thumbnails: huge faces, Montserrat-900 text, yellow keyword, bottom banner question.

## Strike-safe (built into every skill)

- Original renders only — reference channels are style inspiration, never footage/audio
- Original/code-made music only (no copyrighted tracks)
- Thumbnails show real moments from the video (no misleading bait)
- Every video varies script, camera, music and expressions (no reused-content flags)
- Family-friendly: no profanity in captions/titles/thumbnails

## Install

Copy a skill folder into your agent's skills directory, e.g. OpenCode:

```
# Windows (OpenCode)
xcopy skills\revost-style-video %USERPROFILE%\.config\opencode\skills\revost-style-video\ /E /I
```

Then ask the agent for that character's next video.

## Layout

```
assets/
  voice-reference/voice-preview.mp3   universal 4-channel voice reference (locked 2026-12-19)
skills/
  roblox-comedy-editing/SKILL.md universal v5: episode structure (36.6s reference,
                                 scaled), SFX cue sheet, approval-gate workflow,
                                 title pattern, safe zones, upload/QA + verify method
  zenost-style-video/SKILL.md    family universe, all 9 family members (full pipeline + measured data)
  revost-style-video/SKILL.md    CEO/president office universe + town guests
  reyon-style-video/SKILL.md     friends/hangout universe + town guests
  zeyon-style-video/SKILL.md     college/teacher universe + town guests
  town-story-cast/SKILL.md       all 33 general Town Story characters (teacher, mayor,
                                 doctor, classmates, santa...) as guest/supporting cast
```

All 55 engine characters are covered: 22 universe characters across the four
channel skills + 33 general town characters in `town-story-cast`. Both formats
(Shorts 9:16 and Long 16:9) are specified in every skill.

Each skill covers: cast & sets, tone, camera angles, SFX/twist sound,
expression rules (incl. the hop-face and point-verb pitfalls), Blender visual
settings, thumbnail recipe, render pipeline with failure recovery, and
channel-safety rules.
