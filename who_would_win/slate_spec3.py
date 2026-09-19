# Slate round 3 (director's notes 2026-08-27) — four of the five episodes.
# duck_horses stays at v2 (no notes). Changes:
#  - acacia: new close-up clip of the ants actually climbing the trunk.
#  - gray_whales: new surface clip of the mother CIRCLING the calf (the
#    real defensive behavior Dawn wanted); "This again" subtitle REMOVED —
#    it belongs to the orca-vs-seals episode as a callback; flee clip cut.
#  - persistence: full horror commitment — new kudu-POV clip, scarier
#    score (persistence_score regenerated).
#  - emu: THE ORIGINAL WAR, not a rematch. New title/stats/winner cards,
#    new rout clip explaining HOW the army lost, new Jurassic-Park-homage
#    kitchen clip with two kids and a whispered Australian line.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import spec as _s
import slate_spec as _v1

MOTION, PHYSICS, NEG = _s.MOTION, _s.PHYSICS, _s.NEG
CAST = _s.CAST
NOSPEAK = _v1.NOSPEAK
TITLE_STYLE = _s.TITLE_STYLE

VO_DIR = "vo3"
# INTRO_CLIP = "round4/www_sting"   # broadcast package OFF (Dawn veto 2026-08-28; re-enable only on her sign-off)
TRIM = {"_sting": (0.3, 3.4)}

EP_BED = _v1.EP_BED
EP_GENRE = _v1.EP_GENRE
MUSIC = {
    "acacia": "acacia_score", "gray_whales": "gray_whales_score",
    "persistence": "persistence_score", "emu": "emu_score",
    "duck_horses": "duck_horses_score",
}

TAPE_STYLE = (
    "Bold cinematic war-documentary stat graphic, gritty photorealistic "
    "composite over sepia battlefield haze, dramatic lighting, filling "
    "the entire frame edge to edge — no border, no frame, no mat.")

