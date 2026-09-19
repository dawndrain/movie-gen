# Slate batch 1, REGISTER V2 (director's notes 2026-08-26 night).
# The announcer is the straight man: sincere documentary sentences, real
# facts, no quips. ~One joke per clip, carried by the PICTURE — including
# the new animal-translation SUBTITLE device (deadpan subtitle over an
# animal vocalization). Outcome stays uncertain: a tale-of-the-tape card
# makes the honest case for each side. Music throughout (per-ep score cue).
#
# Clips: 9 kept from outputs/slate1, 2 reshoots (gray_whales restage:
# the pod is NOT hunting and gets rebuked anyway). New stills: 4 tape
# cards + 2 gray_whales start frames. VO in vo2/ (lines all changed).
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import spec as _s
import slate_spec as _v1

MOTION, PHYSICS, NEG = _s.MOTION, _s.PHYSICS, _s.NEG
CAST = _s.CAST          # deep announcer (trailer_bass_2)
NOSPEAK = _v1.NOSPEAK
TITLE_STYLE = _s.TITLE_STYLE

VO_DIR = "vo2"          # fresh VO tree — every line changed

EP_BED = _v1.EP_BED
EP_GENRE = _v1.EP_GENRE

# per-episode score cue (music/<name>.m4a), mixed full-length under the VO
MUSIC = {
    "acacia": "acacia_score", "gray_whales": "gray_whales_score",
    "duck_horses": "duck_horses_score", "persistence": "persistence_score",
    "emu": "emu_score",
}

# ---------------------------------------------------------------- frames ----
# New stills only; everything else carries over from boards/<ep>/.
# (name, aspect, prompt, refs) — refs are PATHS relative to who_would_win/.

TAPE_STYLE = (
    "Bold cinematic fight-night stat card, gritty photorealistic composite, "
    "dramatic low-key lighting on a dark brushed-steel background, filling "
    "the entire frame edge to edge — no border, no frame, no mat. The frame "
    "is split down the middle by a thin vertical glowing yellow line. "
    "Across the top, medium distressed yellow block letters read: THE TALE "
    "OF THE TAPE.")

NEW_FRAMES = [
    ("acacia_t1_tape", "16:9",
     f"{TAPE_STYLE} Left half: a huge bull African elephant in dramatic "
     "side light, trunk raised, with giant yellow block letters under it "
     "reading 6,000 KG and small clean white letters below reading THE "
     "ELEPHANT. Right half: a lone whistling-thorn acacia tree, its "
     "branches crawling with a dense sheet of tiny ants glinting in the "
     "light, with giant yellow block letters under it reading 100,000 "
     "ANTS and small clean white letters below reading THE TREE. No other "
     "text anywhere.", ["boards/acacia/t0_title.png"]),
    ("gray_whales_t1_tape", "16:9",
     f"{TAPE_STYLE} Left half: three orcas with tall black dorsal fins "
     "cutting through dark water in formation, with giant yellow block "
     "letters under them reading 18 TONNES and small clean white letters "
     "below reading THE POD. Right half: a huge barnacle-crusted gray "
     "whale mother with her small calf tucked against her side, with "
     "giant yellow block letters under them reading 40 TONNES and small "
     "clean white letters below reading THE MOTHER. No other text "
     "anywhere.", ["boards/gray_whales/t0_title.png"]),
    ("duck_horses_t1_tape", "16:9",
     f"{TAPE_STYLE} Left half: a dense galloping herd of tiny horses each "
     "the size of a duck, manes streaming, with giant yellow block "
     "letters under them reading 100 x 4 KG and small clean white letters "
     "below reading THE HERD. Right half: one colossal mallard duck the "
     "size of a draft horse, glaring, with giant yellow block letters "
     "under it reading 1 x 250 KG and small clean white letters below "
     "reading THE DUCK. No other text anywhere.",
     ["boards/duck_horses/t0_title.png"]),
    ("persistence_t1_tape", "16:9",
     f"{TAPE_STYLE} Left half: a magnificent kudu antelope with tall "
     "spiral horns caught mid-leap at full stretch, with giant yellow "
     "block letters under it reading 70 KM/H and small clean white "
     "letters below reading THE KUDU. Right half: a lone human jogger in "
     "silhouette against savanna heat-shimmer, mid-stride, unhurried, "
     "with giant yellow block letters under him reading 11 KM/H and "
     "small clean white letters below reading THE MAN. No other text "
     "anywhere.", ["boards/persistence/t0_title.png"]),
    # restaged gray_whales start frames (identity from the v1 boards)
    ("gray_whales_b1_transit", "16:9",
     f"{_s.STYLE_IMG} Open ocean, surface level. In the middle distance "
     "three orcas with tall black dorsal fins swim steadily LEFT to "
     "RIGHT in single file, level and relaxed, clearly in transit, none "
     "of them turned toward the camera. In the near foreground a huge "
     "barnacle-crusted gray whale mother surfaces in a defensive roll, "
     "her small calf pressed against her side, her eye fixed on the "
     "passing pod. Spray hangs in the air. Exactly three orcas, one "
     "gray whale, one calf.",
     ["boards/gray_whales/b1_hunt.png"]),
    ("gray_whales_b3_flee", "16:9",
     f"{_s.STYLE_IMG} Open ocean, surface level. Three orcas porpoise "
     "away from the camera at speed through clean blue water, spray "
     "trailing; the nearest orca is caught mid spy-hop, head and white "
     "chin patch clear of the water, turned back to look toward the "
     "camera. Behind them on the horizon hangs a wide brown-green stain "
     "on the sea. Exactly three orcas, no other animals.",
     ["boards/gray_whales/b1_hunt.png", "boards/gray_whales/b2_ring.png"]),
]

