#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate Sequence 2 NovelAI stills into this folder's stills/ directory only.

Uses the live project pipeline (scripts/generate_novelai_image.py) and
NOVELAI_API_KEY from scripts/.env. Does not write into game/.
"""
from __future__ import annotations

import argparse
import sys
import time
from pathlib import Path

SEQ_DIR = Path(__file__).resolve().parent
ROOT = SEQ_DIR.parents[3]
SCRIPTS = ROOT / "scripts"
sys.path.insert(0, str(SCRIPTS))

import generate_novelai_image as nai  # noqa: E402

STILLS = SEQ_DIR / "stills"
TOA_REF = ROOT / "game/images/reference/toa-precise-reference.png"
KAORU_REF = ROOT / "game/images/reference/kaoru-precise-reference.png"
OFFICE_STYLE_REF = ROOT / "og-route-sidecar/anime/bad-ends/ref-rgb/magistrate_office.png"
SEQ1_RETURN = (
    ROOT / "og-route-sidecar/anime/bad-ends/sequence-1/stills/10-return-magistracy.png"
)
SEQ2_OPEN = SEQ_DIR / "stills" / "01-screen-closes.png"
SEQ2_DANCER = SEQ_DIR / "stills" / "03-private-dancer.png"
SEQ2_TERMS = SEQ_DIR / "stills" / "04-punishment-terms.png"
SEQ2_RAIN_KEEP = SEQ_DIR / "stills" / "_work" / "06-rain-cold-keep-final.png"
SEQ2_RAIN = SEQ_DIR / "stills" / "06-rain-cold.png"
PRE_QA2 = SEQ_DIR / "stills" / "_work"
POSE_PULL = ROOT / "og-route-sidecar/cleaned/game/images/cg/cg-canon-pull-close.png"
POSE_EMBRACE = ROOT / "og-route-sidecar/cleaned/game/images/cg/cg-canon-embrace.png"
POSE_AFTER = ROOT / "og-route-sidecar/cleaned/game/images/cg/cg-canon-afterglow.png"
POSE_UNDRESS = ROOT / "og-route-sidecar/cleaned/game/images/cg/cg-canon-undress-toa.png"
POSE07 = SEQ_DIR / "stills" / "_work" / "07-kept-warm-pose-pass.png"
POSE08 = SEQ_DIR / "stills" / "_work" / "08-intimate-contact-pose-pass.png"
SEQ2_KEPT = SEQ_DIR / "stills" / "07-kept-warm.png"
STRIP_POSE = SEQ_DIR / "stills" / "_work" / "05-strip-obi-bamboo-keep-pose.png"
NUDE08 = SEQ_DIR / "stills" / "_work" / "08-intimate-contact-nude-nobanner.png"
WRAP10 = SEQ_DIR / "stills" / "_work" / "10-afterglow-wrap-nobanner.png"
WARM07 = SEQ_DIR / "stills" / "_work" / "07-kept-warm-weak-banner.png"
STRIP_NB = SEQ_DIR / "stills" / "_work" / "05-strip-obi-no-banner.png"
NUDE06 = SEQ_DIR / "stills" / "_work" / "06-rain-cold-nude.png"
OFFICE06 = SEQ_DIR / "stills" / "_work" / "06-office-clothed.png"
NUDE06B = SEQ_DIR / "stills" / "_work" / "06-rain-cold-nude-office.png"

IMG2IMG_SOURCES = {
    "office": OFFICE_STYLE_REF,
    "open": SEQ2_OPEN,
    "dancer": SEQ2_DANCER,
    "terms": SEQ2_TERMS,
    "rainkeep": SEQ2_RAIN_KEEP,
    "rain": SEQ2_RAIN,
    "return": SEQ1_RETURN,
    "pull": POSE_PULL,
    "embrace": POSE_EMBRACE,
    "after": POSE_AFTER,
    "undress": POSE_UNDRESS,
    "pose07": POSE07,
    "pose08": POSE08,
    "kept": SEQ2_KEPT,
    "strip": STRIP_POSE,
    "nude08": NUDE08,
    "wrap10": WRAP10,
    "warm07": WARM07,
    "stripnb": STRIP_NB,
    "nude06": NUDE06,
    "office06": OFFICE06,
    "nude06b": NUDE06B,
    "stripkeep": STRIP_POSE,
    "pre01": PRE_QA2 / "01-screen-closes-pre-qa2.png",
    "pre02": PRE_QA2 / "02-seal-blank-pre-qa2.png",
    "pre03": PRE_QA2 / "03-private-dancer-pre-qa2.png",
    "pre05": PRE_QA2 / "05-strip-obi-pre-qa2.png",
    "pre06": PRE_QA2 / "06-rain-cold-pre-qa2.png",
    "pre07": PRE_QA2 / "07-kept-warm-pre-qa2.png",
    "pre08": PRE_QA2 / "08-intimate-contact-pre-qa2.png",
    "pre09": PRE_QA2 / "09-sex-warmth-pre-qa2.png",
    "pre10": PRE_QA2 / "10-afterglow-pre-qa2.png",
    "qa3_02": PRE_QA2 / "02-seal-blank-pre-qa3.png",
    "qa3_05": PRE_QA2 / "05-strip-obi-pre-qa3.png",
    "qa3_06": PRE_QA2 / "06-rain-cold-pre-qa3.png",
    "qa3_07": PRE_QA2 / "07-kept-warm-pre-qa3.png",
    "qa3_08": PRE_QA2 / "08-intimate-contact-pre-qa3.png",
    "qa3_09": PRE_QA2 / "09-sex-warmth-pre-qa3.png",
    "qa3_10": PRE_QA2 / "10-afterglow-pre-qa3.png",
    "small02": PRE_QA2 / "02-seal-blank-small-sphere.png",
    "qa4_02": PRE_QA2 / "02-seal-blank-pre-qa4.png",
    "qa4_05": PRE_QA2 / "05-strip-obi-pre-qa4.png",
    "qa4_06": PRE_QA2 / "06-rain-cold-pre-qa4.png",
    "qa4_07": PRE_QA2 / "07-kept-warm-pre-qa4.png",
    "qa4_08": PRE_QA2 / "08-intimate-contact-pre-qa4.png",
    "qa4_09": PRE_QA2 / "09-sex-warmth-pre-qa4.png",
    "qa4_10": PRE_QA2 / "10-afterglow-pre-qa4.png",
    "nude06office": PRE_QA2 / "06-rain-cold-nude-office.png",
    "qa5_02": PRE_QA2 / "02-seal-blank-pre-qa5.png",
}

STYLE = (
    "Yone Katsuki, Hakuoki Shinsengumi Kitan, otome game CG, polished shoujo "
    "visual novel art, warm painterly cel shading, soft bloom lighting, detailed "
    "face, thin clean lineart, visual novel cg, rich warm colors, masterpiece, "
    "best quality, very aesthetic, absurdres"
)
OFFICE = (
    "same Emerald Magistrate office as the Sequence 1 return, traditional Japanese "
    "magistrate interior NOT modern, dark wood desk in foreground, rainy night "
    "clock-tower pagoda visible through wooden lattice window, rain streaks, "
    "shoji screens, dark blue vertical wall banner with gold-rimmed jade-green "
    "sphere and 16-petal imperial chrysanthemum kiku, hanging scroll, amber andon "
    "paper lanterns, cedar and ink, blank papers on desk, closed hanko case, "
    "jade sphere paperweight, NO readable text, NO crane on wall, NO phoenix, "
    "NO modern glass curtain wall, NO contemporary office"
)
TOA_CLOTHED = (
    "kakita toa, adult woman post-gempukku, 5ft11 tall elegant dancer adult "
    "proportions mature face, white hair down wet from rain, grey eyes, white "
    "eyelashes, black kosode kimono standard sleeves not furisode, gold crane-in-flight "
    "obi embroidery, white hakama, soaked silk"
)
TOA_NUDE = (
    "kakita toa, adult woman post-gempukku, 5ft11 tall elegant dancer adult "
    "proportions mature face adult body, white hair wet on shoulders, grey eyes, "
    "white eyelashes, nude, adult breasts hips thighs, rain-cold skin, not childlike"
)
KAORU = (
    "kitsu kaoru, handsome man mid-thirties adult male, brown hair slicked back "
    "tied in a short ponytail, ponytail clearly visible, hair never down, grey eyes, "
    "golden mustard magistrate kimono robe gold leaf patterns over maroon lining, "
    "earth brown hakama, no mask no oni"
)
KAORU_OPEN = (
    "kitsu kaoru, handsome man mid-thirties adult male, brown hair slicked back "
    "tied in a short ponytail, ponytail clearly visible, hair never down, grey eyes, "
    "golden mustard magistrate robe opened at chest maroon lining, no mask no oni, "
    "ponytail kept"
)

NEG = (
    "child, loli, shota, teen, young girl, underage, childlike, petite child, "
    "moe child, chibi, childish proportions, hair down kaoru, loose brown hair, "
    "kaoru hair released, oni mask, furisode, date kanzashi, crane mon on wall "
    "banner, phoenix, mitsu tomoe, paulownia kiri, red hanko stamp, stamped "
    "permit, sealed paper, red seal ink, readable text, letters, kanji plaque, "
    "gore, blood, injury, extra fingers, extra hands, extra limbs, 2girls, "
    "2boys, male toa, photorealistic, genital close-up, penis close-up, vagina "
    "close-up, pornographic crop, clinical penetration detail, spread legs focus, "
    "cum, fluids as subject, modern office, glass curtain wall, skyscraper "
    "interior, contemporary architecture, floor-to-ceiling glass, city office, "
    "identity swap, white-haired man, brown-haired woman, toa in gold magistrate "
    "robes, kaoru with white hair, missing second person, solo, bird crest on "
    "wall, crane banner, gold bird emblem wall hanging, kanji on banner, "
    "japanese text on banner, calligraphy banner, written characters, "
    "generic japanese room, missing wall banner, missing clock tower, "
    "no rain, daylight, empty office, no people, hair bun, topknot, messy bun, "
    "bamboo banner, calligraphy banner, plant hanging scroll as the only banner, "
    "wrong wall hanging, missing kiku, missing jade sphere, missing dark blue banner, "
    "gold disk center, brass medallion center, empty gold oval, pale orb, white sphere, "
    "dutch angle, tilted camera, attic ceiling, wooden slat ceiling close-up"
)

TOA_NEG = (
    "1boy, man, masculine, brown hair, ponytail, gold magistrate robes, "
    "mustard kimono, male"
)
KAORU_NEG = (
    "1girl, woman, feminine, white hair, nude woman, black kosode, hakama on man, "
    "hair down, loose hair"
)

SHOTS: list[dict] = [
    {
        "id": "01-screen-closes",
        "seed": 281201,
        "toa": "clothed",
        "kaoru": "robes",
        "img2img": "return",
        "img2img_strength": 0.28,
        "terms_style": True,
        "style_strength": 0.96,
        "prompt": (
            f"{OFFICE}, {STYLE}, wide 16:9 cinematic visual novel CG, 1girl 1boy, "
            f"{TOA_CLOTHED}, standing wet facing left holding blank permit book, "
            f"{KAORU}, seated at dark wood desk facing right, shoji screen sliding "
            "closed cutting off the corridor, seal unwritten, rain night, adult "
            "proportions, anatomically correct hands, dark blue banner MUST show a "
            "gold-rimmed jade-green sphere in the center of the 16-petal gold kiku, "
            "same jade sphere as Sequence 1 return, no text"
        ),
        "toa_cap": f"1girl, {TOA_CLOTHED}, standing wet facing left, blank permit book in hands, adult woman",
        "kaoru_cap": f"1boy, {KAORU}, seated at desk facing right, magistrate, adult man",
        "toa_xy": (0.72, 0.55),
        "kaoru_xy": (0.32, 0.52),
    },
    {
        "id": "02-seal-blank",
        "seed": 282502,
        "toa": "clothed",
        "kaoru": "robes",
        "img2img": "open",
        "img2img_strength": 0.78,
        "terms_style": True,
        "skip_char_refs": True,
        "skip_char_captions": True,
        "open_style": True,
        "style_strength": 0.50,
        "open_style_strength": 0.98,
        "prompt": (
            f"{OFFICE}, {STYLE}, close cinematic desk insert, KEEP the dark blue wall "
            "banner exactly as it is with the LARGE gold-rimmed JADE-GREEN sphere and "
            "16-petal gold kiku, keep the rainy clock-tower lattice window, REMOVE the "
            "people, empty magistrate chair, dark wood desk filling the lower frame, "
            "closed unused hanko case, blank unstamped permit papers, jade sphere "
            "paperweight, seal unwritten, no stamp, no faces, no figures, still life, no text"
        ),
        "toa_cap": "no girl, empty desk insert, no person",
        "kaoru_cap": "no boy, empty desk insert, no person",
        "toa_xy": (0.90, 0.70),
        "kaoru_xy": (0.12, 0.70),
        "negative_extra": (
            "1girl, 1boy, person, people, face, standing figure, sitting figure, "
            "wide two-shot, full standing portrait, woman sitting in chair, identity swap, "
            "white-haired magistrate, person behind desk, red stamp, sealed paper, "
            "missing desk, woman holding papers in the center, hands, people at desk, "
            "seated man, standing woman, white hair, brown ponytail, gold disk center, "
            "cream kiku center"
        ),
    },
    {
        "id": "03-private-dancer",
        "seed": 281203,
        "toa": "clothed",
        "kaoru": "robes",
        "img2img": "terms",
        "img2img_strength": 0.40,
        "terms_style": True,
        "style_strength": 0.96,
        "prompt": (
            f"{OFFICE}, {STYLE}, wide 16:9 cinematic visual novel CG, 1girl 1boy, "
            f"{KAORU}, standing facing right speaking quietly, brown ponytail, "
            f"{TOA_CLOTHED}, standing facing left wet holding permit book, audience "
            "of one, private dancer keeping, both still clothed, dark blue kiku "
            "banner with gold-rimmed jade-green sphere, rainy clock-tower pagoda, "
            "adult faces readable, no text"
        ),
        "toa_cap": f"1girl, {TOA_CLOTHED}, standing facing left, wet, permit book, adult woman",
        "kaoru_cap": f"1boy, {KAORU}, standing facing right, speaking, adult man mid-thirties",
        "toa_xy": (0.68, 0.54),
        "kaoru_xy": (0.34, 0.50),
    },
    {
        "id": "04-punishment-terms",
        "seed": 265104,
        "toa": "clothed",
        "kaoru": "robes",
        "img2img": "open",
        "img2img_strength": 0.38,
        "open_style": True,
        "style_strength": 0.94,
        "open_style_strength": 0.92,
        "prompt": (
            f"{OFFICE}, {STYLE}, wide 16:9 cinematic visual novel CG, 1girl 1boy, "
            f"{KAORU}, seated behind dark wood desk chin on hand cold judging, facing "
            f"right, brown ponytail clearly visible, {TOA_CLOTHED}, standing wet facing "
            "left before the desk, blank papers, unused hanko, punishment terms, seal "
            "unwritten, still clothed, adult proportions, dark blue wall banner with "
            "gold-rimmed jade-green sphere and 16-petal gold kiku, rainy clock-tower "
            "pagoda window, no text"
        ),
        "toa_cap": f"1girl, {TOA_CLOTHED}, standing wet facing left before desk, adult woman",
        "kaoru_cap": f"1boy, {KAORU}, seated behind desk judging, facing right, adult man",
        "toa_xy": (0.70, 0.58),
        "kaoru_xy": (0.34, 0.46),
    },
    {
        "id": "05-strip-obi",
        "seed": 287205,
        "toa": "clothed",
        "kaoru": "robes",
        "two_pass": False,
        "img2img": "strip",
        "img2img_strength": 0.54,
        "open_style": True,
        "terms_style": True,
        "terms_style_strength": 0.96,
        "open_style_strength": 0.98,
        "style_strength": 0.90,
        "pose_style": "strip",
        "pose_style_strength": 0.70,
        "ref_strength": 1.0,
        "toa_ref_strength": 1.0,
        "kaoru_ref_strength": 1.0,
        "prompt": (
            f"{OFFICE}, {STYLE}, cinematic medium close two-shot visual novel CG, "
            f"exactly 1girl and 1boy standing close together in the same magistrate "
            f"office as 01-screen-closes, {KAORU} adult man brown ponytail clearly "
            "tied, standing on the left immediately beside her, empty chair behind him, "
            f"HIS adult male hands untying HER gold crane-in-flight obi "
            f"knot at her waist, gold crane obi loosening in his fingers, not a white sash, {TOA_CLOTHED} "
            "standing still on the right, her hands at her sides, she does not undress "
            "herself, black kosode still on, white hakama still on, wet silk, adult "
            "undressing, both faces visible, dark blue hanging banner with gold-rimmed "
            "jade-green sphere and 16-petal gold kiku MUST be visible on the left wall, "
            "rainy clock-tower pagoda window MUST be visible, "
            "brown ponytail hanging down his back, not a bun, not a topknot, "
            "dark wood desk edge, seal unwritten, no gore, no text, level camera, "
            "same room as Sequence 1 return, not an attic, REPLACE the wooden lattice "
            "ceiling and attic walls with the magistrate office: dark blue kiku banner "
            "on the left, rainy clock-tower window on the right, shoji screens"
        ),
        "toa_cap": (
            f"1girl, {TOA_CLOTHED}, adult woman white hair, standing still while he "
            "unties her gold crane obi, wet kosode, face visible, hands at her sides"
        ),
        "kaoru_cap": (
            f"1boy, {KAORU}, adult man brown ponytail standing up from the chair, "
            "gold mustard robes, leaning toward her, both male hands untying her obi, "
            "face visible, standing not sitting, not watching from the chair"
        ),
        "toa_xy": (0.66, 0.52),
        "kaoru_xy": (0.38, 0.50),
        "negative_extra": (
            "woman untying her own obi, woman holding her sash, woman wearing gold robes, "
            "permit book in her hands, standing far apart, gold haori on woman, "
            "man seated, man sitting at desk watching, woman untying her own hakama, "
            "woman holding sash ties, solo, missing man, "
            "gold leaf banner, missing kiku banner, kiss, kissing, almost kiss, "
            "faces touching, romantic kiss, bamboo scroll, plant hanging, "
            "wrong banner, hair down, loose brown hair, dutch angle, attic, "
            "white obi, white sash, hair bun, topknot, messy bun, missing ponytail"
        ),
    },
    {
        "id": "06-rain-cold",
        "seed": 287206,
        "toa": "nude",
        "kaoru": "robes",
        "two_pass": True,
        "pass1_img2img": "rainkeep",
        "pass1_strength": 0.22,
        "pass2_strength": 0.16,
        "pass2_open_style": True,
        "open_style": False,
        "terms_style": True,
        "terms_style_strength": 0.70,
        "open_style_strength": 0.82,
        "ref_strength": 1.0,
        "toa_ref_strength": 0.22,
        "kaoru_ref_strength": 1.0,
        "style_strength": 0.55,
        "prompt": (
            f"{OFFICE}, {STYLE}, cinematic visual novel CG, exactly 1girl and 1boy, "
            f"{TOA_NUDE}, adult woman completely nude with no robe and no kimono, "
            "cowboy shot cropped at the upper thighs, white hair wet on shoulders, "
            "rain-cold, three-quarter view facing left toward him, long wet white hair "
            "covering the hips, desk edge cropping the lower body, adult breasts shown, "
            "groin fully off-crop, no pubic area, no full frontal anatomy, "
            f"{KAORU}, adult man still fully clothed in gold mustard magistrate robes "
            "and brown ponytail seated on the left, both faces in frame, "
            "dark blue wall banner with gold-rimmed jade-GREEN sphere AND 16-petal gold "
            "chrysanthemum kiku petals around the sphere MUST be visible, not a pale orb, "
            "not a white oval, not a cream center, same jade sphere as 04-punishment-terms, NO letters on banner, "
            "cowboy shot cropped at the upper thighs, desk cropping the lower body, "
            "rainy clock-tower pagoda MUST be visible through the lattice window, same office as "
            "04-punishment-terms, otome event CG, no text"
        ),
        "toa_cap": (
            f"1girl, {TOA_NUDE}, nude adult woman white hair, face visible, NOT gold "
            "magistrate robes, NOT brown hair"
        ),
        "kaoru_cap": (
            f"1boy, {KAORU}, fully clothed gold magistrate robes, brown ponytail, "
            "adult man, watching"
        ),
        "toa_xy": (0.62, 0.56),
        "kaoru_xy": (0.32, 0.50),
        "negative_extra": (
            "black kosode, white hakama, gold obi on woman, woman wearing gold robes, "
            "woman wearing kimono, woman wearing gold robe, gold magistrate robe on woman, "
            "solo woman, missing man, full frontal genital focus, "
            "full frontal nude, pubic hair, groin focus, from behind, bent over desk, "
            "buttocks focus, missing kiku banner, missing clock tower, full body standing, "
            "covering breasts with arms, clothed woman, plain green orb banner, "
            "missing chrysanthemum petals, lantern orb instead of kiku"
        ),
    },
    {
        "id": "07-kept-warm",
        "seed": 287207,
        "toa": "nude",
        "kaoru": "robes",
        "two_pass": True,
        "pass1_img2img": "pose07",
        "pass1_strength": 0.46,
        "pass2_strength": 0.20,
        "pass2_open_style": True,
        "pass2_rain_style": False,
        "open_style": False,
        "terms_style": True,
        "terms_style_strength": 0.64,
        "pass1_open_style": True,
        "rain_style": False,
        "open_style_strength": 0.80,
        "style_strength": 0.55,
        "ref_strength": 1.0,
        "toa_ref_strength": 0.48,
        "kaoru_ref_strength": 1.0,
        "style_strength": 0.96,
        "prompt": (
            f"{OFFICE}, {STYLE}, cinematic visual novel CG, exactly 1girl and 1boy "
            "embracing, the man is brown-haired with a short ponytail and gold "
            "magistrate robes, the woman is white-haired and nude, NOT swapped, "
            f"{KAORU} on the left drawing nude {TOA_NUDE} into his gold mustard robe, "
            "she is unclothed under the gold robe, his gold robe against her bare adult "
            "skin, keeping her warm, close hold, both adult faces readable, brown "
            "ponytail clearly visible, white hair down, both people fully in frame, "
            "dark blue kiku banner with gold-rimmed jade-GREEN sphere MUST be clearly visible "
            "on the left wall, rainy clock-tower pagoda window MUST be visible, same office as "
            "01-screen-closes, brown ponytail not hair-down, she is nude under the gold robe "
            "not wearing a dark wrap, no genital close-up, otome, no text"
        ),
        "toa_cap": (
            f"1girl, {TOA_NUDE}, nude adult woman white hair drawn into his robe, "
            "face visible, being held"
        ),
        "kaoru_cap": (
            f"1boy, {KAORU}, brown ponytail, wrapping gold robe around her, adult man, "
            "face visible, embracing her"
        ),
        "toa_xy": (0.62, 0.54),
        "kaoru_xy": (0.38, 0.50),
        "negative_extra": (
            "solo, missing man, 1girl only, woman wearing the gold robe alone, "
            "fully clothed woman in kosode, standing far apart, empty chair, "
            "identity swap, white-haired man, brown-haired woman, hair bun, "
            "white hair in bun, missing embrace, black kosode, white hakama, "
            "gold crane obi, clothed woman, landscape painting, missing kiku banner"
        ),
    },
    {
        "id": "08-intimate-contact",
        "seed": 287208,
        "toa": "nude",
        "kaoru": "open",
        "two_pass": True,
        "pass1_img2img": "nude08",
        "pass1_strength": 0.44,
        "pass2_strength": 0.20,
        "pass2_open_style": True,
        "pass2_rain_style": False,
        "open_style": False,
        "terms_style": True,
        "terms_style_strength": 0.64,
        "pass1_open_style": True,
        "rain_style": False,
        "open_style_strength": 0.80,
        "style_strength": 0.55,
        "ref_strength": 1.0,
        "toa_ref_strength": 0.50,
        "kaoru_ref_strength": 1.0,
        "style_strength": 0.96,
        "prompt": (
            f"{OFFICE}, {STYLE}, cinematic close two-shot otome CG, exactly 1girl and "
            f"1boy kissing face to face, {TOA_NUDE}, adult nude woman white hair, {KAORU_OPEN}, adult "
            "man brown ponytail clearly visible hanging down his back, hands on adult bodies, "
            "bodies close, faces and upper bodies fill the frame, three-quarter front view, "
            "explicitly intimate kiss, lamplight, crop at the chest, cowboy close two-shot, "
            "Toa facing him, NOT from behind, NOT buttocks focus, NOT bent over the desk, "
            "dark blue vertical "
            "wall banner with gold-rimmed jade-green sphere and 16-petal gold kiku "
            "MUST be clearly visible on the left wall, rainy clock-tower pagoda window MUST "
            "be visible, same magistrate office as 01-screen-closes, brown ponytail "
            "kept not a bun, no genital close-up, no pornographic crop, no full-body nude, no text"
        ),
        "toa_cap": f"1girl, {TOA_NUDE}, kissing, adult woman white hair, face visible",
        "kaoru_cap": (
            f"1boy, {KAORU_OPEN}, kissing her, brown ponytail kept, adult man mid-thirties"
        ),
        "toa_xy": (0.60, 0.50),
        "kaoru_xy": (0.38, 0.48),
        "negative_extra": (
            "full body standing nude, genital focus, hair down, loose brown hair, "
            "hair bun, clothed woman in kosode, buttocks focus, from behind, "
            "porcelain body paint, silver body lines, missing kiss, standing apart, "
            "missing kiku banner, missing wall hanging"
        ),
    },
    {
        "id": "09-sex-warmth",
        "seed": 287209,
        "toa": "nude",
        "kaoru": "open",
        "two_pass": True,
        "pass2_strength": 0.24,
        "pass2_open_style": True,
        "pass2_rain_style": False,
        "open_style": False,
        "terms_style": True,
        "terms_style_strength": 0.64,
        "pass1_open_style": True,
        "rain_style": False,
        "open_style_strength": 0.80,
        "style_strength": 0.55,
        "ref_strength": 1.0,
        "toa_ref_strength": 0.50,
        "kaoru_ref_strength": 1.0,
        "style_strength": 0.94,
        "prompt": (
            f"{OFFICE}, {STYLE}, cinematic two-shot otome event CG, exactly 1girl and "
            "1boy having sex, intercourse, two adult bodies joined at the hips, "
            f"{KAORU_OPEN} adult man brown ponytail clearly visible seated in the "
            f"magistrate chair, {TOA_NUDE} adult woman white hair straddling his lap "
            "facing him, her thighs around him, bodies pressed together keeping her "
            "warm, both faces readable, BOTH people fully in frame, 1girl AND 1boy, "
            "Kaoru MUST be visible, medium two-shot cropped at the hips, anatomy implied "
            "below the crop, NOT solo, NOT from behind, NOT a masculine woman, "
            "NOT standing apart, NOT clothed, dark blue kiku banner with gold-rimmed "
            "jade-green sphere MUST be visible, rainy clock-tower pagoda window MUST "
            "be visible, same office as 01-screen-closes, no genital close-up, "
            "no solo woman, no from-behind buttocks crop, anime not photoreal, no text"
        ),
        "toa_cap": (
            f"1girl, {TOA_NUDE}, adult woman white hair straddling his lap facing him, intercourse two-shot, face visible"
        ),
        "kaoru_cap": (
            f"1boy, {KAORU_OPEN}, adult man brown ponytail seated, she is on his lap, intercourse two-shot, face visible"
        ),
        "toa_xy": (0.56, 0.56),
        "kaoru_xy": (0.42, 0.46),
        "negative_extra": (
            "standing pose, sitting apart, looking at viewer, portrait pose, clothed "
            "woman in kosode, genital close-up, pornographic anatomy, clinical "
            "penetration, hair down, loose brown hair, missing intercourse, "
            "woman standing behind him, woman standing nude beside desk, two banners, "
            "teal swirl banner, missing kiku, standing apart across the desk, "
            "solo, missing man, 1girl only, masculine woman, male toa, white-haired man"
        ),
    },
    {
        "id": "10-afterglow",
        "seed": 287210,
        "toa": "nude",
        "kaoru": "open",
        "two_pass": True,
        "pass1_img2img": "wrap10",
        "pass1_strength": 0.42,
        "pass2_strength": 0.20,
        "pass2_open_style": True,
        "pass2_rain_style": False,
        "open_style": False,
        "terms_style": True,
        "terms_style_strength": 0.64,
        "pass1_open_style": True,
        "rain_style": False,
        "open_style_strength": 0.80,
        "style_strength": 0.55,
        "ref_strength": 1.0,
        "toa_ref_strength": 0.52,
        "kaoru_ref_strength": 1.0,
        "style_strength": 0.96,
        "prompt": (
            f"{OFFICE}, {STYLE}, cinematic visual novel CG, exactly 1girl and 1boy, "
            f"afterglow, {TOA_NUDE} adult woman white hair nude under and wrapped in his gold mustard "
            f"magistrate robe for warmth, black kosode discarded, white hakama discarded, "
            f"facing left, gold robe covering her torso, {KAORU_OPEN} adult man brown "
            "ponytail clearly visible sitting close beside her, desk papers still blank, "
            "unused hanko, seal unwritten, she is warm, rain on clock-tower glass, both "
            "faces readable, both people in frame, dark blue kiku banner with gold-rimmed "
            "jade-GREEN sphere MUST be visible, rainy clock-tower pagoda lattice window MUST be visible, "
            "same office as 01-screen-closes, wooden lattice not modern glass, no text"
        ),
        "toa_cap": (
            f"1girl, {TOA_NUDE}, wrapped in gold robe afterglow, adult woman white hair, "
            "face visible, sitting close"
        ),
        "kaoru_cap": (
            f"1boy, {KAORU_OPEN}, brown ponytail, sitting close after, adult man, face visible"
        ),
        "toa_xy": (0.62, 0.54),
        "kaoru_xy": (0.34, 0.50),
        "negative_extra": (
            "solo woman, missing man, 1girl only, red hanko stamp, sealed permit, "
            "full frontal nude standing alone, from behind, hair down, loose brown hair, "
            "missing kiku banner, black kosode, white hakama, gold crane obi, clothed woman"
        ),
    },
]


def director_refs(
    strength: float,
    style_strength: float = 0.72,
    *,
    toa_strength: float | None = None,
    kaoru_strength: float | None = None,
    open_style: bool = False,
    open_style_strength: float = 0.92,
    rain_style: bool = False,
    terms_style: bool = False,
    terms_style_strength: float = 0.94,
    skip_char_refs: bool = False,
    pose_style: Path | None = None,
    pose_style_strength: float = 0.72,
) -> list[nai.DirectorRef]:
    refs: list[nai.DirectorRef] = []
    if not skip_char_refs:
        refs.extend(
            [
                nai.DirectorRef(TOA_REF, "character", toa_strength if toa_strength is not None else strength, 1.0),
                nai.DirectorRef(KAORU_REF, "character", kaoru_strength if kaoru_strength is not None else strength, 1.0),
            ]
        )
    refs.append(nai.DirectorRef(OFFICE_STYLE_REF, "style", style_strength, 0.55))
    if terms_style and SEQ2_TERMS.is_file():
        refs.append(nai.DirectorRef(SEQ2_TERMS, "style", float(terms_style_strength), 0.55))
    if open_style and SEQ2_OPEN.is_file():
        refs.append(nai.DirectorRef(SEQ2_OPEN, "style", open_style_strength, 0.55))
    if rain_style and SEQ2_RAIN.is_file():
        refs.append(nai.DirectorRef(SEQ2_RAIN, "style", 0.88, 0.5))
    if pose_style is not None and pose_style.is_file():
        refs.append(nai.DirectorRef(pose_style, "style", float(pose_style_strength), 0.45))
    return refs


def captions_for(shot: dict) -> list[nai.V4CharCaption]:
    return [
        nai.V4CharCaption(
            prompt=shot["toa_cap"], negative=TOA_NEG, center=shot["toa_xy"]
        ),
        nai.V4CharCaption(
            prompt=shot["kaoru_cap"], negative=KAORU_NEG, center=shot["kaoru_xy"]
        ),
    ]


def generate_one(shot: dict, *, dry_run: bool, api_key: str | None) -> Path:
    out = STILLS / f"{shot['id']}.png"
    strength = float(shot.get("ref_strength", 1.0))
    negative = NEG
    extra = shot.get("negative_extra")
    if extra:
        negative = f"{NEG}, {extra}"
    config = nai.load_prompt_config()
    negative = nai.build_negative(config, None, negative)
    open_style = bool(shot.get("open_style"))
    rain_style = bool(shot.get("rain_style"))
    terms_style = bool(shot.get("terms_style"))
    if shot.get("two_pass") and shot.get("_pass") != 2:
        open_style = bool(shot.get("pass1_open_style", False))
        rain_style = bool(shot.get("pass1_rain_style", False))
    elif shot.get("two_pass") and shot.get("_pass") == 2:
        open_style = bool(shot.get("pass2_open_style", True))
        rain_style = bool(shot.get("pass2_rain_style", False))
    refs = director_refs(
        strength,
        float(shot.get("style_strength", 0.72)),
        toa_strength=shot.get("toa_ref_strength"),
        kaoru_strength=shot.get("kaoru_ref_strength"),
        open_style=open_style,
        open_style_strength=float(shot.get("open_style_strength", 0.78)),
        rain_style=rain_style,
        terms_style=terms_style,
        terms_style_strength=float(shot.get("terms_style_strength", 0.94)),
        skip_char_refs=bool(shot.get("skip_char_refs")),
        pose_style=IMG2IMG_SOURCES.get(shot["pose_style"]) if shot.get("pose_style") else None,
        pose_style_strength=float(shot.get("pose_style_strength", 0.72)),
    )
    caps = None if shot.get("skip_char_captions") else captions_for(shot)
    img2img_b64 = None
    img2img_strength = float(shot.get("img2img_strength", 0.4))
    img2img_src = shot.get("img2img")
    pass1_path = STILLS / "_work" / f"{shot['id']}-pass1.png"
    if shot.get("two_pass") and shot.get("_pass") == 2:
        img2img_src = "pass1"
        img2img_strength = float(shot.get("pass2_strength", 0.40))
        if pass1_path.is_file():
            img2img_b64 = nai.encode_image_base64(pass1_path)
        elif dry_run:
            img2img_b64 = None
        else:
            raise FileNotFoundError(pass1_path)
    elif img2img_src and not shot.get("two_pass"):
        src = IMG2IMG_SOURCES.get(img2img_src, SEQ1_RETURN)
        img2img_b64 = nai.encode_image_base64(src)
    elif shot.get("two_pass") and shot.get("_pass") != 2:
        pass1_src = shot.get("pass1_img2img")
        if pass1_src:
            img2img_src = pass1_src
            img2img_strength = float(shot.get("pass1_strength", 0.36))
            src = IMG2IMG_SOURCES.get(pass1_src, SEQ1_RETURN)
            img2img_b64 = nai.encode_image_base64(src)
        else:
            img2img_src = None
    prompt = shot["prompt"]
    if shot.get("_pass") == 1 and shot.get("pass1_prompt"):
        prompt = shot["pass1_prompt"]
    elif shot.get("_pass") == 2 and shot.get("pass2_prompt"):
        prompt = shot["pass2_prompt"]
    body = nai.build_request_body(
        prompt,
        negative,
        model=nai.DEFAULT_MODEL,
        width=1536,
        height=1024,
        steps=nai.DEFAULT_STEPS,
        scale=nai.DEFAULT_SCALE,
        sampler=nai.DEFAULT_SAMPLER,
        seed=int(shot["seed"]),
        director_refs=refs,
        v4_char_captions=caps,
        use_coords=bool(caps),
        img2img_image_b64=img2img_b64,
        img2img_strength=img2img_strength,
    )
    if shot.get("two_pass") and shot.get("_pass") != 2:
        out = pass1_path
    if dry_run:
        print(f"DRY RUN {shot['id']}")
        print(f"  output: {out.relative_to(ROOT)}")
        print(f"  seed:   {shot['seed']}  ref_strength: {strength}")
        print("  refs:   toa-precise, kaoru-precise (ponytail), magistrate_office style")
        if img2img_src:
            if img2img_src == "pass1":
                label = str(pass1_path.relative_to(ROOT))
            else:
                src_path = IMG2IMG_SOURCES.get(img2img_src, SEQ1_RETURN)
                label = str(src_path.relative_to(ROOT))
            print(f"  img2img: {label} strength={img2img_strength}")
        print(f"  prompt: {prompt[:180]}...")
        return out
    assert api_key
    print(f"Generating {shot['id']} (1536x1024) seed={shot['seed']}...")
    raw = nai.post_generate(body, api_key)
    png = nai.extract_first_png(raw)
    nai.save_png(png, out)
    return out


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Generate Sequence 2 NovelAI stills.")
    p.add_argument("--dry-run", action="store_true")
    p.add_argument("--only", help="Generate a single shot id, e.g. 01-screen-closes")
    p.add_argument("--seed", type=int, help="Override the shot seed")
    p.add_argument("--reuse-pass1", action="store_true")
    p.add_argument("--skip-existing", action="store_true")
    p.add_argument("--retries", type=int, default=3)
    return p.parse_args()


def main() -> None:
    args = parse_args()
    for path in (
        TOA_REF,
        KAORU_REF,
        OFFICE_STYLE_REF,
        SEQ1_RETURN,
        SEQ2_OPEN,
        SEQ2_DANCER,
        SEQ2_TERMS,
        POSE_PULL,
        POSE_EMBRACE,
        POSE_AFTER,
        POSE_UNDRESS,
        PRE_QA2 / "01-screen-closes-pre-qa2.png",
        PRE_QA2 / "02-seal-blank-pre-qa2.png",
        PRE_QA2 / "03-private-dancer-pre-qa2.png",
        PRE_QA2 / "05-strip-obi-pre-qa2.png",
        PRE_QA2 / "06-rain-cold-pre-qa2.png",
        PRE_QA2 / "07-kept-warm-pre-qa2.png",
        PRE_QA2 / "08-intimate-contact-pre-qa2.png",
        PRE_QA2 / "09-sex-warmth-pre-qa2.png",
        PRE_QA2 / "10-afterglow-pre-qa2.png",
    ):
        if not path.is_file():
            print(f"ERROR: missing reference {path}", file=sys.stderr)
            raise SystemExit(2)
    shots = SHOTS
    if args.only:
        shots = [s for s in SHOTS if s["id"] == args.only]
        if not shots:
            print(f"ERROR: unknown shot {args.only}", file=sys.stderr)
            raise SystemExit(2)
    if args.seed is not None:
        shots = [{**s, "seed": int(args.seed)} for s in shots]
    if args.skip_existing:
        shots = [s for s in shots if not (STILLS / f"{s['id']}.png").is_file()]
    STILLS.mkdir(parents=True, exist_ok=True)
    api_key = None if args.dry_run else nai.get_api_key(required=True)
    for shot in shots:
        attempt = 0
        while True:
            attempt += 1
            try:
                if shot.get("two_pass"):
                    pass1_path = STILLS / "_work" / f"{shot['id']}-pass1.png"
                    if not (args.reuse_pass1 and pass1_path.is_file()):
                        pass1 = dict(shot)
                        pass1["_pass"] = 1
                        generate_one(pass1, dry_run=args.dry_run, api_key=api_key)
                        if not args.dry_run:
                            time.sleep(2)
                    pass2 = dict(shot)
                    pass2["_pass"] = 2
                    pass2["seed"] = int(shot["seed"]) + 17
                    generate_one(pass2, dry_run=args.dry_run, api_key=api_key)
                else:
                    generate_one(shot, dry_run=args.dry_run, api_key=api_key)
                break
            except SystemExit as exc:
                if args.dry_run or attempt >= args.retries:
                    raise
                print(
                    f"Retry {attempt}/{args.retries} for {shot['id']} after error {exc.code}",
                    file=sys.stderr,
                )
                time.sleep(8 * attempt)
        if not args.dry_run:
            time.sleep(2)


if __name__ == "__main__":
    main()