# (name, aspect, prompt, refs) — refs are paths relative to who_would_win/
NEW_FRAMES = [
    ("acacia_b1b_climb", "16:9",
     f"{_s.STYLE_IMG} Extreme close-up on the thick gray ridged trunk of "
     "a huge bull elephant where it curls around a whistling-thorn "
     "acacia branch: a dense dark column of tiny black ants streams off "
     "the branch and UP the trunk's wrinkled skin, hundreds of them in "
     "an unbroken line, the leaders already far up toward the trunk "
     "tip. The elephant's eye is a soft-focus shape in the background. "
     "No people.", ["boards/acacia/b1_bite.png"]),
    ("gray_whales_b2_circle", "16:9",
     f"{_s.STYLE_IMG} Open ocean, surface level. A huge barnacle-crusted "
     "gray whale mother is caught mid-turn, her long body curling in a "
     "tight protective circle around her small calf, holding it high at "
     "the surface; her wake forms a visible ring in the water around "
     "them. In the distance beyond the ring, three tall black orca "
     "dorsal fins hold position. One mother, one calf, three orcas.",
     ["boards/gray_whales/b1_hunt.png",
      "frames/gray_whales_b1_transit.png"]),
    ("persistence_b1b_pov", "16:9",
     f"{_s.STYLE_IMG} Shot from a kudu antelope's own point of view, "
     "camera low at antelope head height: out-of-focus dry grass blades "
     "crowd the bottom and edges of the frame; across the open "
     "heat-shimmering savanna, a lone human runner in shorts is "
     "mid-stride, coming this way, level and unhurried, still far off. "
     "Framed like a slasher film — the monster in the middle distance. "
     "One man, no animals visible.", ["boards/persistence/b1_horror1.png"]),
    ("emu_t0_title2", "16:9",
     f"{TITLE_STYLE} The poster is split down the middle by a jagged "
     "yellow lightning bolt. On the left half: a squad of Australian "
     "soldiers in slouch hats around a machine gun mounted on a vintage "
     "truck. On the right half: a tall emu staring directly into the "
     "camera with prehistoric indifference. Giant distressed yellow "
     "block letters across the center read: WHO WOULD WIN? Smaller "
     "clean white letters below read: THE GREAT EMU WAR. No other text "
     "anywhere.", ["boards/emu/t0_title.png"]),
    ("emu_b2_rout", "16:9",
     f"{_s.STYLE_IMG} A golden wheat field: a vintage army truck with a "
     "mounted machine gun bounces over rough ground, one soldier in a "
     "slouch hat swinging the gun, muzzle flash frozen mid-burst; ahead "
     "of the tracer line, a dozen emus sprint away at full stride in "
     "several different directions, dust kicking up harmlessly behind "
     "them, every bird untouched. Motion and chaos.",
     ["boards/emu/b1_grass.png"]),
    ("emu_b3_stats2", "16:9",
     f"{TAPE_STYLE} A dramatic war-documentary tally over sepia wheat "
     "fields: on the LEFT two thirds of the frame, huge glowing stat "
     "rows read ROUNDS FIRED: 9,860 / EMUS: 986 / ARMY WITHDRAWALS: 2, "
     "every digit fully visible and unobstructed; on the far right, "
     "well clear of all text, a proud emu silhouette wearing a "
     "general's cap. Clean legible broadcast typography. No other text "
     "anywhere.", ["boards/emu/b2_stats.png"]),
    ("emu_b4_kitchen", "16:9",
     f"{_s.STYLE_IMG} Interior of a 1930s Australian farmhouse kitchen: "
     "two children — a boy of about ten in suspenders and a girl of "
     "about six with pigtails — crouch hidden behind the heavy wooden "
     "kitchen table, backs pressed against it, the boy's finger raised "
     "to his lips; on the tabletop above them sits a plate of golden "
     "scones. Through the open window behind, an emu's head and long "
     "neck lean slowly into the room, one huge orange eye scanning, "
     "exactly like a raptor casing a kitchen. Two children, one emu.",
     ["boards/emu/b3_clever.png"]),
    ("duck_horses_b0_habitat", "16:9",
     f"{_s.STYLE_IMG} A cozy suburban living room in soft dawn light, "
     "shot like a nature documentary: a herd of a dozen tiny horses, "
     "each the size of a duck, grazes peacefully on the beige carpet "
     "between the sofa and the coffee table; two of them drink from a "
     "steel dog bowl by the wall, and one stands on the sofa armrest; "
     "a golden retriever lies on the sofa watching them with weary "
     "resignation. Tiny horses, one dog, no people.",
     ["boards/duck_horses/b1_tiny.png"]),
    ("emu_z_winner2", "16:9",
     f"{_s.STYLE_IMG} A vast wheat field at sunset: hundreds of emus "
     "stand at ease in loose ranks like a victorious army being "
     "reviewed, while the vintage army truck drives away small and "
     "defeated on the horizon road. Giant distressed yellow block "
     "letters across the bottom read: WINNER: THE EMUS. No other text "
     "anywhere.", ["boards/emu/z_winner.png"]),
]

# ----------------------------------------------------------------- clips ----
KIDSPEAK = (
    "Only the boy speaks, in a whisper, with a thick Australian accent — "
    "no narrator, no voiceover, no other voices; the girl stays silent; "
    "the emu and the room may make natural sounds.")