# ----------------------------------------------------------------- clips ----
# Only the two reshoots; the other nine carry over from outputs/slate1.

CLIPS = [
    ("gray_whales_b1_transit", 8,
     f"{MOTION} {PHYSICS} Three orcas swim steadily across frame in "
     "single file, level and unhurried, clearly traveling somewhere else "
     "and never turning toward the whales; in the foreground the huge "
     "barnacle-crusted gray whale mother explodes into a defensive roll, "
     "lifting her small calf half out of the water onto her back, spray "
     "flying, holding her body between the calf and the passing pod. The "
     f"camera does not move. {NOSPEAK} {NEG}", []),
    ("gray_whales_b3_flee", 8,
     f"{MOTION} {PHYSICS} Three orcas porpoise at full speed toward and "
     "past the camera in bursts of spray, fleeing the wide murky stain "
     "on the water far behind them; the nearest orca rises high, hangs "
     "for a moment turning its head to look back toward the distant "
     "stain, then crashes down and races on past the camera. Actions "
     f"complete quickly. {NOSPEAK} {NEG}", []),
]

# -------------------------------------------------------------- assembly ----

EPISODES = {
    "acacia": ["acacia_t0_title", "acacia_t1_tape", "acacia_b1_bite",
               "acacia_b2_hot", "acacia_b3_water", "acacia_z_winner"],
    "gray_whales": ["gray_whales_t0_title", "gray_whales_t1_tape",
                    "gray_whales_b1_transit", "gray_whales_b2_ring",
                    "gray_whales_b3_flee", "gray_whales_z_winner"],
    "duck_horses": ["duck_horses_t0_title", "duck_horses_t1_tape",
                    "duck_horses_b1_tiny", "duck_horses_b2_bigduck",
                    "duck_horses_z_winner"],
    "persistence": ["persistence_t0_title", "persistence_t1_tape",
                    "persistence_b1_horror1", "persistence_b2_horror2",
                    "persistence_z_winner"],
    "emu": ["emu_t0_title", "emu_b1_grass", "emu_b2_stats", "emu_b3_clever",
            "emu_z_winner"],
}
ORDER = [s for ep in EPISODES.values() for s in ep]

STILLS = {
    "acacia_t0_title": 3.0, "acacia_t1_tape": 5.0, "acacia_z_winner": 4.0,
    "gray_whales_t0_title": 3.0, "gray_whales_t1_tape": 5.0,
    "gray_whales_z_winner": 4.0,
    "duck_horses_t0_title": 3.0, "duck_horses_t1_tape": 5.0,
    "duck_horses_z_winner": 4.0,
    "persistence_t0_title": 3.5, "persistence_t1_tape": 5.0,
    "persistence_z_winner": 4.0,
    "emu_t0_title": 3.0, "emu_b2_stats": 6.0, "emu_z_winner": 4.5,
}
KB_LOCK = []

# ------------------------------------------------------------------ lines ----
# Register v2: straight man, real facts, complete sentences, verdicts not
# punchlines. Never telegraph the winner before the turn.

