# Editing Style — Roblox Comedy Editing (v6)

One universal skill for fast vertical Shorts/Reels and horizontal long episodes
with blocky Roblox-style comedy characters (Zenost / Revost / Reyon / Zeyon and
family/school/office casts). Replaced the previous multi-skill set on
2026-12-23 at the user's request — the old channel skills remain in git history
(before commit `e948b54`) if ever needed.

## Contents

```
skills/roblox-comedy-editing/
  SKILL.md            v6 skill: Short + Long formats, structures, cuts/camera,
                      captions, look/effects, editing recipes, SFX cue sheet,
                      audio levels, workflow gates, upload + verify method
  scripts/make_sfx.py regenerates the original synthesized SFX pack
                      (usage: python3 scripts/make_sfx.py sfx)
  sfx/*.wav           13 synthesized sounds: whoosh, boom, boing, pop, ding,
                      knock, slap, bonk, buzz, scratch, crickets, riser, sad
  sfx/sfx_demo.mp3    demo playback of the SFX pack (17.9s)
```

Inputs (2026-12-23): `Downloads/roblox-comedy-editing.zip` (SKILL.md +
scripts/ + sfx/), `Downloads/SKILL.md` (identical to the zip's SKILL.md, SHA256
`F6F65431E35591547E4C5339C565E57896D2E85F9D91E0910027CFFE4448B9A6`), and
`Downloads/sfx_demo.mp3`. Use only the user's own characters, stories, sounds
and artwork; the SFX in `sfx/` are original synthesized WAVs (see make_sfx.py).

## Install (OpenCode, Windows)

```powershell
xcopy skills\roblox-comedy-editing %USERPROFILE%\.config\opencode\skills\roblox-comedy-editing\ /E /I
```

Then ask the agent to edit/storyboard/render a blocky-character comedy video —
in English or Banglish, naming any of Zenost / Revost / Reyon / Zeyon.
