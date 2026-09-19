# Production spec for the first greenlit slate batch (5 episodes).
# Start frames come from boards/<ep>/*.png (built by make_boards). Clips are
# shot with NATIVE FOLEY (generate_audio); title/winner/graphic beats are
# assembler Ken Burns stills. Announcer + sting + foley mixed at assembly.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import spec as _s

MOTION, PHYSICS, NEG = _s.MOTION, _s.PHYSICS, _s.NEG
CAST = _s.CAST  # deep announcer

# no dialogue, but we DO want foley — ban speech/narration, allow animal sound
NOSPEAK = ("No human speech, dialogue, narration, or voiceover of any kind, "
           "and no on-screen text beyond the start image; animals and the "
           "environment may make natural sounds.")

# start frames live in boards/<ep>/; make_batch/make_film resolve them there
BOARDS = Path(__file__).parent / "boards"

# ep -> ambience bed name (stills only; foley carries the clips)
EP_BED = {"acacia": "savanna", "gray_whales": "ocean",
          "duck_horses": "park", "persistence": "savanna", "emu": "wheat"}
# ep -> Seedance foley genre
EP_GENRE = {"acacia": "comedy", "gray_whales": "epic", "duck_horses": "comedy",
            "persistence": "horror", "emu": "action"}

# (name, dur, prompt, refs) — refs empty; identity carried by the start frame
CLIPS = [
 # ---- ELEPHANT vs. THE TREE (AND ITS ANTS) ----
 ("acacia_b1_bite", 8,
  f"{MOTION} {PHYSICS} A huge bull elephant curls its trunk around a branch "
  "of a lone whistling-thorn acacia and tears off a big mouthful of leaves, "
  "chewing contentedly; a dense stream of tiny ants pours down the branch "
  f"toward its trunk. The camera does not move. {NOSPEAK} {NEG}", []),
 ("acacia_b2_hot", 8,
  f"{MOTION} {PHYSICS} The huge bull elephant suddenly rears back from the "
  "acacia, eyes going wide, and flails its trunk high in the air, stamping "
  "and stumbling backward in alarm as the ants swarm up its trunk — the "
  "reaction of an animal that just bit a ghost pepper. Dust flies. Actions "
  f"complete quickly. {NOSPEAK} {NEG}", []),
 ("acacia_b3_water", 8,
  f"{MOTION} {PHYSICS} The huge bull elephant stands chest-deep in a muddy "
  "waterhole and sprays trunkful after trunkful of water into its own open "
  "mouth, eyes still wide, gulping frantically to cool the burn; the acacia "
  f"tree stands untouched on the horizon behind. {NOSPEAK} {NEG}", []),

 # ---- ORCAS vs. GRAY WHALES ----
 ("gray_whales_b1_hunt", 8,
  f"{MOTION} {PHYSICS} Three orcas with tall black dorsal fins cut fast "
  "through open ocean toward a huge barnacle-crusted gray whale mother, who "
  "rolls at the surface and lifts her small calf half out of the water onto "
  f"her back, sheltering it. Spray and wake everywhere. {NOSPEAK} {NEG}", []),
 ("gray_whales_b2_ring", 8,
  f"{MOTION} {PHYSICS} Underwater: the gray whale mother and calf spiral "
  "tightly together as an enormous billowing brown-green cloud blooms and "
  "spreads through the blue water; the three orcas veer sharply away and "
  "flee the expanding murk, their white patches vanishing into it. Actions "
  f"complete quickly. {NOSPEAK} {NEG}", []),

 # ---- 100 DUCK-SIZED HORSES vs. 1 HORSE-SIZED DUCK ----
 ("duck_horses_b1_tiny", 8,
  f"{MOTION} {PHYSICS} A man in a rugby shirt stands knee-deep in a flowing "
  "herd of a hundred tiny horses, each the size of a duck, galloping in a "
  "circling river around and over his shoes, manes streaming; he lifts one "
  "tiny rearing horse at arm's length, overwhelmed and delighted. The camera "
  f"does not move. {NOSPEAK} {NEG}", []),
 ("duck_horses_b2_bigduck", 8,
  f"{MOTION} {PHYSICS} A man in a rugby shirt sprints straight toward the "
  "camera in terror, arms pumping, chased across the park lawn by a single "
  "colossal mallard duck the size of a draft horse, its bill open mid-honk, "
  "wings half-spread, gaining on him with each waddling bound. Actions "
  f"complete quickly. {NOSPEAK} {NEG}", []),

 # ---- MAN vs. ANTELOPE (persistence hunt, horror-framed) ----
 ("persistence_b1_horror1", 8,
  f"{MOTION} {PHYSICS} A magnificent kudu antelope pants hard in the shade "
  "of a thorn tree, flanks heaving, and turns its head to look back over its "
  "shoulder; far behind it on the heat-shimmering horizon, a lone human "
  "runner jogs steadily toward it, unhurried and upright. The camera slowly "
  f"holds on the antelope. {NOSPEAK} {NEG}", []),
 ("persistence_b2_horror2", 8,
  f"{MOTION} {PHYSICS} Tight on the kudu antelope's wide rolling eye; then "
  "it bolts a few strides and looks back again — and on the rise behind it "
  "the human runner has simply stopped to calmly drink from a water bottle, "
  "silhouetted against the sun, then keeps coming. The antelope's ears pin "
  f"back. Actions complete quickly. {NOSPEAK} {NEG}", []),

 # ---- THE GREAT EMU WAR: THE REMATCH ----
 ("emu_b1_grass", 8,
  f"{MOTION} {PHYSICS} A squad of Australian soldiers in slouch hats stands "
  "back-to-back around a machine gun on a vintage truck in a chest-high "
  "wheat field, swinging their aim nervously; all around them, one by one, "
  "tall emu heads rise from the wheat on long necks like periscopes and fix "
  f"them with prehistoric stares. {NOSPEAK} {NEG}", []),
 ("emu_b3_clever", 8,
  f"{MOTION} {PHYSICS} Interior farmhouse kitchen, camera on the table: an "
  "emu's head on a long neck leans slowly in through the open window, one "
  "huge orange eye swiveling to fix on a plate of scones on the table, "
  "exactly like a raptor casing a kitchen; it tilts its head. The camera "
  f"does not move. {NOSPEAK} {NEG}", []),
]

