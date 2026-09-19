# Round 4 — the GENRE PASS (director's notes 2026-08-28).
# Thirteen episodes redone: genre commitments (Ken Burns emu, Deadliest
# Warrior romans, PPV fight-night kangaroo + polar, caught-on-camera car),
# the realism/no-memespeak line pass, a global trim pass (spec.TRIM — most
# 8s clips carry ~5s of content), real contact in the fights, and the
# eleven itemized notes (ants INTO the trunk + ELEPHANT vs. THE ANTS
# reframe, giant-duck habitat, emu how-they-lost demonstration + wikipedia
# gag, shorter/romantic wink + arm-in-arm ending, one-at-a-time gorilla
# entrances + grounded swarm reshoot, polar trims + two-bear frame regen,
# ballista realism via weapons-test restage, walmart budget restructure
# (consider-and-reject, machete + lava-lamp indulgence), six_pct
# fantasy-first-then-reality elephant beat).
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import spec as _s
import slate_spec as _v1

MOTION, NEG = _s.MOTION, _s.NEG
STYLE_IMG, TITLE_STYLE = _s.STYLE_IMG, _s.TITLE_STYLE
NOSPEAK = _v1.NOSPEAK

# strengthened physics block (floaty-motion note): weight + ground contact
PHYSICS = (
    "Real physical weight and momentum throughout: bodies obey gravity, "
    "feet stay planted until they push off, heavy bodies land heavily and "
    "the ground reacts — dust, shudder, follow-through; nothing floats, "
    "nothing drifts, nothing teleports, impacts connect with believable "
    "force.")

VO_DIR = "vo4"
CAST = {
    "ann": _s.CAST["ann"],
    "todd": "TxGEqnHWrfWFTfGW9XjX",     # provisional (Dawn casts by ear)
    # aged-Australian letter reader, design preview 2 (108 Hz) —
    # provisional, Dawn casts by ear (auditions/design_letters_*.mp3)
    "letters": "dkBFlsPsg4NxhAhgs2X8",
}

SEPIA = (
    "A scratched sepia-toned archival photograph from 1932, silver-gelatin "
    "print, heavy film grain, slightly faded edges, period-accurate in "
    "every detail; NOT modern, NOT color, NOT digital.")
TAPE_STYLE = (
    "Bold television fight-broadcast tale-of-the-tape graphic, gritty "
    "photorealistic composite, dramatic arena lighting, clean legible "
    "broadcast typography, filling the entire frame edge to edge — no "
    "border, no frame, no mat.")
PHONE = (
    "Vertical-feeling handheld smartphone video still: slightly tilted "
    "framing, harsh auto-exposure, mild motion blur, grainy dusk light, "
    "amateur composition — NOT cinematic, NOT professionally lit.")

SHOPPER = ("a determined average man in his thirties in a plain gray "
           "t-shirt and jeans")
LEGIO = ("a Roman legionary in full segmented armor with a large "
         "rectangular red scutum shield")
POLLGUY = ("a confident average American man in his thirties with short "
           "brown hair, wearing a navy polo shirt, jeans and white "
           "sneakers")
MARCUS = ("a tall lean man in a gray baseball cap, olive t-shirt and "
          "dark jeans")
GARYF = ("a massive silverback gorilla wearing white football shoulder "
         "pads and a dark blue jersey numbered 00")
CHEER = ("a pretty cheerleader with a high brown ponytail in a blue and "
         "white cheerleading uniform holding silver pom-poms")
HIST = ("a portly bearded military historian in his sixties wearing a "
        "brown tweed jacket over a checked shirt")
ANALYST = ("a wiry retired-military weapons analyst in his fifties with "
           "a gray crew cut, wearing a black polo shirt and khakis")

# shared animated series open (broadcast package, Dawn 2026-08-28):
# prepended to every film; carries "WHO. WOULD. WIN." so title cards
# become fast silent punch-ins (or a short episode-subtitle tail).
# INTRO_CLIP = "round4/www_sting"   # broadcast package OFF (Dawn veto 2026-08-28; re-enable only on her sign-off)

EP_BED = {
    "acacia": "savanna", "duck_horses": "park", "emu": "wheat",
    "gorilla": "jungle", "polar_queue": "ice", "puppies": "park",
    "walmart": None, "gary_football": "stadium", "car": None,
    "kangaroo": "arena", "romans": "savanna", "triangle": "park",
    "six_pct": "park",
}
EP_BED = {k: v for k, v in EP_BED.items() if v}

MUSIC = {
    "acacia": "acacia_score", "duck_horses": "duck_horses_score",
    "emu": "emu_kb_score", "gorilla": "gorilla_score",
    "polar_queue": "fightnight_score", "puppies": "puppies_score",
    "walmart": "walmart_muzak", "gary_football": "football_score",
    # car: caught-on-camera — no score between the cards, genre-true
    "kangaroo": "fightnight_score", "romans": "deadliest_score",
    "triangle": "acacia_score", "six_pct": "dash_score",
}

# ---------------------------------------------------------------- frames ----
# (name, aspect, prompt, refs) — refs relative to who_would_win/