CLIPS = [
    ("acacia_b1b_climb", 8,
     f"{MOTION} {PHYSICS} Extreme close-up: the dense column of tiny "
     "black ants streams up the elephant's gray ridged trunk in an "
     "unbroken climbing line, hundreds of legs rippling, the column "
     "visibly gaining ground toward the trunk tip; the trunk skin "
     "twitches and shivers under them, and in the soft-focus background "
     "the elephant's eye snaps wide open. The camera does not move. "
     f"{NOSPEAK} {NEG}", []),
    ("gray_whales_b2_circle", 8,
     f"{MOTION} {PHYSICS} The huge barnacle-crusted gray whale mother "
     "swims a continuous tight circle around her small calf, always "
     "turning, keeping the calf lifted at the surface inside the ring "
     "of her wake and her own bulk always between the calf and the "
     "three distant orca dorsal fins, which prowl along the far edge "
     f"without approaching. The camera does not move. {NOSPEAK} {NEG}",
     []),
    ("persistence_b1b_pov", 8,
     f"{MOTION} {PHYSICS} Shot from directly behind the kudu's head, "
     "its tall spiral horns framing the view: the distant human runner "
     "jogs steadily straight toward the camera between the horns, "
     "through the heat shimmer, never changing pace; the kudu's head "
     "jerks nervously left and right, ears flicking back, the horns "
     "swinging across frame, but each time the view settles the runner "
     "is closer. Shot like a slasher film. The camera does not move. "
     f"{NOSPEAK} {NEG}", []),
    ("duck_horses_b0_habitat", 8,
     f"{MOTION} {PHYSICS} Nature-documentary style, locked-off shot: the "
     "herd of tiny duck-sized horses grazes its way slowly across the "
     "living-room carpet, tails swishing; two drink steadily from the "
     "steel dog bowl; the one on the sofa armrest stretches and shakes "
     "its tiny mane; the golden retriever on the sofa lifts its head, "
     "sighs, and lays it back down. The camera does not move. "
     f"{NOSPEAK} {NEG}", []),
    ("emu_b2_rout", 8,
     f"{MOTION} {PHYSICS} The vintage army truck bounces violently over "
     "the rough wheat field as the soldier fires a hammering burst from "
     "the mounted machine gun — dust and wheat chaff kick up in a line "
     "well behind the dozen emus, who scatter at full sprint in "
     "different directions, weaving, completely untouched; the gun then "
     "abruptly stops firing and the soldier slaps its breech in "
     "frustration while far ahead the emu heads rise from the wheat to "
     f"look back. Actions complete quickly. {NOSPEAK} {NEG}", []),
    ("emu_b4_kitchen", 8,
     f"{MOTION} {PHYSICS} The emu's head sweeps slowly through the "
     "kitchen on its long neck, huge orange eye scanning the room like "
     "a raptor; behind the heavy table the two hidden children press "
     "lower, and the boy whispers to his sister in a thick Australian "
     "accent: \"Don't move. It's after the scones.\" The emu's head "
     "stops, tilts, and fixes directly on the plate of scones, and a "
     "deep drumming rumble sounds in its throat. The camera does not "
     f"move. {KIDSPEAK} {NEG}", []),
]

# -------------------------------------------------------------- assembly ----
EPISODES = {
    "acacia": ["acacia_t0_title", "acacia_t1_tape", "acacia_b1_bite",
               "acacia_b1b_climb", "acacia_b2_hot", "acacia_b3_water",
               "acacia_z_winner"],
    "gray_whales": ["gray_whales_t0_title", "gray_whales_t1_tape",
                    "gray_whales_b1_transit", "gray_whales_b2_circle",
                    "gray_whales_b2_ring", "gray_whales_z_winner"],
    "persistence": ["persistence_t0_title", "persistence_t1_tape",
                    "persistence_b1_horror1", "persistence_b1b_pov",
                    "persistence_b2_horror2", "persistence_z_winner"],
    "emu": ["emu_t0_title2", "emu_b1_grass", "emu_b2_rout",
            "emu_b3_stats2", "emu_b4_kitchen", "emu_z_winner2"],
    "duck_horses": ["duck_horses_t0_title", "duck_horses_t1_tape",
                    "duck_horses_b0_habitat", "duck_horses_b1_tiny",
                    "duck_horses_b2_bigduck", "duck_horses_z_winner"],
}
ORDER = [s for ep in EPISODES.values() for s in ep]

STILLS = {
    "acacia_t0_title": 3.0, "acacia_t1_tape": 5.0, "acacia_z_winner": 4.0,
    "gray_whales_t0_title": 3.0, "gray_whales_t1_tape": 5.0,
    "gray_whales_z_winner": 4.0,
    "persistence_t0_title": 3.5, "persistence_t1_tape": 5.0,
    "persistence_z_winner": 4.0,
    "emu_t0_title2": 3.0, "emu_b3_stats2": 6.0, "emu_z_winner2": 4.5,
    "duck_horses_t0_title": 3.0, "duck_horses_t1_tape": 5.0,
    "duck_horses_z_winner": 4.0,
}
KB_LOCK = []

