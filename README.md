# Editing Style — Roblox Comedy Editing (v6)

One universal skill for fast vertical Shorts/Reels and horizontal long episodes
with blocky Roblox-style comedy characters (Zenost / Revost / Reyon / Zeyon and
family/school/office casts). Replaced the previous multi-skill set on
2026-12-23 at the user's request — the old channel skills remain in git history
(before commit `e948b54`) if ever needed.

## Contents

```
skills/roblox-comedy-editing/
  SKILL.md            v6 skill (updated 2026-12-23): Short + Long formats,
                      structures, cuts/camera, captions, "match the reference
                      look" checks (colours, set dressing, caption px sizes),
                      editing recipes, motion/face/camera presets, SFX cue
                      sheet, audio levels, workflow gates, upload + verify
  scripts/make_sfx.py regenerates the original synthesized SFX pack
                      (usage: python3 scripts/make_sfx.py sfx)
  scripts/motion.js   WALK/SIT/FACE/CAMERA/shake presets used by the skill
  sfx/*.wav           17 synthesized sounds: whoosh, boom, boing, pop, ding,
                      knock, slap, bonk, buzz, scratch, crickets, riser, sad,
                      step, impact, sparkle, jump
  sfx/sfx_demo.mp3    demo playback from the earlier pack (17.9s, kept)
```

Inputs (2026-12-23): `Downloads/roblox-comedy-editing.zip` (SKILL.md +
scripts/make_sfx.py + scripts/motion.js + 17 sfx WAVs) and
`Downloads/SKILL.md` (identical to the zip's SKILL.md, SHA256
`6CF950E9A673E1D9E58D96ADED66207A457761E007F8B878A263FC52F7E41D4C`).
Verified the same day: `make_sfx.py` regenerates all 17 WAVs byte-identical,
and the sound/preset names in make_sfx.py, motion.js and SKILL.md all match.
Use only the user's own characters, stories, sounds and artwork; the SFX in
`sfx/` are original synthesized WAVs (see make_sfx.py).

## Install (OpenCode, Windows)

```powershell
xcopy skills\roblox-comedy-editing %USERPROFILE%\.config\opencode\skills\roblox-comedy-editing\ /E /I
```

Then ask the agent to edit/storyboard/render a blocky-character comedy video —
in English or Banglish, naming any of Zenost / Revost / Reyon / Zeyon.