NEW_FRAMES = [
 # ---- ACACIA → ELEPHANT vs. THE ANTS ----
 ("acacia_t0_ants", "16:9",
  f"{TITLE_STYLE} The poster is split down the middle by a jagged yellow "
  "lightning bolt. On the left half: a huge African bull elephant, ears "
  "flared, mid-stride. On the right half: an extreme macro close-up of a "
  "single black ant rearing up with open mandibles, heroic and enormous "
  "at this scale. Giant distressed yellow block letters across the "
  "center read: WHO WOULD WIN? Smaller clean white letters below read: "
  "ELEPHANT vs. THE ANTS. No other text anywhere.",
  ["frames/acacia_t0_title.png"]),
 ("acacia_b1c_climb2", "16:9",
  f"{STYLE_IMG} Extreme close-up of the tip of an African elephant's "
  "trunk, filling the right half of the frame, its two nostril openings "
  "clearly visible, curled near a whistling-thorn acacia branch: a dense "
  "dark column of tiny black ants streams along the branch and up onto "
  "the trunk tip, the leading ants at the very rim of the nostril "
  "openings, about to pour inside. Savanna soft-focus background. No "
  "people.", ["frames/acacia_b1b_climb.png"]),
 ("acacia_b2b_stomp", "16:9",
  f"{STYLE_IMG} Low ground-level shot on red savanna earth at the foot "
  "of a whistling-thorn acacia: a huge elephant forefoot is raised "
  "mid-stomp, about to come down on a wide marching column of tiny "
  "black ants crossing the soft dusty soil; an earlier deep round "
  "footprint crater in the soil nearby already has the ant column "
  "calmly re-formed, streaming across its floor and up the far side, "
  "unbroken. No people.", ["frames/acacia_b1b_climb.png"]),
 ("acacia_z_ants", "16:9",
  f"{STYLE_IMG} Wide savanna shot at golden hour: the whistling-thorn "
  "acacia stands intact in the foreground with a crisp macro-sharp "
  "column of black ants streaming along its nearest branch; in the "
  "middle distance the huge bull elephant walks away toward other "
  "trees, rear three-quarter view, dust at his heels. Across the "
  "bottom of the image, giant distressed yellow block letters read: "
  "WINNER: THE ANTS. No other text anywhere.",
  ["frames/acacia_z_winner.png"]),

 # ---- DUCK HORSES: giant duck habitat ----
 ("duck_horses_b1b_pond", "16:9",
  f"{STYLE_IMG} A municipal park duck pond at soft dawn, shot like a "
  "nature documentary: one colossal mallard drake the size of a horse "
  "stands belly-deep at the center of the pond, towering over a dozen "
  "ordinary mallards paddling around its legs; at the pond's edge a "
  "small elderly man in a flat cap holds an entire unsliced loaf of "
  "bread up toward it at arm's length, at a respectful distance. One "
  "giant duck, ordinary ducks, one man.",
  ["frames/duck_horses_b2_bigduck.png"]),

 # ---- EMU → KEN BURNS ----
 ("emu_kb_wheat", "16:9",
  f"{SEPIA} A vast Western Australian wheat field in 1932, seen from a "
  "low rise: hundreds of emus spread through the crop to the horizon, "
  "heads up among the trampled wheat; in the near foreground two "
  "farmers in braces and slouch hats stand beside a broken fence, "
  "gesturing at the birds. No text anywhere.",
  ["frames/emu_b1_grass.png"]),
 ("emu_kb_soldiers", "16:9",
  f"{SEPIA} A posed 1932 deployment photograph: seven Australian "
  "soldiers in slouch hats stand proudly around a vintage flatbed "
  "truck with a Lewis machine gun mounted on the back, one seated at "
  "the gun, the others with rifles shouldered, a dusty wheat-town "
  "street behind them. Confident faces. No text anywhere.",
  ["frames/emu_b1_grass.png"]),
 ("emu_kb_map", "16:9",
  f"{SEPIA} A 1932 military tactical map, aged paper with fold creases, "
  "photographed flat and filling the frame: hand-inked topography of a "
  "wheat district, a narrow shaded cone marked with a small gun symbol "
  "sweeping from a truck icon, and a dozen hand-drawn arrows scattering "
  "AWAY from the cone in every direction, splitting into smaller and "
  "smaller forks. A few tiny neat period handwriting labels only, "
  "nothing else legible. No modern typography.",
  []),
 ("emu_kb_meredith", "16:9",
  f"{SEPIA} Formal 1932 portrait photograph of an Australian Army "
  "major seated at a wooden field desk, slouch hat on the desk beside "
  "his gloves, weary dignified expression, thick mustache, uniform "
  "with major's crowns on the shoulders; behind him a canvas tent "
  "wall. One man. No text anywhere.",
  []),
 ("emu_kb_wiki", "16:9",
  f"A crisp screenshot of a Wikipedia-style encyclopedia article page, "
  "clean white background, gray sidebar, filling the entire frame edge "
  "to edge. The article title in large serif type reads: Emu War. "
  "Below it small gray text reads: From Wikipedia, the free "
  "encyclopedia. On the right, an infobox with a sepia photograph of "
  "an emu in a wheat field, and three clean rows of text: Date: "
  "November - December 1932. Location: Western Australia. Result: Emu "
  "victory. The words Emu victory are highlighted in yellow. Body text "
  "is blurred illegible gray lines. No other legible text anywhere.",
  []),

 # ---- GORILLA: one-at-a-time entrances ----
 ("g_e1_mma", "16:9",
  f"{STYLE_IMG} Wide shot of {_s.JUNGLE}. {_s.MMA} strides out of the "
  "dense jungle wall alone, shoving giant leaves aside with one "
  "forearm, chin down, eyes locked ahead, mid-stride with intent. He "
  "is the only person in frame — no other people, no animals.",
  ["anchors/lineup2.png"]),
 ("g_e2_champ", "16:9",
  f"{STYLE_IMG} Wide shot of {_s.JUNGLE}. {_s.CHAMP} steps out of the "
  "treeline alone, holding his championship belt aloft in both hands "
  "above his head, jaw set. He is the only person in frame — no other "
  "people, no animals.", ["anchors/lineup2.png"]),
 ("g_e3_bros", "16:9",
  f"{STYLE_IMG} Wide shot of {_s.JUNGLE}. Two nearly identical "
  "muscular gym bros with short blond hair, in black tank tops, grey "
  "shorts and white sneakers, burst out of the treeline side by side "
  "mid-chest-bump, both airborne an inch off the ground, forearms "
  "meeting. Exactly two men — no other people, no animals.",
  ["anchors/bros.png"]),
 ("g_e4_office", "16:9",
  f"{STYLE_IMG} Wide shot of {_s.JUNGLE}. {_s.OFFICE} pushes sideways "
  "through the heavy fronds awkwardly, one hand protecting his face "
  "from a branch, the other straightening his striped tie, lanyard "
  "swinging. He is the only person in frame — no other people, no "
  "animals.", ["anchors/lineup2.png"]),
 ("g_e5_closers", "16:9",
  f"{STYLE_IMG} Wide shot of {_s.JUNGLE}. {_s.BLONDE} and {_s.LITTLE} "
  "— he is a little person, standing waist-high to her — walk out of "
  "the treeline shoulder to shoulder, both cracking their knuckles in "
  "unison, grimly determined. Exactly two people — no other people, "
  "no animals.", ["anchors/lineup2.png"]),

 # ---- POLAR: title defense vs. ONE HUNDRED men (restructure 2026-08-28,
 # substitution-only-on-elimination rules; bear tires, then pins) ----
 ("polar_queue_t1_tape", "16:9",
  f"{TAPE_STYLE} Split tale-of-the-tape graphic over dark arctic "
  "haze: on the LEFT, an enormous queue of men in winter coats "
  "snaking away across pack ice to the horizon; on the RIGHT, one "
  "massive polar bear seated calmly on the ice. Between them, huge "
  "glowing stat rows read: 100 MEN - ONE AT A TIME / 1 BEAR, every "
  "digit fully visible. No other text anywhere.",
  ["frames/polar_queue_queue.png"]),
 ("polar_queue_mass", "16:9",
  f"{STYLE_IMG} Wide shot on bright pack ice: a single-file queue of "
  "roughly a hundred men in assorted winter coats snakes away across "
  "the ice sheet toward the horizon, held behind a long rope line; "
  "at the head of the queue, EXACTLY ONE massive polar bear rears "
  "over the first challenger, one huge forepaw drawn back mid-swing "
  "as the man raises his fists. One bear only. The queue faces are "
  "distant and indistinct.", ["frames/polar_queue_queue.png"]),
 ("polar_queue_tire", "16:9",
  f"{STYLE_IMG} Bright pack ice, mid-bout: EXACTLY ONE massive polar "
  "bear stands with its head hung low, shoulders heaving, tongue "
  "out, visibly exhausted, breath steaming; the current challenger "
  "in a winter coat circles it on wobbly legs with his fists up; "
  "behind them, a half-dozen groaning men lie scattered on the ice "
  "being dragged clear by their ankles toward the long queue that "
  "stretches to the horizon. One bear only.",
  ["frames/polar_queue_queue.png"]),
 ("polar_queue_pin", "16:9",
  f"{STYLE_IMG} Bright pack ice: EXACTLY ONE massive polar bear lies "
  "sprawled flat ON TOP of one man in a red winter parka, "
  "deliberately pinning him — only the man's head and one arm stick "
  "out from under the bear's bulk — with its eyes closed in serene "
  "rest; the man's face is turned to the camera, resigned. In the "
  "background the long queue of men waits at the rope. One bear "
  "only — no harness, no chain, no equipment of any kind on the "
  "bear.", ["frames/polar_queue_queue.png"]),
 ("polar_queue_die", "16:9",
  f"{STYLE_IMG} Bright pack ice, low camera: in the near foreground "
  "the head and one free arm of the man in the red parka stick out "
  "from under the sprawled bulk of EXACTLY ONE sleeping polar bear; "
  "twenty feet behind them, a tight knot of men in winter coats "
  "leans over the rope line, mid-shout, faces urgent, several "
  "pointing at the pinned man. One bear only.",
  ["frames/polar_queue_queue.png"]),
 ("polar_queue_z_bear", "16:9",
  f"{STYLE_IMG} Dusk on the pack ice: EXACTLY ONE massive polar bear "
  "sleeps sprawled on top of the pinned man in the red parka, whose "
  "free arm gives a weak thumbs-up; the long queue of men stretches "
  "away unmoving under a low arctic sun. Across the bottom of the "
  "image, giant distressed yellow block letters read: WINNER: THE "
  "BEAR. No other text anywhere.",
  ["frames/polar_queue_queue.png"]),

 # ---- KANGAROO: PPV card + the kick that lands ----
 ("kangaroo_t1_tape", "16:9",
  f"{TAPE_STYLE} Split tale-of-the-tape graphic over dark boxing-arena "
  "haze: on the LEFT, a lean boxer in red gloves in fighting stance; "
  "on the RIGHT, a tall red kangaroo leaning back on its tail, "
  "forepaws raised. Between them, huge glowing stat rows read: MAN - "
  "78 KG / ROO - 89 KG - KICK 700 LBS, every digit fully visible. No "
  "other text anywhere.", ["frames/kangaroo_square.png"]),
 ("kangaroo_kick", "16:9",
  f"{STYLE_IMG} In the boxing ring under arena lights: the tall red "
  "kangaroo is caught rocked fully back onto its thick tail, both "
  "huge hind feet raised together cocked toward the lean boxer, who "
  "is one step away with his gloves up in a tight guard, weight on "
  "his back foot. One man, one kangaroo, referee blurred in the far "
  "corner.", ["frames/kangaroo_square.png"]),

 # ---- WALMART: consider-and-reject + the machete ----
 ("walmart_consider", "16:9",
  f"{STYLE_IMG} A superstore toy aisle: {SHOPPER} stands mid-aisle "
  "holding a bright blue foam pool noodle out at arm's length in a "
  "two-handed sword grip, studying it with complete seriousness; his "
  "shopping cart beside him is EMPTY. No other people in the aisle.",
  ["frames/walmart_sneer.png"]),
 ("walmart_machete", "16:9",
  f"{STYLE_IMG} A superstore garden-tools aisle: {SHOPPER} stands "
  "before a rack of machetes and axes, one hand lifting a sheathed "
  "garden machete from its hook, his expression newly serious and "
  "settled; in his cart, a single boxed lava lamp with a bright "
  "yellow 40% OFF sticker. No other people in the aisle.",
  ["frames/walmart_sneer.png"]),

 # ---- GARY: the arm-in-arm ending ----
 ("walmart_sneer2", "16:9",
  f"{STYLE_IMG} A superstore aisle: the stranger in the dark "
  "windbreaker rolls his cart — holding only a baseball bat, a "
  "canister of pepper spray and duct tape — past {0}'s cart, which "
  "holds exactly two items: a sheathed garden machete and a boxed "
  "lava lamp with a bright yellow 40% OFF sticker; the stranger "
  "looks down into the cart mid-stride, lip curled in contempt. "
  "Exactly two men.".format(SHOPPER),
  ["frames/walmart_sneer.png", "frames/walmart_machete.png"]),
 ("gary_football_sunset", "16:9",
  f"{STYLE_IMG} An empty floodlit football field strewn with confetti "
  f"after the game, goalposts far ahead: {GARYF} and {CHEER} walk "
  "away from the camera side by side down the middle of the field, "
  "her arm linked through the gorilla's huge arm, her head leaning "
  "toward his shoulder pad, his helmet dangling from his free hand. "
  "Exactly one gorilla and one cheerleader, seen from behind.",
  ["frames/gary_football_wink.png"]),

 # ---- CAR: caught-on-camera restage ----
 ("car_p1", "16:9",
  f"{PHONE} A silver sedan parked in an empty dusk parking lot under "
  "one harsh sodium light: a wiry man in a sleeveless shirt, fists "
  "taped, circles the parked car in a boxing stance, mid-feint at its "
  "hood; the framing is tilted and too close, like a friend filming "
  "on a phone six feet away. One man, one car, no other people.",
  ["frames/car_square.png"]),
 ("car_p2", "16:9",
  f"{PHONE} Same dusk parking lot, same silver sedan, closer and more "
  "tilted: the wiry man in the sleeveless shirt is coiled at the "
  "car's front fender, taped fist drawn back to his ear for a "
  "full-power haymaker at the hood, teeth gritted; the phone framing "
  "clips the top of his head. One man, one car, no other people.",
  ["frames/car_swing.png"]),

 # ---- ROMANS → DEADLIEST WARRIOR ----
 ("romans_exp1", "16:9",
  f"{STYLE_IMG} Documentary talking-head setup: {HIST} sits in a "
  "book-lined study beside a Roman legionary helmet and a gladius on "
  "an oak desk, lit with soft key light, facing just off camera "
  "mid-sentence, hands raised mid-gesture. A lower-third area at the "
  "bottom of frame stays clean and empty. One man, no text anywhere.",
  []),
 ("romans_exp2", "16:9",
  f"{STYLE_IMG} Documentary talking-head setup at an outdoor weapons "
  f"test range: {ANALYST} stands in front of sandbag revetments with "
  "a modern battle tank parked in soft focus far behind him, arms "
  "crossed, facing just off camera mid-sentence. One man, no text "
  "anywhere.", ["frames/romans_godbeast.png"]),
 ("romans_test", "16:9",
  f"{STYLE_IMG} An outdoor weapons test range on packed dirt: a huge "
  "wooden torsion ballista stands cocked and loaded in the "
  "foreground, its heavy bolt aimed downrange at a thick slab of "
  "modern composite tank armor mounted upright on a steel test stand "
  "thirty paces away; high-speed cameras on tripods flank the lane; "
  f"{ANALYST} and {HIST} crouch behind a sandbag wall to one side "
  "wearing safety glasses. No text anywhere.",
  ["frames/romans_godbeast.png"]),
 ("romans_sim", "16:9",
  f"{TAPE_STYLE} A battle-simulation results graphic over a dark "
  "smoky battlefield haze with a tank silhouette on one side and a "
  "Roman helmet silhouette on the other. Huge glowing stat rows "
  "read: 1,000 BATTLES SIMULATED / TANK: 997 / ROME: 3, every digit "
  "fully visible and unobstructed. No other text anywhere.",
  ["frames/romans_godbeast.png"]),

 # ---- SIX PCT: the fantasy version (his imagination) ----
 ("six_pct_fantasy", "16:9",
  f"{STYLE_IMG} A bright dreamlike savanna with slightly glowing "
  f"over-saturated golden light: {POLLGUY} stands heroically with one "
  "arm buried to the shoulder inside the raised trunk of a huge bull "
  "elephant; the elephant's eyes are crossed and its knees are "
  "buckling comically inward, mid-collapse. One man, one elephant.",
  ["frames/six_pct_brag.png"]),
]

