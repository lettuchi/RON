# Full visual audit — main canon route

**Date:** 2026-06-11  
**Method:** Five parallel audit tracks + fix passes (GenerateImage / promote).  
**Scope:** Canon L5R route CGs, backgrounds, pre-choice map, romance/badends/case1.5 sample, OP/ED sample.

---

## Executive summary

| Track | Result | Fixes applied this pass |
|-------|--------|------------------------|
| Case 3.5 autumn outfit | 11 wired CGs regenned | lesson, gossip, sake-cup, reassurance, walk-duo, candle, lashes, almost-hands, kaoru-hand-cup; + prior kaiseki/arrival/watch/silk |
| Office kiku crest | 16 office scenes reviewed | afterglow, pull-close, proposition, office-dance, three-days promoted |
| Hand QA (high-risk) | 10 PASS / 6 WARN / 7 FAIL | Queue documented; lesson/watch-dancers regenned |
| Scene–script match | 4 FAIL areas | Documented; canal-body + hearing-hall bg highest priority |
| Romance / badends / 1.5 / OP/ED | 36 PASS / 8 WARN | Sponsorship + office-throw crest flagged |

**Backups:** `game/images/cg/versions/full-visual-audit-2026-06-11/`

---

## 1. Case 3.5 autumn (23 PNGs)

**Gold standard:** `toa-date-precise-reference.png`, `kaiseki-duo`, `silk-fabric`

### Promoted this pass (11)
`sake-cup`, `candle-flame`, `lesson`, `gossip`, `reassurance` (+ `reassurance-duo` sync), `walk-duo`, `toa-lashes`, `almost-hands`, `kaoru-hand-cup`

### Already PASS (4)
`kaiseki-duo`, `silk-fabric`, `arrival`, `watch-dancers`

### Remaining FAIL / partial
| File | Status |
|------|--------|
| `dance.png` | **Synced** to `watch-dancers` |

### Autumn env — DONE 2026-06-11
`tatami-lanterns` — maple/kiku runner, cushions, scroll; no sakura

### Gallery autumn pass — DONE 2026-06-11
`gossip-shadow`, `duo-table`, `toa-watching` — GenerateImage autumn regen; spring backups in `case3_5-gallery-autumn/`

### N/A establishing — DONE 2026-06-11
`inn-exterior` — sparse Teardrop Island side channel, autumn maple (was dense canal quarter)

---

## 2. Office Emerald Magistrate crest

**Gold standard:** `cg-first-scene-permit-desk.png` — dark blue banner, unified jade-sphere + 16-petal kiku

### PASS (after this pass)
permit-desk, chair-tension, office-dance, proposition, embrace, signing, afterglow, pull-close, three-days, formality menu, punishment desk, **sponsorship**, **office-throw**, **dawn-desk-duo** (banner removed — private chamber)

---

## 3. Hand QA (26 high-risk MediaPipe warns)

| Verdict | Count |
|---------|------:|
| PASS | 10 |
| WARN | 6 |
| FAIL | 7 |
| SKIP | 3 |

**Regen queue — DONE 2026-06-11:** `badend_brothel_grasp`, `badend_kaoru_wrist`, `case1_romance_office_touch`, `gameover_case1_punishment_shoji`, `epilogue_romance_kotatsu_intimate` (+ optional: `office_dance`, `case2_festival_kiss`, `case3_5_date_reassurance`)

**Note:** `case3_5_date_inn_collar_hands` fixed in prior pass.

---

## 4. Scene–script matching

### FAIL — resolved 2026-06-11
- ~~**`cg-case1-canal-body.png`**~~ — morning regen promoted
- ~~**`bg hearing_hall`**~~ — empty plate promoted
- ~~**`case1_canal_menu` / `case1_kaoru_probe_menu`**~~ — inherit canal-body fix

### WARN — resolved 2026-06-11
- ~~Case 3.5 `inn-exterior`~~ — sparse island regen
- ~~`guest_house_room`~~ — `lacquered_plum_interior.png` okami desk + ledgers regen

