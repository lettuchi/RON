# Sidecar regen log

All replacements live under `og-route-sidecar/cleaned/`. Rollback copies are in `og-route-sidecar/source/` and in `versions/sidecar-clean-2026-12-26/` beside the cleaned assets.

Date: 2026-12-26

## Backgrounds

| File | Change |
|------|--------|
| `game/images/bg/magistrate_office.png` | Jade-sphere kiku banner; readable kanji removed |
| `game/images/bg/street_exterior.png` | Readable Japanese signage removed |
| `game/images/bg/licensed_quarter.png` | New dedicated empty plate |
| `game/images/bg/warehouse_district.png` | New dedicated empty kiln-alley plate |
| `game/images/bg/fabric_shop.png` | New dedicated empty bolt-room plate |
| `game/images/bg/dock_raid.png` | New dedicated empty dock plate |
| `game/images/backgrounds.rpy` | Aliases now point at the dedicated plates |

## Bad-end CGs

| File | Change |
|------|--------|
| `game/images/cg/cg-case2-bad-exile.png` | Kiln-alley knife/ash beat; no readable text |
| `game/images/cg/cg-case3-bad-injury.png` | Gold/maroon Kaoru in doorway; closed kosode; arm bandage |
| `game/images/cg/cg-badend-kaoru-corridor.png` | Phoenix wall banner removed |
| `game/images/cg/cg-case5-bad-chained.png` | Kaoru gold/maroon; no generic back crest |
| `game/images/cg/cg-case4_5-boat-bad-end.png` | Kaoru gold/maroon magistrate robes |
| `game/images/cg/cg-case4_5-bad-boat-injury.png` | Kaoru gold/maroon magistrate robes |
| `game/images/cg/cg-badend-kaoru-office.png` | Jade-sphere kiku banner restored |
| `game/images/cg/cg-badend-kaoru-office-throw.png` | Jade-sphere kiku banner restored |

## Remaining full OG pass

| File | Change |
|------|--------|
| `game/images/sprites/toa/date/toa-date-*.png` (13 expressions) | Autumn maple kanzashi, maple / kiku / bush-clover embroidery, rose-gold obi |
| `game/images/cg/cg-case5-false-exit-office.png` | Gold-rimmed jade-sphere kiku banner restored |
| `game/images/cg/cg-badend-kaoru-office-floor.png` | Jade-sphere kiku banner and gold crane obi restored |
| `game/images/cg/cg-case4-bad-slayn.png` | Spring cherry petals replaced with rainy dock fallen leaves |

Rollback copies remain in `versions/sidecar-clean-2026-12-26/` beside the cleaned assets. Live `game/` files still match `og-route-sidecar/source/`.