# ----------------------------------------------------------------- clips ----
# (name, dur, prompt, genre) — start frame = frames_sub/<name>.png

GROUND = ("The gorilla's feet and knuckles keep their full weight on the "
          "ground for the entire shot — it NEVER jumps, never rears "
          "airborne, never leaves the ground; the men's combined weight "
          "visibly loads it, sinking its steps.")
PHONECAM = ("Handheld smartphone footage filmed by a laughing friend: "
            "the camera sways and micro-shakes constantly, reframes "
            "clumsily, auto-exposure flickers; off-camera wordless "
            "laughter and snorts are heard close to the mic.")

CLIPS = [
 ("acacia_b1c_climb2", 8,
  f"{MOTION} {PHYSICS} Extreme close-up: the dense column of tiny black "
  "ants streams up over the elephant's trunk tip and pours INTO the two "
  "nostril openings in an unbroken living line, disappearing inside; "
  "the trunk tip curls and flinches, the nostrils flare, and the whole "
  "trunk whips suddenly up and out of frame. The camera does not move. "
  f"{NOSPEAK} {NEG}", "comedy"),
 ("acacia_b2b_stomp", 8,
  f"{MOTION} {PHYSICS} Ground-level shot: the huge elephant forefoot "
  "stomps down HARD on the marching ant column with a deep thud and a "
  "burst of red dust — then lifts away: in the fresh footprint crater "
  "the ant column calmly re-forms within seconds, streaming down one "
  "wall of the print, across its floor and up the other side, unbroken, "
  "marching on toward the tree. The foot stomps again further along, "
  "harder, more dust — the column re-forms again. The camera does not "
  f"move. {NOSPEAK} {NEG}", "comedy"),

 ("duck_horses_b1b_pond", 8,
  f"{MOTION} {PHYSICS} Nature-documentary style: the colossal "
  "horse-sized mallard drake dips its huge head and dabbles in the "
  "pond, sending ordinary ducks bobbing away on the wake; it then "
  "raises its head, looks at the small elderly man at the pond edge, "
  "and he tosses the entire unsliced loaf of bread; the giant duck "
  "catches and swallows the loaf whole with one backward jerk of its "
  f"head, and the little ducks scatter. {NOSPEAK} {NEG}", "comedy"),

 # gorilla entrances — cut to ~2.5s each at assembly
 ("g_e1_mma", 8,
  f"{MOTION} {PHYSICS} The shredded MMA fighter strides out of the "
  "jungle treeline alone, shoves a giant leaf aside with a forearm, "
  "cracks his neck left then right, and settles into a fighting "
  "stance, eyes locked ahead. He is the only person in the shot. "
  f"{NOSPEAK} {NEG}", "action"),
 ("g_e2_champ", 8,
  f"{MOTION} {PHYSICS} The hulking heavyweight champion steps out of "
  "the jungle treeline alone, raises his championship belt overhead "
  "with both hands, roars wordlessly at the canopy, then lowers it "
  "and rolls his shoulders. He is the only person in the shot. "
  f"{NOSPEAK} {NEG}", "action"),
 ("g_e3_bros", 8,
  f"{MOTION} {PHYSICS} The two blond gym bros burst from the treeline "
  "side by side, leap into a mid-air chest bump that knocks them both "
  "a step apart on landing, then flex simultaneously at nothing. "
  "Exactly two men in the shot. "
  f"{NOSPEAK} {NEG}", "action"),
 ("g_e4_office", 8,
  f"{MOTION} {PHYSICS} The soft-bodied office worker fights his way "
  "sideways out of the heavy fronds, gets his lanyard briefly caught "
  "on a branch, frees it, straightens his tie, and raises both fists "
  "in an uncertain boxing guard. He is the only person in the shot. "
  f"{NOSPEAK} {NEG}", "comedy"),
 ("g_e5_closers", 8,
  f"{MOTION} {PHYSICS} The athletic blonde woman and the stocky "
  "bearded little person walk out of the treeline shoulder to "
  "shoulder in step, crack their knuckles in unison, and stop side "
  "by side in matching fighting stances. Exactly two people in the "
  f"shot. {NOSPEAK} {NEG}", "action"),
 ("g3_swarm3", 8,
  f"{MOTION} {PHYSICS} {GROUND} The seven challengers hit the gorilla "
  "as one — a man wraps around each limb, one hauls on each arm, one "
  "clings to its back covering its eyes — and for a moment the pile "
  "actually holds, the gorilla swaying half a step under their "
  "combined weight, its knuckles grinding into the dirt; then it "
  "plants all four limbs, shrugs its shoulders in one heavy surge, "
  "and the two men on its arms are thrown off sideways into the "
  "ferns, hitting the ground hard and rolling. The gorilla stays on "
  "all fours, chewing. Its feet never leave the ground. "
  f"{NOSPEAK} {NEG}", "action"),

 ("polar_queue_mass", 8,
  f"{MOTION} {PHYSICS} At the head of the endless queue, the massive "
  "polar bear's forepaw swing CONNECTS — the first challenger is "
  "knocked clean off his feet, skids on his back across the ice, and "
  "lies groaning; the bear drops back to all fours as two men duck "
  "under the rope, drag him clear by the ankles, and the next "
  "challenger steps up to the mark raising his fists. The long queue "
  "shuffles forward one place. There is exactly one bear in this "
  f"shot. {NOSPEAK} {NEG}", "action"),
 ("polar_queue_tire", 8,
  f"{MOTION} {PHYSICS} The exhausted polar bear swats at the "
  "circling challenger and MISSES for the first time, staggering a "
  "half step with the follow-through, sides heaving, breath "
  "steaming; the man dances back out of range on wobbly legs, "
  "glances in disbelief at the queue, and raises his fists higher; "
  "behind them fallen men are dragged clear by their ankles. There "
  f"is exactly one bear in this shot. {NOSPEAK} {NEG}", "action"),
 ("polar_queue_pin", 8,
  f"{MOTION} {PHYSICS} The exhausted polar bear stops fighting, "
  "turns, takes two deliberate steps, and flops its entire bulk "
  "sideways down ON TOP of the challenger in the red parka, "
  "flattening him to the ice with only his head and one arm free; "
  "it exhales hugely, settles its chin on its paws, and closes its "
  "eyes; the pinned man's free hand pats the fur twice, then goes "
  "still in resignation. There is exactly one bear in this shot. "
  f"{NOSPEAK} {NEG}", "comedy"),
 ("polar_queue_die", 8,
  f"{MOTION} {PHYSICS} Low shot past the pinned man's face, the "
  "sleeping bear's bulk rising and falling on top of him: at the "
  "rope line behind, the knot of waiting men leans out shouting at "
  "him, urgent and furious, one cupping both hands to his mouth to "
  "yell: \"Die already! It's TIRED — this is our chance!\"; the "
  "pinned man looks at them, then at the camera, and slowly shakes "
  "his head no. Only the shouting men at the rope speak, rough "
  "desperate American voices; no narrator, no voiceover. There is "
  f"exactly one bear in this shot. {NEG}", "comedy"),

 ("walmart_consider", 8,
  f"{MOTION} {PHYSICS} In the toy aisle, {SHOPPER} gives the blue "
  "pool noodle two full committed practice swings like a longsword — "
  "it flops absurdly with each swing — and he stops mid-third-swing, "
  "looks at the bent noodle in his hands, looks down the aisle at "
  "nothing, and puts it back on the shelf with quiet dignity, "
  "shaking his head once at himself. "
  f"{NOSPEAK} {NEG}", "comedy"),
 ("walmart_machete", 8,
  f"{MOTION} {PHYSICS} In the garden-tools aisle, {SHOPPER} draws "
  "the garden machete a hand's width from its sheath, checks the "
  "edge with his thumb well clear of the blade, slides it home with "
  "a decisive click, nods once, and lays it respectfully in the "
  "cart beside the boxed lava lamp with the yellow 40% OFF sticker. "
  f"{NOSPEAK} {NEG}", "comedy"),

 ("walmart_sneer2", 8,
  f"{MOTION} {PHYSICS} In the store aisle, the stranger in the "
  "windbreaker rolls his cart — holding only a baseball bat, a "
  "canister of pepper spray and duct tape — slowly past "
  f"{SHOPPER}'s cart holding the sheathed machete and the boxed "
  "lava lamp; he looks down into the cart, looks up at the man, "
  "and gives one slow contemptuous shake of the head before "
  "rolling on; the man watches him turn the corner, then hurries "
  "up the aisle and grabs a canister of pepper spray of his own. "
  f"{NOSPEAK} {NEG}", "comedy"),
 ("gary_football_wink2", 8,
  f"{MOTION} {PHYSICS} Under warm stadium floodlights, the "
  "cheerleader catches the eye of the gorilla in the number 00 "
  "jersey standing at the field's edge with his helmet under one "
  "arm, and gives him one quick genuine wink and a small smile; the "
  "gorilla's face softens, and he winks back — both eyes closing at "
  "once, once, with complete sincerity — and she laughs and looks "
  "down, tucking a strand of hair behind her ear. Warm, romantic, "
  f"brief. {NOSPEAK} {NEG}", "comedy"),
 ("gary_football_sunset", 8,
  f"{MOTION} {PHYSICS} Seen from behind: the gorilla in the number "
  "00 jersey and the cheerleader walk away down the confetti-strewn "
  "field arm in arm, her arm hooked through his, her head leaning "
  "against his shoulder pad, his helmet swinging gently from his "
  "free hand; confetti drifts down through the floodlight beams. "
  f"They keep walking away the whole shot. {NOSPEAK} {NEG}", "comedy"),

 ("car_p1", 8,
  f"{MOTION} {PHYSICS} {PHONECAM} The wiry man in the sleeveless "
  "shirt bounces on his toes and circles the parked silver sedan in "
  "a boxing stance, firing sharp feints at the hood and slipping "
  "imaginary counterpunches; the sedan does nothing whatsoever. The "
  "camera-holder's stifled snorting laughter is heard close to the "
  "mic. No intelligible words are spoken. "
  f"{NEG}", "comedy"),
 ("car_p2", 8,
  f"{MOTION} {PHYSICS} {PHONECAM} The wiry man plants his feet and "
  "throws one full-power haymaker into the sedan's hood — the dull "
  "bang lands, the hood does not dent — and he instantly crumples, "
  "clutching his fist between his knees, hopping a tight agonized "
  "circle, mouthing silent swears; the car alarm chirps once and "
  "the hazard lights flash. The camera lurches with the "
  "camera-holder's doubled-over laughter. No intelligible words are "
  f"spoken. {NEG}", "comedy"),

 ("kangaroo_kick", 8,
  f"{MOTION} {PHYSICS} In the ring, the tall red kangaroo rocks all "
  "the way back onto its thick tail and fires both huge hind feet "
  "together into the lean boxer's chest and raised guard — the "
  "double kick CONNECTS and launches him backward off his feet into "
  "the ropes, which catch him and dump him down onto the canvas, "
  "winded, gloves at his chest; the referee runs in and begins the "
  "count over him as he rolls to one knee, chest heaving. "
  f"{NOSPEAK} {NEG}", "action"),

 ("romans_exp1", 8,
  f"{MOTION} {PHYSICS} Documentary talking head: the bearded "
  "historian in the tweed jacket speaks directly to just off camera "
  "with rising passion, gesturing with both hands: \"People forget "
  "what the legion actually was. Five thousand professional "
  "soldiers. Engineers. Iron discipline. For five hundred years, "
  "they beat everyone.\" Only this man speaks, a warm booming "
  "British academic voice; no narrator, no voiceover, no other "
  f"voices. {NEG}", "comedy"),
 ("romans_exp2", 8,
  f"{MOTION} {PHYSICS} Documentary talking head at the test range: "
  "the wiry analyst in the black polo speaks flatly to just off "
  "camera, arms crossed, utterly unimpressed: \"And none of it "
  "matters. Composite armor stops every weapon made before "
  "gunpowder. This is not courage versus steel. It is bronze versus "
  "sixty tonnes.\" Only this man speaks, a dry clipped American "
  "military voice; no narrator, no voiceover, no other voices. "
  f"{NEG}", "comedy"),
 ("romans_test", 8,
  f"{MOTION} {PHYSICS} At the test range, the cocked ballista "
  "fires: its heavy wooden bolt streaks downrange and strikes the "
  "mounted slab of composite tank armor dead center with a CRACK — "
  "the bolt shatters into spinning splinters, the armor slab rings "
  "and does not move, and a puff of dust drifts off the stand; "
  "behind the sandbags the two experts flinch at the impact, then "
  "rise and stare at the intact slab; the analyst makes a note "
  "without changing expression. "
  f"{NOSPEAK} {NEG}", "action"),

 ("six_pct_fantasy", 8,
  f"{MOTION} {PHYSICS} Dream-sequence in over-golden light: with "
  "his arm buried to the shoulder in the elephant's raised trunk, "
  "the man in the navy polo flexes his free arm — and the huge "
  "elephant's crossed eyes flutter, its knees buckle inward, and it "
  "sinks slowly sideways onto the savanna grass in a theatrical "
  "faint, ears flopping flat; the man steps clear, plants one foot "
  "on its flank, and raises both fists to the sky in triumph. "
  f"{NOSPEAK} {NEG}", "comedy"),
 ("six_pct_interject", 8,
  f"{MOTION} {PHYSICS} At the backyard barbecue at dusk, {MARCUS} "
  f"lowers his burger, looks sideways at {POLLGUY} in the navy polo "
  "on the lawn chair beside him, and says, flat and tired: \"Todd. "
  "That is not what would happen.\" The man in the polo shrugs and "
  "takes a long unbothered sip of his beer without breaking eye "
  "contact. Only the man in the cap speaks, a casual dry American "
  "voice; no narrator, no voiceover, no other voices. "
  f"{NEG}", "comedy"),
]

