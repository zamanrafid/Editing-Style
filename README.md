# Editing Style — Zenost / Revost / Reyon / Zeyon Video Skills

AI agent skills for making vertical Roblox-style story Shorts in the
[Town Story engine](https://github.com/) style, matched to four YouTube channels —
one character universe per channel:

| Say this | Skill | Channel style |
|---|---|---|
| **Zenost** | `skills/zenost-style-video/` | Family comedy, dad/mom twists, hotel/room scenes |
| **Revost** | `skills/revost-style-video/` | CEO / President old-money office comedy |
| **Reyon** | `skills/reyon-style-video/` | Young-adult friendship / hangout comedy |
| **Zeyon** | `skills/zeyon-style-video/` | College student & teacher comedy |

Just say the name (e.g. *"Revost video banao"*) and the matching skill drives the whole
edit — script staging, expressions, camera angles, SFX, twist sound, Blender render,
polish and thumbnail. Universes are never mixed in one video.

## Style targets (measured from reference channels)

| Reference | Cuts/sec | Narration | Loudness |
|---|---|---|---|
| Xenost | 1.6 | ~5 words/s | -13.4 LUFS |
| GreenBroRants | 1.25 | 3.8 words/s | -17.0 LUFS |
| zastey-44 | 2.37 | 4.1 words/s | -16.1 LUFS |
| GorillaDadoffical | 1.58 | 3.0 words/s | -13.4 LUFS |

House style: cut every 0.7–2s on the action word, big close-up expressions
(blocky faces: furious / terror / scream / sus / smug), twist boom sound
(sub punch + crack + growl + riser) on reveal words, continuous music bed
-12dB under voice, -13.5 LUFS master, Blender Eevee final quality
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
skills/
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
