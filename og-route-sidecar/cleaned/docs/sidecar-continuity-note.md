# Sidecar continuity note (cleaned copies only)

This note lives on the sidecar copies. The shipped game under `game/` is unchanged.

## Live vs leftover endings

| Beat | Live shipped script | Sidecar treatment |
|------|---------------------|-------------------|
| Walk-out | `prologue_walkout_ending` returns after three weeks. Not a death. | Do not treat as a bad end in the anime. |
| Brutal Kaoru pursuit | `prologue_bad_end_kaoru` remains on the dev chapter-pick menu. | Include, labeled leftover/dev. |
| Case 2 alley | `gameover_case2_alley`: kiln alley, ash, clerk's knife, charter burns. | Cleaned `cg-case2-bad-exile.png` now matches this kiln-alley beat. The live CG is still the old walk-away exile. |
| Case 3 injury | Bolt room, bandages, Kaoru does not cross the threshold. | Cleaned CG: gold/maroon Kaoru in the doorway, closed kosode, arm bandage. |
| Case 4 abandon | Archived supper walk-out (`gameover_case4_abandon`). Uses `street_exterior`. | Street plate cleanup feeds this leftover. Include as a bridge if useful. |
| Case 5 refuse (live) | `case5_refusal_estrangement` — honorable parting, permit stands. | Include as the live Case 5 fail-state, labeled live. |
| Case 5 chained / cage | Dev-only leftover (`case5_bad_end_refusal_chained` / `_cage`). | Include, labeled leftover brutal. |
| Case 4.5 kobune | `gameover_case4_5_boat` | Cleaned CGs restore Kaoru's gold/maroon magistrate robes. |

## Case 2 art alignment

The cleaned story copy still uses the shipped narration. The cleaned CG now shows the kiln alley, ash, implied knife, and burning papers with no readable text, so the art matches the script beat. Do not rewrite the shipped game from this sidecar.

## Dedicated location plates

Cleaned `backgrounds.rpy` points `licensed_quarter`, `warehouse_district`, `fabric_shop`, and `dock_raid` at empty plates instead of story CGs. Sprite scenes on those locations no longer inherit CG composition.