# -------------------------------------------------------------- assembly ----

EPISODES = {
 "acacia": ["acacia_t0_ants", "acacia_t1_tape", "acacia_b1_bite",
            "acacia_b1c_climb2", "acacia_b2_hot", "acacia_b2b_stomp",
            "acacia_b3_water", "acacia_z_ants"],
 "duck_horses": ["duck_horses_t0_title", "duck_horses_t1_tape",
                 "duck_horses_b0_habitat", "duck_horses_b1_tiny",
                 "duck_horses_b1b_pond", "duck_horses_b2_bigduck",
                 "duck_horses_z_winner"],
 "emu": ["emu_t0_title2", "emu_kb_wheat", "emu_kb_soldiers",
         "emu_b1_grass", "emu_b2_rout", "emu_kb_map", "emu_kb_meredith",
         "emu_b3_stats2", "emu_b4_kitchen", "emu_kb_wiki",
         "emu_z_winner2"],
 "gorilla": ["g1_title", "g_e1_mma", "g_e2_champ", "g_e3_bros",
             "g_e4_office", "g_e5_closers", "g2b_activist", "g3_swarm3",
             "g4_pull2", "g5_winner2"],
 "polar_queue": ["polar_queue_t0_title", "polar_queue_t1_tape",
                 "polar_queue_mass",
                 "polar_queue_tire", "polar_queue_pin",
                 "polar_queue_die", "polar_queue_z_bear"],
 "puppies": ["puppies_t0_title", "puppies_charge", "puppies_swarm",
             "puppies_z_winner"],
 "walmart": ["walmart_t0_title", "walmart_brief2", "walmart_consider",
             "walmart_sale", "walmart_machete", "walmart_sneer2",
             "walmart_clash", "walmart_mace", "walmart_z_winner"],
 "gary_football": ["gary_football_t0_title", "gary_football_locker",
                   "gary_football_wink2", "gary_football_snap",
                   "gary_football_maul", "gary_football_sunset",
                   "gary_football_z_winner"],
 "car": ["car_t0_title", "car_p1", "car_p2", "car_z_winner"],
 "kangaroo": ["kangaroo_t0_title", "kangaroo_t1_tape", "kangaroo_square",
              "kangaroo_kick", "kangaroo_pivot", "kangaroo_z_winner"],
 "romans": ["romans_t0_title", "romans_exp1", "romans_godbeast",
            "romans_exp2", "romans_test", "romans_sim", "romans_night",
            "romans_fuel", "romans_z_winner"],
 "triangle": ["triangle_t0_title", "triangle_standoff",
              "triangle_alliance", "triangle_z_winner"],
 "six_pct": ["six_pct_t0_title", "six_pct_poll", "six_pct_rat",
             "six_pct_goose2", "six_pct_fantasy", "six_pct_interject",
             "six_pct_brag", "six_pct_shove", "six_pct_z_winner"],
}
ORDER = [s for ep in EPISODES.values() for s in ep]