### WARN (open)
- `case1_registry_menu` location jump; `case1_ledger_menu` prop-only during standoff
- `case1_companion_accept_menu` reuses permit-desk art

---

## 5. Romance / festival / badends / case 1.5 / OP / ED

**Priority regen — DONE 2026-06-11:** sponsorship crest, office-throw crest, brothel-crying mon, festival-hill back mon, chamber-corridor outfit.

**OP/ED — DONE 2026-06-11:** `op-title-backdrop` palette aligned to OP suite (amber lanterns, teal night).

---

## 6. Pre-choice map (15 menus)

**Coverage:** 15/15 wired — **PASS**  
**Narrative:** 12 PASS · 1 WARN · 2 FAIL (canal menus)

---

## 7. Remaining P0 fix queue

1. ~~`cg-case1-canal-body.png` — morning palette, face-visible pallet, minimal cast~~ **DONE 2026-06-11**
2. ~~Empty `bg hearing_hall` plate for sprite scenes~~ **DONE** → `game/images/bg/hearing_hall.png`; CG `case5_hearing_hall` unchanged for hearing beats
3. ~~`cg-case3_5-date-inn-collar-hands.png` — autumn + correct Kaoru (brown ponytail)~~ **DONE 2026-06-11**
4. ~~Gallery autumn pass: `gossip-shadow`, `duo-table`, `toa-watching`~~ **DONE 2026-06-11**
5. ~~Hand regen batch (6–8 files)~~ **DONE 2026-06-11**
6. ~~Crest polish: sponsorship, office-throw, dawn-desk-duo~~ **DONE 2026-06-11**
7. ~~`tatami-lanterns` autumn env~~ **DONE 2026-06-11**

### Lower-priority — DONE 2026-06-11
8. ~~`inn-exterior` sparse Teardrop Island~~
9. ~~`guest_house_room` / `lacquered_plum_interior.png` okami desk~~
10. ~~`brothel-crying` crane obi mon~~
11. ~~`festival-hill` Kaoru back mon removed~~
12. ~~`chamber-corridor` standard outfit~~
13. ~~`op-title-backdrop` palette~~

**Backups:** `game/images/cg/versions/full-visual-audit-2026-06-11/remaining-fixes-2026-06-11/` and `lower-priority-fixes-2026-06-11/`

---

## 8. In-engine check

**Spot-check previews:** `assets/comparison/fit-cg-spot-check-2026-06-11/` — 26 renders at 1280×720 (`--guides` overlays textbox + letterbox edges). Manifest: `manifest.json`.

**Compositor:** `scripts/spot_check_fit_cg.py` — matches Ren'Py `fit_cg` / `fit_screen` math from `game/ui_layout.rpy`.

**Face QA tool:** `scripts/check_cg_faces.py` — MediaPipe Face Landmarker; flags source-edge proximity and optional `fit_cg` letterbox risk at 1280×720 contain. **Advisory on anime CGs** — many painterly faces score `zero_faces_expected`; trust visual spot-check for duo shots.

### Spot-check summary (2026-07-14)

| Verdict | Count |
|---------|------:|
| PASS | 23 |
| WARN | 3 |
| FAIL | 0 |

**Regen for framing:** none — WARN items are intentional composition (crime-scene victim at textbox edge, hand-prop close-ups).

### fit_cg contain — audit-regen CGs