# episode -> ordered shot list (stills get Ken Burns; clips shot above)
EPISODES = {
 "acacia": ["acacia_t0_title", "acacia_b1_bite", "acacia_b2_hot",
            "acacia_b3_water", "acacia_z_winner"],
 "gray_whales": ["gray_whales_t0_title", "gray_whales_b1_hunt",
                 "gray_whales_b2_ring", "gray_whales_z_winner"],
 "duck_horses": ["duck_horses_t0_title", "duck_horses_b1_tiny",
                 "duck_horses_b2_bigduck", "duck_horses_z_winner"],
 "persistence": ["persistence_t0_title", "persistence_b1_horror1",
                 "persistence_b2_horror2", "persistence_z_winner"],
 "emu": ["emu_t0_title", "emu_b1_grass", "emu_b2_stats", "emu_b3_clever",
         "emu_z_winner"],
}
ORDER = [s for ep in EPISODES.values() for s in ep]

# stills (title/winner/graphic) with hold seconds; everything else is a clip
STILLS = {
 "acacia_t0_title": 3.0, "acacia_z_winner": 4.0,
 "gray_whales_t0_title": 3.0, "gray_whales_z_winner": 4.0,
 "duck_horses_t0_title": 3.0, "duck_horses_z_winner": 4.0,
 "persistence_t0_title": 3.5, "persistence_z_winner": 4.0,
 "emu_t0_title": 3.0, "emu_b2_stats": 6.0, "emu_z_winner": 4.5,
}
KB_LOCK = []

# announcer VO, one line per shot (from the storyboards)
LINES = {
 "acacia_t0_title": [("ann", "WHO. WOULD. WIN.")],
 "acacia_b1_bite": [("ann", "Six tons of elephant. One salad. Surely.")],
 "acacia_b2_hot": [("ann", "The ants have entered the trunk. The trunk has "
                          "opinions.")],
 "acacia_b3_water": [("ann", "Hot. Hot. HOT.")],
 "acacia_z_winner": [("ann", "The tree remains undefeated since the "
                            "Pleistocene.")],

 "gray_whales_t0_title": [("ann", "WHO. WOULD. WIN.")],
 "gray_whales_b1_hunt": [("ann", "The wolves of the sea have found a mother "
                                "and her calf.")],
 "gray_whales_b2_ring": [("ann", "The gray whale deploys chemical "
                                "countermeasures.")],
 "gray_whales_z_winner": [("ann", "Never fight a forty-ton mother who has "
                                 "stopped caring what anyone thinks.")],

 "duck_horses_t0_title": [("ann", "WHO. WOULD. WIN.")],
 "duck_horses_b1_tiny": [("ann", "First: a hundred duck-sized horses. "
                                "Adorable. Endless.")],
 "duck_horses_b2_bigduck": [("ann", "Then: the horse-sized duck. Regrets "
                                    "are immediate.")],
 "duck_horses_z_winner": [("ann", "The correct answer was always: "
                                 "neither.")],

 "persistence_t0_title": [("ann", "WHO. WOULD. WIN. The persistence hunt.")],
 "persistence_b1_horror1": [("ann", "The antelope sprints. The antelope "
                                    "hides. But when it looks back...")],
 "persistence_b2_horror2": [("ann", "...he is always there. He is drinking "
                                    "water. What IS he.")],
 "persistence_z_winner": [("ann", "Top speed is a sprint. Humanity is a "
                                 "subscription.")],

 "emu_t0_title": [("ann", "WHO. WOULD. WIN. The rematch.")],
 "emu_b1_grass": [("ann", "In 1932, Australia declared war on the emus. "
                         "Australia lost. This is the rematch.")],
 "emu_b2_stats": [("ann", "Nine thousand eight hundred rounds fired. Nine "
                         "hundred and eighty-six emus. A ten to one ratio, "
                         "in the emus' favor.")],
 "emu_b3_clever": [("ann", "They're flanking. They're FLANKING. Clever "
                          "girls.")],
 "emu_z_winner": [("ann", "The emus retain the territory, the wheat, and "
                         "the moral high ground.")],
}

# clips whose native foley mismatched the subject — mute and cover with SFX
MUTE_CLIPS = {"acacia_b1_bite", "duck_horses_b2_bigduck", "emu_b1_grass"}
SFX = {
 "acacia_b1_bite": [("elephant_leaves", 1.5)],
 "duck_horses_b2_bigduck": [("duck_honk", 0.6), ("duck_honk", 4.5)],
 "emu_b1_grass": [("emu_drum", 2.0)],
}

AUDITION_LINE = _s.AUDITION_LINE
