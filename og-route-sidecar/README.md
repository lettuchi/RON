# OG Route Sidecar

Working copies of the Ryoko Owari OG/canon route. The live game under `game/` is the source of truth and is not modified by this sidecar.

## Layout

- `source/` — byte-for-byte copies of OG story scripts, image defs, backgrounds, sprites, canon CGs, OP stills, references, continuity docs, and bad-end BGM
- `cleaned/` — copies used for consistency fixes; `source/` remains the rollback
- `audit/` — visual and story consistency report
- `anime/bad-ends/` — conglomerated bad-endings treatment, shot list, and storyboard stills

## Rules

- Do not promote sidecar files back into `game/` unless explicitly requested.
- Modern AU and Couture AU art are excluded.
- Anime work this pass stops at storyboard, shot list, and cleaned stills. No video render until the cut is approved.
