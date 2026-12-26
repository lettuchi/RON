# OG route visual and story consistency audit

**Date:** 2026-12-26  
**Scope:** Sidecar copies of the OG/canon route only (`og-route-sidecar/source/`). Live `game/` was not modified.  
**Method:** Visual inspection of every copied background, work sprite, date sprite, bad-end/game-over CG, location plate reused as a background, gold-standard office/date CGs, and the live vs leftover ending scripts.  
**Gold standards:** `cg-first-scene-permit-desk.png`, `cg-case2-festival-kiss.png`, `toa-neutral.png`, `kaoru-smirk.png`, `toa-date-precise-reference.png`.

Legend: **PASS** matches canon locks. **WARN** usable but drifted. **FAIL** must be cleaned on `cleaned/` copies. **Bad-end** marks assets that feed a game-over, leftover brutal ending, or the conglomerated anime.

---

## Canon locks

| Lock | Rule |
|------|------|
| Toa work | Black kosode (standard sleeves, not furisode), gold crane-in-flight obi, white hakama, white hair, grey eyes, white lashes |
| Toa Case 3.5 date | Black autumn furisode, bush clover / kiku / maple embroidery, rose-gold obi, maple kanzashi. Spring cherry / sakura / wisteria is a fail |
| Kaoru | Mid-thirties, brown ponytail, gold/mustard over maroon magistrate robes, grey eyes, no mask |
| Magistrate office | Dark wood desk, rainy clock-tower window, dark blue banner with gold-rimmed jade sphere and 16-petal kiku. Never crane or phoenix on the wall |
| Hearing hall | Empty plate for sprites. Imperial kiku is acceptable here |
| Rain city | Wet stone, lanterns, no readable signage |

---

## Executive summary

| Track | PASS | WARN | FAIL | Bad-end relevant |
|-------|-----:|-----:|-----:|------------------|
| Backgrounds (7) | 4 | 1 | 2 | office banner, street signage |
| CG-as-background aliases (4) | 0 | 4 | 0 | licensed quarter, kiln alley, fabric shop, docks |
| Work sprites (Toa 10, Kaoru 20) | 30 | 0 | 0 | used in sprite bad-end beats |
| Date sprites (13) | 0 | 0 | 13 | not bad-end, full OG pass |
| Bad-end / game-over CGs | 12 | 8 | 8 | all |
| Office / hearing CGs sampled | 8 | 3 | 0 | office crest drift on leftover pursuit |
| Date CGs sampled | 4 | 0 | 0 | autumn lock holds on CGs |

**Highest-priority FAILs (bad-end path):**

1. `bg/magistrate_office.png` — gold crane/phoenix banner  
2. `bg/street_exterior.png` — readable Japanese banners  
3. `cg-case2-bad-exile.png` — walk-away street with readable text; script is kiln-alley knife  
4. `cg-case3-bad-injury.png` — Kaoru in dark robes; Toa kosode slipped  
5. `cg-badend-kaoru-corridor.png` — phoenix wall banner  
6. `cg-case5-bad-chained.png` — generic back crest on Kaoru  
7. `cg-case4_5-boat-bad-end.png` and `cg-case4_5-bad-boat-injury.png` — Kaoru in dark robes  
8. Four locations reuse story CGs as backgrounds

---

## 1. Backgrounds

| File | Verdict | Bad-end | Notes |
|------|---------|---------|-------|
| `bg/magistrate_office.png` | **FAIL** | yes | Dark wood desk and rainy clock tower are right. Left wall banner is a gold crane/phoenix on navy, plus a small circular crane crest on the desk front. Office CGs use jade-sphere kiku. Sprite scenes in the office therefore mismatch the CGs. Readable kanji on the hanging scroll and transom. |
| `bg/street_exterior.png` | **FAIL** | yes | Wet stone, lanterns, canal, bridge: good rain-city plate. Shop banners and lanterns carry readable Japanese (`南`, `龍`, `兼`, `西堂`, `大`, `正`). Case 4 abandon and several rain walks use this plate. |
| `bg/corridor.png` | **PASS** | yes | Empty rainy corridor, lanterns, no crests, no readable text. Used as `magistrate_hall` alias. |
| `bg/hearing_hall.png` | **PASS** | yes | Empty plate for sprites. Imperial 16-petal kiku on striped banners is allowed here. |
| `bg/lacquered_plum_interior.png` | **PASS** | no | Okami desk, ledgers, rainy canal window. Dedicated interior; not a CG alias. |
| `bg/bg_main_menu_nights.png` | **WARN** | no | Menu plate. Not a story location. Left as-is unless a later menu pass is requested. |
| `bg/bg_main_menu_nights_old.png` | **WARN** | no | Unused older menu plate. |