| PNG | Verdict | Notes |
|-----|---------|-------|
| `cg-case1-canal-body.png` | WARN | Full frame + pillarbox OK; victim face sits at textbox top — acceptable for canal discovery beat |
| `cg-case3_5-date-gossip-shadow.png` | PASS | Shadow-play focal area above textbox |
| `cg-case3_5-date-duo-table.png` | PASS | Duo faces/hands dialogue-safe |
| `cg-case3_5-date-toa-watching.png` | PASS | Stage + couple framing clear |
| `cg-case3_5-date-tatami-lanterns.png` | PASS | Establishing interior; no faces |
| `cg-case3_5-date-inn-collar-hands.png` | PASS | Collar/hands close-up; subject above textbox |
| `cg-case1-romance-sponsorship.png` | PASS | Desk duo; crest visible |
| `cg-badend-kaoru-office-throw.png` | PASS | Both faces above textbox |
| `cg-case1_5-dawn-desk-duo.png` | PASS | Duo faces well framed |
| `cg-badend-brothel-grasp.png` | WARN | Toa face clear; book/hands below textbox (prop close-up — OK) |
| `cg-badend-kaoru-wrist.png` | PASS | Wrist grip focal above textbox |
| `cg-case1-romance-office-touch.png` | WARN | Visual PASS — faces centered with headroom; face tool flags source top-edge proximity only |
| `cg-case1-bad-punishment-shoji.png` | PASS | Distressed duo above textbox |
| `cg-epilogue-romance-kotatsu-intimate.png` | PASS | Heads/embrace above textbox |
| `cg-first-scene-office-dance.png` | PASS | Fan + both faces clear |
| `cg-case2-festival-kiss.png` | PASS | Kiss duo centered; fireworks readable |
| `cg-case3_5-date-reassurance.png` | PASS | Forehead-touch duo dialogue-safe |
| `cg-case3_5-date-reassurance-duo.png` | PASS | Synced copy — same framing as reassurance |
| `cg-case3_5-date-kaiseki-duo.png` | PASS | Kaiseki duo faces above textbox |
| `cg-case3_5-date-inn-exterior.png` | PASS | Sparse Teardrop Island exterior |
| `cg-badend-brothel-crying.png` | PASS | Crane obi mon visible; face above textbox |
| `cg-case2-festival-hill.png` | PASS | Back-view hill overlook |
| `cg-case1_5-chamber-corridor.png` | PASS | Corridor tray beat; face centered |

### fit_screen cover — backgrounds / OP (not fit_cg)

| PNG | Verdict | Notes |
|-----|---------|-------|
| `game/images/bg/lacquered_plum_interior.png` (`bg guest_house_room`) | PASS | Cover fills 16:9; okami desk + ledgers centered |
| `game/images/bg/hearing_hall.png` | PASS | Empty hall plate for sprite scenes; dais centered |
| `game/images/op/op-title-backdrop.png` | PASS | OP palette (amber lanterns, teal night); cover OK |

### Face tool runs (2026-07-14)

| Batch | pass | warn | fail |
|-------|-----:|-----:|-----:|
| `--audit-regen --fit-cg` (21 files) | 4 | 17 | 0 |
| `--wired --fit-cg` (94 files) | 23 | 71 | 0 |

Most WARN = `zero_faces_expected` (MediaPipe misses anime faces). Actionable fit_cg flag: `cg-case1-romance-office-touch` source top-edge only — visual spot-check OK.

Reports: `docs/_canon_face_audit.json`, `docs/canon-cg-face-qa-report-2026-06-11.md`, `docs/_canon_face_audit_wired.json`, `docs/canon-cg-face-qa-report-wired-2026-06-11.md`

### Re-run cheatsheet

```bash
# 1280×720 fit_cg previews (audit-regen batch + fit_screen BGs/OP)
python scripts/spot_check_fit_cg.py --audit-regen --fit-screen --guides

# Face QA — audit-regen batch
python scripts/check_cg_faces.py --audit-regen --fit-cg \
  --json-out docs/_canon_face_audit.json \
  --markdown-out docs/canon-cg-face-qa-report-2026-06-11.md

# Face QA — full wired canon
python scripts/check_cg_faces.py --wired --fit-cg \
  --json-out docs/_canon_face_audit_wired.json \
  --markdown-out docs/canon-cg-face-qa-report-wired-2026-06-11.md

# Single CG preview
python scripts/spot_check_fit_cg.py --path game/images/cg/cg-case2-festival-kiss.png --guides
```