STILLS = {
 "acacia_t0_ants": 3.0, "acacia_t1_tape": 5.0, "acacia_z_ants": 4.5,
 "duck_horses_t0_title": 3.0, "duck_horses_t1_tape": 5.0,
 "duck_horses_z_winner": 4.0,
 "emu_t0_title2": 3.0, "emu_kb_wheat": 6.0, "emu_kb_soldiers": 6.0,
 "emu_kb_map": 6.5,
 "emu_kb_meredith": 7.5, "emu_b3_stats2": 6.0, "emu_kb_wiki": 4.5,
 "emu_z_winner2": 4.5,
 "g1_title": 3.0, "g2b_activist": 4.0, "g5_winner2": 4.5,
 "polar_queue_t0_title": 3.0, "polar_queue_t1_tape": 6.5,
 "polar_queue_z_bear": 4.5,
 "puppies_t0_title": 3.0, "puppies_z_winner": 4.0,
 "walmart_t0_title": 3.0, "walmart_sale": 4.0, "walmart_z_winner": 4.5,
 "gary_football_t0_title": 3.0, "gary_football_z_winner": 4.0,
 "car_t0_title": 3.0, "car_z_winner": 4.5,
 "kangaroo_t0_title": 3.0, "kangaroo_t1_tape": 5.5,
 "kangaroo_z_winner": 4.0,
 "romans_t0_title": 3.0, "romans_sim": 6.0, "romans_z_winner": 4.5,
 "triangle_t0_title": 3.0, "triangle_z_winner": 4.0,
 "six_pct_t0_title": 3.0, "six_pct_poll": 6.0, "six_pct_z_winner": 4.0,
}
KB_LOCK = []