### CG-as-background aliases (`backgrounds.rpy`)

| Alias | Current plate | Verdict | Bad-end | Notes |
|-------|---------------|---------|---------|-------|
| `licensed_quarter` | `cg-case1-licensed-quarter.png` | **WARN** | yes | Establishing CG is visually strong (red lanterns, canal, crow gable) but is a story CG, not an empty sprite plate. Needs a dedicated empty BG. |
| `warehouse_district` | `cg-case2-warehouse-ash.png` | **WARN** | yes | Kiln, ash, rain. Usable as mood, but it is a CG with a crane-mon cloth in the ash. Case 2 bad end happens here. Needs a dedicated empty kiln-alley plate. |
| `fabric_shop` | `cg-case3-fabric-shop.png` | **WARN** | yes | Bolt room with hanging tags. Case 3 injury happens here. Needs a dedicated empty plate. |
| `dock_raid` | `cg-case4-gritty-establishing.png` | **WARN** | yes | Dock, rain, green water. Case 4 slaying happens here. Needs a dedicated empty plate. |

---

## 2. Sprites

### Toa work (`sprites/toa/toa-*.png`, 10 expressions)

**PASS.** Sampled `toa-neutral.png` against the lock: white hair, grey eyes, white lashes, black kosode with standard sleeves, gold crane-in-flight obi, white hakama. Remaining expressions share the same costume sheet.

### Kaoru (`sprites/kaoru/kaoru-*.png`, 20 expressions)

**PASS.** Sampled `kaoru-smirk.png`: mid-thirties, brown ponytail, gold/mustard over maroon, grey eyes, no mask.

### Toa date (`sprites/toa/date/toa-date-*.png`, 13 expressions)

**FAIL — all 13.** Visually confirmed: `neutral`, `happy`, `sad`, `angry`, `worried`, `flustered`. Remaining seven (`soft`, `bashful`, `twitterpated`, `thinking`, `determined`, `surprised`, `embarrassed`) share the same sprite set and the same spring kanzashi.

| Issue | Detail |
|-------|--------|
| Kanzashi | Pink sakura / cherry cluster. Canon is red maple (`toa-date-precise-reference.png`). |
| Embroidery | Pink cherry blossoms and purple wisteria. Canon is bush clover, kiku, and maple. |
| Obi | Dusty rose / mauve. Canon is rose-gold. |
| Hair | Sprites wear an updo; CGs and the autumn turnaround also use an updo, so hair is acceptable if the kanzashi and embroidery lock. |

Date CGs (`kaiseki-duo`, and the 2026-06-11 autumn pass) already wear maple. Sprite scenes on the Case 3.5 date therefore mismatch the CGs.

---

## 3. Bad-end and game-over CGs

Tone lock for cleanup: implied tragedy, fade-to-black, no new explicit art. Leads are adults.