LINES = {
 "acacia_t0_title": [("ann", "WHO. WOULD. WIN.")],
 "acacia_t1_tape": [("ann", "Six tonnes of African elephant. One acacia "
                            "tree — and the hundred thousand ants that "
                            "live inside it.")],
 "acacia_b1_bite": [("ann", "He can strip this tree in an afternoon. The "
                            "colony has perhaps eight seconds to change "
                            "his mind.")],
 "acacia_b2_hot": [("ann", "That is the most sensitive skin in the "
                           "animal kingdom.")],
 "acacia_b3_water": [("ann", "He will drink for an hour. He will not "
                             "come back.")],
 "acacia_z_winner": [("ann", "The acacia stands — as it has, against "
                             "elephants, for a million years.")],

 "gray_whales_t0_title": [("ann", "WHO. WOULD. WIN.")],
 "gray_whales_t1_tape": [("ann", "The orca: apex predator of every ocean "
                                 "on Earth. The gray whale: forty tonnes "
                                 "of mother. The whalers had another name "
                                 "for her... the devil fish.")],
 "gray_whales_b1_transit": [("ann", "The pod is not hunting. It does not "
                                    "matter. To a mother, an orca is "
                                    "never not hunting.")],
 "gray_whales_b2_ring": [("ann", "Her answer is chemical. And "
                                 "comprehensive.")],
 "gray_whales_b3_flee": [],   # the orcas get this one (subtitle)
 "gray_whales_z_winner": [("ann", "Ten thousand miles a year, twenty "
                                  "years running. She has never lost a "
                                  "calf.")],

 "duck_horses_t0_title": [("ann", "WHO. WOULD. WIN.")],
 "duck_horses_t1_tape": [("ann", "A hundred horses the size of ducks. One "
                                 "duck the size of a horse. He has agreed "
                                 "to fight both.")],
 "duck_horses_b1_tiny": [("ann", "The herd is intact, and committed. Each "
                                 "hoof lands with the force of a firm "
                                 "handshake.")],
 "duck_horses_b2_bigduck": [("ann", "The duck is a different proposition. "
                                    "Drakes fear nothing, remember "
                                    "everything — and are, technically, "
                                    "dinosaurs.")],
 "duck_horses_z_winner": [("ann", "The man clears the fence at a personal "
                                  "best. The decision is unanimous.")],

 "persistence_t0_title": [("ann", "WHO. WOULD. WIN. The persistence "
                                  "hunt.")],
 "persistence_t1_tape": [("ann", "The kudu: sixty miles an hour. The man: "
                                 "eleven. But a kudu cannot sweat — and a "
                                 "man does almost nothing else.")],
 "persistence_b1_horror1": [("ann", "Two hours in. The kudu has sprinted "
                                    "eleven times. The man has not "
                                    "sprinted once. He is still "
                                    "coming.")],
 "persistence_b2_horror2": [("ann", "The kudu's heart: two hundred beats "
                                    "a minute. The man's: one hundred and "
                                    "ten. He has stopped for water.")],
 "persistence_z_winner": [("ann", "Nothing on the savanna outruns him. "
                                  "Nothing yet has outlasted him.")],

 "emu_t0_title": [("ann", "WHO. WOULD. WIN. The rematch.")],
 "emu_b1_grass": [("ann", "November, 1932. The Australian Army marches "
                          "on the emus. This is a true story.")],
 "emu_b2_stats": [("ann", "Six weeks. Nine thousand eight hundred rounds "
                          "fired: nine hundred and eighty-six emus down — "
                          "ten rounds a bird — and not one acre of wheat "
                          "recovered.")],
 "emu_b3_clever": [("ann", "Their commander compared them to tanks.")],
 "emu_z_winner": [("ann", "The guns went home in December. The emus "
                          "remain, to this day, undefeated on home "
                          "soil.")],
}

# per-shot VO start override (default make_film VO_IN) — lets a gag land
# before the announcer speaks
VO_AT = {"acacia_b2_hot": 3.6}

# ------------------------------------------------- animal translation ----
# The new device: a deadpan subtitle over an animal vocalization.
# shot -> [(text, start_sec, end_sec)] burned in assembler-side (this is
# NOT model text; the on-screen-text law is about generated frames).
SUBS = {
    "acacia_b2_hot": [("Hot. Hot. HOT.", 0.8, 3.1)],
    "gray_whales_b3_flee": [("Come on. This again.", 2.0, 4.6)],
    "emu_b3_clever": [("The scones. All of them.", 3.5, 5.8)],
}

# ---------------------------------------------------------------- mixing ----
# carry over the v1 foley QC verdicts for kept clips
MUTE_CLIPS = set(_v1.MUTE_CLIPS)
SFX = {
    "acacia_b1_bite": [("elephant_leaves", 1.5)],
    "acacia_b2_hot": [("elephant_trumpet", 0.7)],
    "duck_horses_b2_bigduck": [("duck_honk", 0.6), ("duck_honk", 4.5)],
    "emu_b1_grass": [("emu_drum", 2.0)],
    "emu_b3_clever": [("emu_drum", 3.4)],
    "gray_whales_b3_flee": [("orca_whistle", 1.8)],
}

AUDITION_LINE = _s.AUDITION_LINE