# trim pass (Dawn 2026-08-28: most 8s clips carry ~5s of content).
# (t0, t1) into the clip; dialogue and subtitle-carrying clips keep full.
TRIM = {
 "_sting": (0.3, 3.4),
 "acacia_b1_bite": (0.0, 6.5),
 "acacia_b1c_climb2": (0.0, 6.0),
 "acacia_b3_water": (0.0, 6.0),
 "duck_horses_b0_habitat": (0.0, 6.5),
 "duck_horses_b1_tiny": (0.0, 6.0),
 "emu_b1_grass": (0.0, 7.5),
 "g_e1_mma": (0.0, 2.8), "g_e2_champ": (0.0, 3.4),
 "g_e3_bros": (0.0, 2.8), "g_e4_office": (0.0, 3.2),
 "g_e5_closers": (0.0, 5.5),
 "g4_pull2": (0.0, 7.0),
 "puppies_charge": (0.0, 5.5),
 "puppies_swarm": (0.0, 6.5),
 "walmart_brief2": (0.0, 6.5),
 "walmart_consider": (0.0, 6.5),
 "walmart_machete": (0.0, 6.0),
 "walmart_sneer2": (0.0, 7.0),
 "gary_football_wink2": (0.0, 4.5),
 "gary_football_snap": (0.0, 7.0),
 "gary_football_sunset": (0.0, 5.5),
 "car_p1": (0.0, 5.5),
 "kangaroo_square": (0.0, 6.0),
 "romans_godbeast": (0.0, 6.5),
 "romans_test": (0.0, 7.0),
 "romans_night": (0.0, 6.5),
 "romans_fuel": (0.0, 7.0),
 "triangle_standoff": (0.0, 6.0),
 "triangle_alliance": (0.0, 6.5),
 "six_pct_rat": (0.0, 6.0),
 "six_pct_fantasy": (0.0, 6.5),
 "six_pct_interject": (0.0, 5.5),
 "six_pct_brag": (0.0, 6.5),
}