| File | Verdict | Bad-end | Story beat | Notes |
|------|---------|---------|------------|-------|
| `cg-gameover-rain-alone.png` | **PASS** | yes | Prologue rain | Wet canal, lantern, Toa in work costume. No readable text. |
| `cg-gameover-rain-flee.png` | **WARN** | yes | Prologue rain | Costume PASS. Lantern/noren carry circular crests; keep unreadable. |
| `cg-gameover-rain-run.png` | **WARN** | yes | Prologue rain | Same rain-city family as flee. |
| `cg-prologue-wrong-door.png` | **PASS** | yes | Arrival / wrong door | Work costume PASS. Corridor lanterns. |
| `cg-badend-brothel-crying.png` | **PASS** | yes | Prologue brothel | Work costume, rain alley, implied tragedy. |
| `cg-badend-brothel-tears.png` | **WARN** | yes | Prologue brothel | Same family; spot-check costume on cleanup. |
| `cg-badend-brothel-permit.png` | **WARN** | yes | Prologue brothel | Permit prop; keep text unreadable. |
| `cg-badend-brothel-ronin.png` | **WARN** | yes | Prologue brothel | Crowd beat. |
| `cg-badend-brothel-grasp.png` | **PASS** | yes | Prologue brothel | Work costume, gold crane obi, rain, implied grasp. Hands readable. |
| `cg-badend-brothel-cart.png` | **WARN** | yes | Prologue brothel | Cart beat. |
| `cg-badend-kaoru-gate.png` | **WARN** | yes | Leftover Kaoru pursuit | Dev leftover. |
| `cg-badend-kaoru-wrist.png` | **PASS** | yes | Leftover Kaoru pursuit | Close-up; gold robe and black sleeve match. |
| `cg-badend-kaoru-corridor.png` | **FAIL** | yes | Leftover Kaoru pursuit | Costumes PASS. Left wall hanging is a gold phoenix. Corridor plate itself has no banner; this CG invented one. |
| `cg-badend-kaoru-stamp.png` | **WARN** | yes | Leftover Kaoru pursuit | Office stamp beat; check crest if banner is visible. |
| `cg-badend-kaoru-office.png` | **WARN** | yes | Leftover Kaoru pursuit | Banner is gold floral/sunburst on blue, not jade-sphere kiku. Costumes PASS. |
| `cg-badend-kaoru-office-throw.png` | **WARN** | yes | Leftover Kaoru pursuit | Banner is gold sunburst, not jade-sphere kiku. Costumes PASS. |
| `cg-badend-kaoru-office-floor.png` | **WARN** | yes | Leftover Kaoru pursuit | Office floor beat; check crest. |
| `cg-badend-kaoru-shoji.png` | **WARN** | yes | Leftover Kaoru pursuit | Shoji beat. |
| `cg-case1-bad-canal.png` | **WARN** | yes | Case 1 canal | Toa in water, work costume. Obi reads gold, crane slightly muddy. Hull has a circular crest. Implied drowning, no gore. |
| `cg-case1-bad-punishment-desk.png` | **PASS** | yes | Case 1 punishment | Jade-sphere kiku banner, gold/maroon Kaoru, rainy clock tower. |
| `cg-case1-bad-punishment-floor.png` | **WARN** | yes | Case 1 punishment | Office family; confirm kiku on cleanup. |
| `cg-case1-bad-punishment-hands.png` | **WARN** | yes | Case 1 punishment | Close-up. |
| `cg-case1-bad-punishment-shoji.png` | **WARN** | yes | Case 1 punishment | Shoji beat. |
| `cg-case2-bad-exile.png` | **FAIL** | yes | Case 2 alley | Script: kiln alley, ash, clerk's knife, charter burns. Art: Toa walking away on a wet street, readable vertical sign `両国御番所`, paper with `追放`. Costume PASS. |
| `cg-case3-bad-injury.png` | **FAIL** | yes | Case 3 injury | Script: bolt-room accident, bandages, Kaoru's shadow in the doorway. Art: Kaoru in dark navy robes with a circular crest; Toa's kosode slipped off the shoulder. Hakama missing. |
| `cg-case4-bad-slayn.png` | **WARN** | yes | Case 4 dock | Work costume, rain dock, sheathed blade, cherry petals (Case 4 season is later; petals are a mild WARN). No gore. |
| `cg-case4_5-boat-bad-end.png` | **FAIL** | yes | Case 4.5 kobune | Toa injured in boat, costume mostly PASS. Kaoru from behind in dark robes, not gold/maroon. |
| `cg-case4_5-bad-boat-injury.png` | **FAIL** | yes | Case 4.5 kobune | Same injury family. Distant Kaoru silhouette in dark coat. |
| `cg-case5-bad-chained.png` | **FAIL** | yes | Leftover Case 5 chained | Toa work costume PASS. Kaoru from behind wears a generic floral/kiku back crest instead of magistrate gold. Okami silhouette PASS. Implied chains, no gore. |
| `cg-case5-bad-quarter-cage.png` | **WARN** | yes | Leftover Case 5 cage | Toa work costume, torn sleeve implied. Kaoru only as dark hakama hem. Holding-cell plate PASS. Thumb ink implied. |

---

## 4. Office, hearing, and date CGs (sampled)

| File | Verdict | Notes |
|------|---------|-------|
| `cg-first-scene-permit-desk.png` | **PASS** | Gold standard. Jade-sphere kiku, rainy clock tower, both costumes. |
| `cg-first-scene-office-dance.png` | **PASS** | Jade-sphere kiku, costumes PASS. |
| `cg-canon-afterglow.png` | **PASS** | Jade-sphere kiku. |
| `cg-canon-proposition.png` | **PASS** | Jade-sphere kiku. |
| `cg-case1-bad-punishment-desk.png` | **PASS** | Jade-sphere kiku. |
| `cg-case1-romance-sponsorship.png` | **PASS** | Jade-sphere kiku after 2026-06-11 crest polish. |
| `cg-case5-false-exit-office.png` | **WARN** | Used on live Case 5 estrangement. Banner is gold sunburst kiku without the jade sphere. Costumes PASS. Dawn, not rain. |
| `cg-case5-hearing-hall.png` | **PASS** | Imperial kiku on the dais banner is allowed in the hearing hall. Costumes PASS. |
| `cg-case3_5-date-kaiseki-duo.png` | **PASS** | Autumn maple kanzashi, maple embroidery, rose-gold obi. |
| `cg-case2-festival-kiss.png` | **PASS** | Duo gold standard. |
| `op-festival.png` | **PASS** | Festival duo gold standard. |
| `style-painterly-reference.png` | **PASS** | Painterly rain-city mood. No readable text. |