LINES = {
 "acacia_t0_title": [("ann", "WHO. WOULD. WIN.")],
 "acacia_t1_tape": [("ann", "Six tonnes of African elephant. One acacia "
                            "tree — and the hundred thousand ants that "
                            "live inside it.")],
 "acacia_b1_bite": [("ann", "He can strip this tree in an afternoon. The "
                            "colony has perhaps eight seconds to change "
                            "his mind.")],
 "acacia_b1b_climb": [("ann", "They go for the trunk.")],
 "acacia_b2_hot": [("ann", "That is the most sensitive skin in the "
                           "animal kingdom.")],
 "acacia_b3_water": [("ann", "He will drink for an hour. He will not "
                             "come back.")],
 "acacia_z_winner": [("ann", "The acacia stands — as it has, against "
                             "elephants, for a million years.")],

 "_sting": [("ann", "WHO. WOULD. WIN.")],   # unused while package off
 "gray_whales_t0_title": [("ann", "WHO. WOULD. WIN.")],
 "gray_whales_t1_tape": [("ann", "The orca: apex predator of every ocean "
                                 "on Earth. The gray whale: forty tonnes "
                                 "of mother. The whalers had another name "
                                 "for her... the devil fish.")],
 "gray_whales_b1_transit": [("ann", "The pod is not hunting. It does not "
                                    "matter. To a mother, an orca is "
                                    "never not hunting.")],
 "gray_whales_b2_circle": [("ann", "She circles: always turning, always "
                                   "between the calf and the fins.")],
 "gray_whales_b2_ring": [("ann", "Her answer is chemical. And "
                                 "comprehensive.")],
 "gray_whales_z_winner": [("ann", "Ten thousand miles a year, twenty "
                                  "years running. She has never lost a "
                                  "calf.")],

 "persistence_t0_title": [("ann", "WHO. WOULD. WIN. The persistence "
                                  "hunt.")],
 "persistence_t1_tape": [("ann", "The kudu: sixty miles an hour. The man: "
                                 "eleven. But a kudu cannot sweat — and a "
                                 "man does almost nothing else.")],
 "persistence_b1_horror1": [("ann", "Two hours in. The kudu has sprinted "
                                    "eleven times. The man has not "
                                    "sprinted once. He is still "
                                    "coming.")],
 "persistence_b1b_pov": [("ann", "He does not chase. He follows.")],
 "persistence_b2_horror2": [("ann", "The kudu's heart: two hundred beats "
                                    "a minute. The man's: one hundred and "
                                    "ten. He has stopped for water.")],
 "persistence_z_winner": [("ann", "Nothing on the savanna outruns him. "
                                  "Nothing yet has outlasted him.")],

 "duck_horses_t0_title": [("ann", "WHO. WOULD. WIN.")],
 "duck_horses_t1_tape": [("ann", "A hundred horses the size of ducks. One "
                                 "duck the size of a horse. He has agreed "
                                 "to fight both.")],
 "duck_horses_b0_habitat": [("ann", "The duck-sized horse is native to "
                                    "the living rooms of North America, "
                                    "where the herds graze at dawn.")],
 "duck_horses_b1_tiny": [("ann", "The herd is intact, and committed. Each "
                                 "hoof lands with the force of a firm "
                                 "handshake.")],
 "duck_horses_b2_bigduck": [("ann", "The duck is a different proposition. "
                                    "Drakes fear nothing, remember "
                                    "everything — and are, technically, "
                                    "dinosaurs.")],
 "duck_horses_z_winner": [("ann", "The man clears the fence at a personal "
                                  "best. The decision is unanimous.")],

 "emu_t0_title2": [("ann", "WHO. WOULD. WIN. The Great Emu War.")],
 "emu_b1_grass": [("ann", "November, 1932. Two machine guns. Ten "
                          "thousand rounds. Twenty thousand emus. This "
                          "is a true story.")],
 "emu_b2_rout": [("ann", "The emus scatter into packs at fifty "
                         "kilometres an hour. The truck cannot aim. The "
                         "gun has jammed.")],
 "emu_b3_stats2": [("ann", "Six weeks. Nine thousand eight hundred "
                           "rounds — against flightless birds the size "
                           "of a door — for one emu in ten. The Army "
                           "withdraws. Twice.")],
 "emu_b4_kitchen": [],   # the children and the emu have this one
 "emu_z_winner2": [("ann", "The guns went home in December. The emus "
                           "remain, to this day, undefeated on home "
                           "soil.")],
}

VO_AT = {"acacia_b2_hot": 3.6, "persistence_b1b_pov": 3.2}

SUBS = {
    "acacia_b2_hot": [("Hot. Hot. HOT.", 0.8, 3.1)],
    "emu_b4_kitchen": [("The scones. All of them.", 5.4, 7.8)],
}

MUTE_CLIPS = set(_v1.MUTE_CLIPS)
SFX = {
    "_sting": [("whoosh_hit", 0.05)],
    "acacia_b1_bite": [("elephant_leaves", 1.5)],
    "acacia_b2_hot": [("elephant_trumpet", 0.7)],
    "emu_b1_grass": [("emu_drum", 2.0)],
    "duck_horses_b2_bigduck": [("duck_honk", 0.6), ("duck_honk", 4.5)],
}

AUDITION_LINE = _s.AUDITION_LINE