# ------------------------------------------------------------------ lines ----
LINES = {
 # ---- acacia: ELEPHANT vs. THE ANTS ----
 "_sting": [("ann", "WHO. WOULD. WIN.")],   # unused while package off
 "acacia_t0_ants": [("ann", "WHO. WOULD. WIN.")],
 "acacia_t1_tape": [("ann", "Six tonnes of African elephant. Five "
                            "milligrams of ant — times one hundred "
                            "thousand. The prize: one whistling-thorn "
                            "acacia.")],
 "acacia_b1_bite": [("ann", "He can strip this tree in an afternoon. "
                            "The colony has perhaps eight seconds to "
                            "change his mind.")],
 "acacia_b1c_climb2": [("ann", "They go for the trunk. The inside of "
                               "it.")],
 "acacia_b2_hot": [("ann", "That is the most sensitive skin in the "
                           "animal kingdom.")],
 "acacia_b2b_stomp": [("ann", "The counterattack. On soft ground, an "
                              "ant survives almost anything — and the "
                              "colony does not count its losses.")],
 "acacia_b3_water": [("ann", "He will drink for an hour. He will not "
                             "come back.")],
 "acacia_z_ants": [("ann", "He could put this tree on the ground in "
                           "one minute. He has decided it is not worth "
                           "a minute of ants inside his trunk.")],

 # ---- duck horses (habitat insert) ----
 "duck_horses_t0_title": [("ann", "WHO. WOULD. WIN.")],
 "duck_horses_t1_tape": [("ann", "A hundred horses the size of ducks. "
                                 "One duck the size of a horse. He has "
                                 "agreed to fight both.")],
 "duck_horses_b0_habitat": [("ann", "The duck-sized horse is native to "
                                    "the living rooms of North America, "
                                    "where the herds graze at dawn.")],
 "duck_horses_b1_tiny": [("ann", "The herd is intact, and committed. "
                                 "Each hoof lands with the force of a "
                                 "firm handshake.")],
 "duck_horses_b1b_pond": [("ann", "The horse-sized duck is native to "
                                  "municipal ponds, where a drake "
                                  "requires ninety loaves a day.")],
 "duck_horses_b2_bigduck": [("ann", "Drakes fear nothing, remember "
                                    "everything — and are, "
                                    "technically, dinosaurs.")],
 "duck_horses_z_winner": [("ann", "The man clears the fence at a "
                                  "personal best. The decision is "
                                  "unanimous.")],

 # ---- emu: KEN BURNS ----
 "emu_t0_title2": [("ann", "WHO. WOULD. WIN. The Great Emu War.")],
 "emu_kb_wheat": [("ann", "November, 1932. Western Australia. Twenty "
                          "thousand emus come down on the wheat "
                          "district — and the farmers, many of them "
                          "Great War veterans, request machine "
                          "guns.")],
 "emu_kb_soldiers": [("letters", "Dearest Margaret. Tomorrow we "
                                 "deploy against the emu. Two Lewis "
                                 "guns, ten thousand rounds of "
                                 "ammunition. The Major expects the "
                                 "business settled inside the "
                                 "week.")],
 "emu_b1_grass": [],     # drums, wheat, birds — the letter precedes it
 "emu_b2_rout": [("ann", "The emus scatter into packs at fifty "
                         "kilometres an hour. The truck cannot aim. "
                         "The gun has jammed.")],
 "emu_kb_map": [("ann", "Each mob posts sentries. At the first burst "
                        "it splits into a dozen packs — each too small "
                        "to be worth the ammunition, each faster than "
                        "the truck. The Lewis gun was designed for "
                        "armies. Armies bunch.")],
 "emu_kb_meredith": [("letters", "Major Meredith, in his report: They "
                                 "face machine guns with the "
                                 "invulnerability of tanks. If we had "
                                 "a division of emus... it would face "
                                 "any army in the world.")],
 "emu_b3_stats2": [("ann", "Six weeks. Nine thousand eight hundred "
                           "rounds — against flightless birds the "
                           "size of a door — for one emu in ten. The "
                           "Army withdraws. Twice.")],
 "emu_b4_kitchen": [],   # the children and the emu have this one
 "emu_kb_wiki": [("ann", "This is a true story. Skeptics are "
                         "referred to the historical record.")],
 "emu_z_winner2": [("ann", "The guns went home in December. The emus "
                           "remain, to this day, undefeated on home "
                           "soil.")],

 # ---- gorilla ----
 "g1_title": [("ann", "WHO. WOULD. WIN.")],
 "g_e1_mma": [("ann", "The MMA fighter.")],
 "g_e2_champ": [("ann", "The heavyweight champion of the world.")],
 "g_e3_bros": [("ann", "The bros.")],
 "g_e4_office": [("ann", "Gareth. From accounts.")],
 "g_e5_closers": [("ann", "Seven in all. Six months of training. "
                          "Every one has sworn to finish this.")],
 "g2b_activist": [("ann", "All seven are, by their own account, fully "
                          "bloodlusted.")],
 "g3_swarm3": [("ann", "One man per limb. The plan is textbook — and "
                       "for three full seconds, the textbook is "
                       "winning.")],
 "g4_pull2": [("ann", "There is late support. For the gorilla.")],
 "g5_winner2": [("ann", "For the record: a silverback is stronger "
                        "than all seven challengers combined. He used "
                        "one arm, no teeth, and went back to "
                        "breakfast.")],

 # ---- polar: title defense vs. one hundred, rules-lawyered ----
 "polar_queue_t0_title": [("ann", "WHO. WOULD. WIN.")],
 "polar_queue_t1_tape": [("ann", "One hundred challengers, one at a "
                                 "time. Substitution upon elimination "
                                 "— and ONLY upon elimination. The "
                                 "champion: one polar bear.")],
 "polar_queue_mass": [("ann", "Challenger one lasts nine seconds. "
                              "There are ninety-nine more. That is "
                              "the challengers' entire strategy — "
                              "and it is a good one.")],
 "polar_queue_tire": [("ann", "Challenger forty-one — and something "
                              "genuinely new: the bear is tired. The "
                              "queue can smell it.")],
 "polar_queue_pin": [("ann", "Pinned, he cannot fight. Unharmed, he "
                             "cannot be substituted. The bear has "
                             "found the flaw in the rules.")],
 "polar_queue_die": [],          # the queue has this one
 "polar_queue_z_bear": [("ann", "The challenge is abandoned on day "
                                "three. The bear remains undefeated. "
                                "Kevin has not been forgiven.")],

 # ---- puppies (unchanged lines) ----
 "puppies_t0_title": [("ann", "WHO. WOULD. WIN.")],
 "puppies_charge": [("ann", "Eight puppies, eleven weeks old. The man "
                            "has trained for years. Nothing has "
                            "trained him for this.")],
 "puppies_swarm": [("ann", "He is down in four seconds. The licking "
                           "is systematic.")],
 "puppies_z_winner": [("ann", "The surrender is total, and mutual. "
                              "The result is not disputed.")],

 # ---- walmart: no narrator anywhere ----
 "walmart_t0_title": [], "walmart_brief2": [], "walmart_consider": [],
 "walmart_machete": [], "walmart_sale": [], "walmart_sneer2": [],
 "walmart_clash": [], "walmart_mace": [], "walmart_z_winner": [],

 # ---- gary: sports movie with the romcom B-plot ----
 "gary_football_t0_title": [("ann", "WHO. WOULD. WIN. Friday night "
                                    "lights.")],
 "gary_football_locker": [],
 "gary_football_wink2": [],
 "gary_football_snap": [("ann", "Second and goal. They give it to the "
                                "new kid.")],
 "gary_football_maul": [("ann", "What follows is, technically, a "
                                "tackle.")],
 "gary_football_sunset": [],     # the score has this one
 "gary_football_z_winner": [("ann", "Every flag on the field — thrown, "
                                    "and upheld. So is the "
                                    "touchdown.")],

 # ---- car: caught on camera ----
 "car_t0_title": [("ann", "WHO. WOULD. WIN.")],
 "car_p1": [], "car_p2": [],
 "car_z_winner": [("ann", "Scored at ringside: one boxer's fracture, "
                          "fourth and fifth metacarpal. The hood is "
                          "unmarked. The man retires for six "
                          "weeks.")],

 # ---- kangaroo: PPV ----
 "kangaroo_t0_title": [("ann", "WHO. WOULD. WIN. Boxing rules.")],
 "kangaroo_t1_tape": [("ann", "Tale of the tape. The kangaroo: "
                              "eighty-nine kilograms, a two-metre "
                              "reach, and a double kick measured at "
                              "seven hundred pounds. The man: "
                              "seventy-eight kilograms, and a theory "
                              "about footwork.")],
 "kangaroo_square": [("ann", "Two metres of red kangaroo: reach, "
                             "power, and a tail to stand on. The man "
                             "brings footwork.")],
 "kangaroo_kick": [("ann", "The kick arrives from the tail-stand — "
                           "both feet together. The count reaches "
                           "eight.")],
 "kangaroo_pivot": [("ann", "Kangaroos are anatomically unable to "
                            "step backwards. The man spends the "
                            "rest of the fight behind it.")],
 "kangaroo_z_winner": [("ann", "On points, by footwork. The kangaroo "
                               "remains dangerous from every "
                               "direction it can reach.")],

 # ---- romans: DEADLIEST WARRIOR ----
 "romans_t0_title": [("ann", "WHO. WOULD. WIN.")],
 "romans_exp1": [],              # the historian has this one
 "romans_godbeast": [("ann", "Day one. Five thousand men in bronze "
                             "meet sixty tonnes of steel.")],
 "romans_exp2": [],              # the analyst has this one
 "romans_test": [("ann", "First: the legion's heaviest weapon, "
                         "against a mounted section of the tank's "
                         "front armor.")],
 "romans_sim": [("ann", "One thousand simulated engagements. The "
                        "tank takes nine hundred ninety-seven. "
                        "Rome's three victories share a single "
                        "mechanism: the tank runs out of fuel.")],
 "romans_night": [("ann", "Day six. The beast sleeps at night. Rome "
                          "digs.")],
 "romans_fuel": [("ann", "Day nine. The beast has not eaten in nine "
                         "days. Rome knows a siege when it sees "
                         "one.")],
 "romans_z_winner": [("ann", "Rome cannot defeat the tank, so Rome "
                             "enlists it. This is how Rome answered "
                             "every weapon it ever met.")],

 # ---- triangle ----
 "triangle_t0_title": [("ann", "WHO. WOULD. WIN.")],
 "triangle_standoff": [("ann", "The mongoose is immune to the venom. "
                               "The cobra is not immune to the "
                               "mongoose. Steve was doing yard "
                               "work.")],
 "triangle_alliance": [("ann", "The rivalry is two million years old. "
                               "Steve's involvement is eleven seconds "
                               "old. Both parties have noticed him.")],
 "triangle_z_winner": [("ann", "The mongoose wins four fights in "
                               "five. Steve has locked the door, and "
                               "closed the blinds.")],

 # ---- six pct ----
 "six_pct_t0_title": [("ann", "WHO. WOULD. WIN.")],
 "six_pct_poll": [("ann", "Six percent of Americans believe they "
                          "could beat a grizzly bear unarmed. Todd "
                          "believes it too. His friend Marcus has "
                          "questions. Tonight: the ladder.")],
 "six_pct_rat": [("ann", "Round one: the rat. The rat declines to "
                         "engage. The judges score it for Todd.")],
 "six_pct_goose2": [("ann", "Round two: the goose. Five full seconds "
                            "of honest doubt. Then Todd finds the "
                            "neck.")],
 "six_pct_fantasy": [("todd", "Elephant's easy, bro. You just shove "
                              "your arm up the trunk — boom, it "
                              "can't breathe.")],
 "six_pct_interject": [],        # Marcus, in the clip
 "six_pct_brag": [],             # reality: the elephant, unnarrated
 "six_pct_shove": [],            # in-clip dialogue
 "six_pct_z_winner": [("ann", "The record will show: rat, goose. The "
                              "rest of the ladder remains "
                              "theoretical.")],
}