Office crest drift still shows up on leftover Kaoru-pursuit CGs (`badend-kaoru-office`, `office-throw`) and on `case5-false-exit-office`. The live office sprite plate is the worse mismatch because every office sprite scene inherits the crane banner.

---

## 5. Story copies vs art vs live game

Sidecar story copies stay aligned with the shipped scripts. Continuity notes for the cleaned copies:

| Beat | Live script | Art | Sidecar note |
|------|-------------|-----|--------------|
| Walk-out | `prologue_walkout_ending` now returns after three weeks (`jump prologue_case1_hook`). Not a death. | Corridor / office sprites | Do not treat walk-out as a bad end in the anime. |
| Brutal Kaoru pursuit | `prologue_bad_end_kaoru` remains, reachable from the dev chapter-pick menu. | Full `badend_kaoru_*` set | Include in the conglomerate, labeled leftover/dev. |
| Case 2 alley | `gameover_case2_alley`: kiln alley, ash, clerk's knife, charter burns. | `cg-case2-bad-exile.png` is a walk-away exile | Cleaned CG must match the kiln-alley beat. Cleaned story copy may add a one-line art note; do not rewrite the shipped game. |
| Case 3 injury | Bolt room, bandages, Kaoru does not cross the threshold. | Dark-robe Kaoru, slipped kosode | Cleaned CG: gold/maroon Kaoru in the doorway, Toa kosode closed, bandage on the arm. |
| Case 4 abandon | Archived supper walk-out (`gameover_case4_abandon`). Uses `street_exterior`. | No dedicated CG | Street plate cleanup feeds this leftover. |
| Case 5 refuse (live) | `case5_refusal_estrangement` — honorable parting, permit stands. | `hearing_hall` sprites + `case5_false_exit_office` | Include as the live Case 5 fail-state, labeled live. |
| Case 5 chained / cage | Dev-only leftover (`case5_bad_end_refusal_chained` / `_cage`). | `cg-case5-bad-chained.png`, `cg-case5-bad-quarter-cage.png` | Include, labeled leftover brutal. |
| Case 4.5 kobune | `gameover_case4_5_boat` | Two injury CGs, Kaoru in dark robes | Clean Kaoru costume. |

---

## 6. Cleanup queue (cleaned copies only)

### Priority 1 — bad-end CGs

1. `cg-case2-bad-exile.png` — kiln alley, ash, implied knife, no readable text  
2. `cg-case3-bad-injury.png` — gold/maroon Kaoru in doorway, closed kosode, bandage  
3. `cg-badend-kaoru-corridor.png` — remove phoenix banner  
4. `cg-case5-bad-chained.png` — Kaoru gold/maroon, no generic back crest  
5. `cg-case4_5-boat-bad-end.png` and `cg-case4_5-bad-boat-injury.png` — Kaoru gold/maroon  
6. Office pursuit CGs with sunburst drift: `cg-badend-kaoru-office.png`, `cg-badend-kaoru-office-throw.png`

### Priority 2 — shared plates those scenes inherit

1. `bg/magistrate_office.png` — jade-sphere kiku banner, no readable text  
2. `bg/street_exterior.png` — wet stone, lanterns, no readable signage  
3. Dedicated empty plates: `licensed_quarter`, `warehouse_district` / kiln alley, `fabric_shop`, `dock_raid`  
4. Point cleaned `backgrounds.rpy` at the dedicated plates

### Priority 3 — remaining OG FAILs

1. All 13 `toa-date-*.png` sprites to autumn maple / rose-gold  
2. Remaining office crest drift (`cg-case5-false-exit-office.png` and any leftover sunburst banners)  
3. Costume WARNs on canal / dock / kobune CGs if the cleaned pass still has time

### Story copies

Align cleaned Case 2 game-over art note with the kiln-alley CG. Record live vs leftover endings in the sidecar continuity note. Do not rewrite the shipped game.

---

## 7. Audio copies available for the anime bed

Copied into `source/game/audio/bgm/` (and duplicated to `cleaned/`):

- `bad_end_rain.mp3`
- `bad_end_brothel.mp3`
- `bad_end_punishment.mp3`
- `bad_ending.mp3`

---

## 8. Out of scope

- Live `game/`, `trailer/`, original docs, original PNGs  
- Modern AU and Couture AU  
- Video render (storyboard and shot list only this round)