VO_AT = {"acacia_b2_hot": 3.6, "six_pct_fantasy": 0.8,
         "acacia_b2b_stomp": 0.6, "emu_kb_meredith": 0.6,
         "kangaroo_kick": 2.2, "polar_queue_pin": 0.3}

SUBS = {
 "acacia_b2_hot": [("Hot. Hot. HOT.", 0.8, 3.1)],
 "emu_b4_kitchen": [("The scones. All of them.", 5.4, 7.8)],
}

MUTE_CLIPS = set(_v1.MUTE_CLIPS)
SFX = {
 "_sting": [("whoosh_hit", 0.05)],
 "acacia_b1_bite": [("elephant_leaves", 1.5)],
 "acacia_b2_hot": [("elephant_trumpet", 0.7)],
 "acacia_b2b_stomp": [("big_thud", 1.2), ("big_thud", 4.8)],
 "emu_b1_grass": [("emu_drum", 2.0)],
 "duck_horses_b2_bigduck": [("duck_honk", 0.6), ("duck_honk", 4.5)],
 "duck_horses_b1b_pond": [("duck_honk", 5.2)],
 "g3_swarm3": [("big_thud", 1.0)],
 "polar_queue_t1_tape": [("boxing_bell", 5.6)],
 "polar_queue_mass": [("big_thud", 1.0)],
 "kangaroo_t1_tape": [("boxing_bell", 4.8)],
 "kangaroo_kick": [("crowd_gasp", 2.6)],
 "six_pct_brag": [("elephant_trumpet", 1.0)],
}

AUDITION_LINE = _s.AUDITION_LINE
