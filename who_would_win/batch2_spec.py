# Production batch 2 (2026-08-27): ten episodes straight from the boards
# — polar_queue, puppies, snail, walmart, gary_football, car, kangaroo,
# romans, triangle, six_pct — plus a single BABIES content-filter probe
# clip (Dawn suspects the filter blocks the episode; one cheap walkout
# clip answers it; the ep ships only if the probe passes).
#
# Formats per the register doctrine: nature/sports doc (polar, puppies,
# triangle, car, kangaroo), psych thriller (snail), epic (romans),
# sports movie w/ broadcast commentary (gary_football), bro-argument w/
# reality cutaway (six_pct, Todd gets a character voice), and NO
# NARRATOR at all for walmart — store muzak wall to wall + one dialogue
# exchange. Board frames are the start frames (boards graduate law).
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import spec as _s
import slate_spec as _v1

MOTION, PHYSICS, NEG = _s.MOTION, _s.PHYSICS, _s.NEG
NOSPEAK = _v1.NOSPEAK

VO_DIR = "vo_b2"
CAST = {
    "ann": _s.CAST["ann"],
    # Todd — provisional bro voice (premade "Josh"); Dawn casts by ear
    "todd": "TxGEqnHWrfWFTfGW9XjX",
}

EP_BED = {
    "polar_queue": "ice", "puppies": "park", "snail": None,
    "walmart": None, "gary_football": "stadium", "car": None,
    "kangaroo": "arena", "romans": "savanna", "triangle": "park",
    "six_pct": "park",
}
EP_BED = {k: v for k, v in EP_BED.items() if v}

MUSIC = {
    "polar_queue": "polar_score", "puppies": "puppies_score",
    "snail": "snail_score", "walmart": "walmart_muzak",
    "gary_football": "football_score", "car": "gorilla_score",
    "kangaroo": "kangaroo_score", "romans": "romans_score",
    "triangle": "acacia_score", "six_pct": "dash_score",
}

# board file -> production frame name (copied by make_batch2_prep.py)
FRAME_SRC = {}          # filled below as episodes are declared

# ----------------------------------------------------------------- casts ----
POLLGUY = ("a confident average American man in his thirties with short "
           "brown hair, wearing a navy polo shirt, jeans and white "
           "sneakers")
MARCUS = ("a tall lean man in a gray baseball cap, olive t-shirt and "
          "dark jeans")
STEVE = ("a muscular man with short dark hair in a fitted gray athletic "
         "t-shirt and black shorts")
COACH = ("a heavyset old football coach with a round jowly face, a "
         "thick gray walrus mustache and heavy black-rimmed glasses, "
         "wearing a team windbreaker and a flat cap")
GARYF = ("a massive silverback gorilla wearing white football shoulder "
         "pads and a dark blue jersey numbered 00")
SHOPPER = ("a determined average man in his thirties in a plain gray "
           "t-shirt and jeans")
LEGIO = ("a Roman legionary in full segmented armor with a large "
         "rectangular red scutum shield")

# ----------------------------------------------------------------- clips ----
# (name, dur, prompt, genre) — start frame = frames_sub/<name>.png; no refs.

def _c(name, prompt, genre="comedy", dur=8):
    return (name, dur, prompt, genre)

CLIPS = [
 # ---- POLAR BEAR vs. MEN, ONE AT A TIME ----
 _c("polar_queue_queue",
    f"{MOTION} {PHYSICS} On bright pack ice, the massive polar bear "
    "sits upright and swats lazily, almost gently, at the first man in "
    "the queue, who leans back out of range like a boxer slipping a "
    "jab and windmills his arms for balance; behind the rope the other "
    "five men in winter coats shuffle and crane their necks. Everyone "
    f"stays on their feet. {NOSPEAK} {NEG}"),
 _c("polar_queue_bored",
    f"{MOTION} {PHYSICS} The massive polar bear lies on its side on "
    "the ice propped on one elbow and, without looking, swats a man in "
    "a winter coat who tumbles backward in a slow harmless somersault "
    "and sits up dazed; behind the rope the waiting men check their "
    "watches and stamp their feet against the cold. Slapstick and "
    f"harmless. {NOSPEAK} {NEG}"),
 _c("polar_queue_hug",
    f"{MOTION} {PHYSICS} The massive polar bear lies curled on the ice "
    "hugging one man in a winter coat to its chest like a body pillow, "
    "eyes closed, breathing slow and serene; the man's face over the "
    "bear's forearm looks resignedly at the camera and he gives a tiny "
    "wave; at the rope one of the waiting men gives him an encouraging "
    f"thumbs up, and the queue slowly begins to tiptoe away. {NOSPEAK} "
    f"{NEG}"),

 # ---- PUPPIES vs. ONE HUMAN ----
 _c("puppies_charge",
    f"{MOTION} {PHYSICS} Eight golden retriever puppies charge across "
    "the sunny lawn toward the fit young man in a t-shirt and shorts, "
    "ears flying, tongues out, tumbling over each other at full "
    "puppy-gallop; the man drops into an exaggerated martial-arts "
    "stance, hands carving slow circles, holding his ground as the "
    f"wave closes. {NOSPEAK} {NEG}"),
 _c("puppies_swarm",
    f"{MOTION} {PHYSICS} The man lies flat on his back on the lawn "
    "completely buried under eight golden retriever puppies that climb "
    "his chest and lick his face relentlessly, tails wagging in a "
    "blur; his arms flail in fake protest and then go limp in "
    f"surrender as he laughs helplessly. {NOSPEAK} {NEG}"),

 # ---- MAN vs. THE IMMORTAL SNAIL ----
 _c("snail_deal",
    f"{MOTION} {PHYSICS} The nervous unshaven man in the hoodie sits "
    "rigid in the penthouse armchair, twisted around to stare at the "
    "front door; his champagne glass trembles; across the marble floor "
    "at the foot of the door, the tiny garden snail advances with "
    "terrible patience, its glistening trail stretching back under the "
    "door. The camera slowly holds. Shot like a horror film. "
    f"{NOSPEAK} {NEG}", "horror"),
 _c("snail_years",
    f"{MOTION} {PHYSICS} The gaunt bearded man in the worn parka jerks "
    "awake on the airport bench, clutching his duffel bag, and scans "
    "the empty night terminal; at the far end of the polished "
    "concourse floor, small and implacable, the tiny garden snail "
    "advances toward him, trail glistening under the fluorescent "
    "lights. He rises and walks away without taking his eyes off it. "
    f"Shot like a horror film. {NOSPEAK} {NEG}", "horror"),

 # ---- $100 AT WALMART vs. ONE ROMAN LEGIONARY (no narrator) ----
 _c("walmart_brief2",
    f"{MOTION} {PHYSICS} Seen from inside the superstore entrance: "
    f"{SHOPPER} reads the taped flyer on the glass door, looks up "
    "through the glass at the distant Roman legionary waiting at "
    "parade rest between the parked cars, looks back at the flyer, "
    "and gives one slow determined nod before pulling a shopping cart "
    "free from the corral. The text on the flyer stays exactly as in "
    f"the start image. {NOSPEAK} {NEG}"),
 _c("walmart_ball",
    f"{MOTION} {PHYSICS} On the dusty Roman battlefield, {SHOPPER} "
    "takes two steps and kicks the soccer ball with all his might "
    "into the armored groin of the legionary at the front of the "
    "shield line; the legionary folds over his shield in slow agony "
    "and the entire shield wall behind him flinches and buckles in "
    "unison, spears wobbling. Slapstick and harmless — dream-sequence "
    f"physics, everyone intact. {NOSPEAK} {NEG}", "epic"),
 _c("walmart_chair",
    f"{MOTION} {PHYSICS} In the store aisle, {SHOPPER} unfolds and "
    "refolds the camp chair with the gravity of a swordsmith testing "
    "a blade, sights along its frame, gives it one practice swing at "
    "arm's length, nods, and lays it carefully in the cart with the "
    "bicycle helmet, air horn and pool noodle; at the end of the "
    "aisle the store employee in the blue vest watches, arms folded, "
    f"and slowly shakes his head. {NOSPEAK} {NEG}"),
 _c("walmart_sneer",
    f"{MOTION} {PHYSICS} In the store aisle, the stranger in the "
    "windbreaker rolls his cart — holding only a baseball bat, a "
    "canister of pepper spray and duct tape — slowly past "
    f"{SHOPPER}'s toy-filled cart; he looks down into it, looks up at "
    "the man, and gives one slow contemptuous shake of the head "
    "before rolling on; the man watches him turn the corner, then "
    "hurries back up the aisle and grabs a baseball bat and a "
    f"canister of his own. {NOSPEAK} {NEG}"),
 _c("walmart_clash",
    f"{MOTION} {PHYSICS} In the golden-hour parking lot, {LEGIO} "
    "advances step by step in perfect textbook form behind his raised "
    f"shield; behind the shopping cart barricade, {SHOPPER} in his "
    "bicycle helmet blasts the air horn — the legionary flinches but "
    "keeps coming — and then the man raises the pepper spray canister "
    "and fires a burst over the top of the shield. The legionary "
    "stops dead, drops his shield, and claps both hands to his face. "
    f"{NOSPEAK} {NEG}", "epic"),
 ("walmart_mace", 8,
  f"{MOTION} {PHYSICS} In the parking lot, the Roman legionary sits "
  "on the asphalt clutching his face with one hand, helmet off, "
  "pointing an accusing finger up as he shouts: \"Dude! You used "
  "REAL mace?! You were supposed to bring a PROP!\" The man in the "
  "bicycle helmet stands over him, holding the spray canister at "
  "arm's length like it might go off again, stammering: \"I didn't "
  "realize! I'm so dumb — are you okay?\" Only these two men speak, "
  "modern casual American voices, there is no narrator and no "
  f"voiceover. {NEG}", "comedy"),

 # ---- GARY, RUNNING BACK (sports movie) ----
 ("gary_football_locker", 8,
  f"{MOTION} {PHYSICS} In the dim locker room, {COACH} crouches face "
  f"to face with {GARYF}, one hand on the gorilla's shoulder pad, and "
  "says quietly, with sincerity: \"They said you don't belong in this "
  "league, son. Show 'em what you're made of.\" The gorilla, deeply "
  "moved, nods slowly, wipes one eye with a huge finger — and "
  "absent-mindedly crushes the football in its other hand completely "
  "flat, like a paper cup. The listening players nod solemnly. Only "
  "the coach speaks, a gravelly weathered American voice; no "
  f"narrator, no voiceover. {NEG}", "comedy"),
 _c("gary_football_wink",
    f"{MOTION} {PHYSICS} Under the stadium floodlights, the "
    "cheerleader catches the eye of {0} standing at the edge of the "
    "field with his helmet under one arm, and winks at him; the "
    "gorilla stares, considers carefully, and winks back — closing "
    "both eyes at once, twice, with total sincerity. She keeps her "
    "smile up. {1} {2}".format(GARYF, NOSPEAK, NEG)),
 _c("gary_football_snap",
    f"{MOTION} {PHYSICS} On the floodlit field, the ball is snapped "
    f"and handed to {GARYF}, who tucks it under one arm and gallops "
    "upfield on three limbs at terrifying speed, sod flying; ahead of "
    "him the rival player in the red jersey plants himself in the gap "
    "and beats his chest twice in taunt. The crowd rises. "
    f"{NOSPEAK} {NEG}", "action"),
 _c("gary_football_maul",
    f"{MOTION} {PHYSICS} The silverback in the number 00 jersey runs "
    "straight through the rival player in the red jersey — the hit "
    "launches the man in a high harmless arc toward his own team's "
    "bench, helmet spinning off separately, while the gorilla "
    "continues into the end zone without breaking stride; three "
    "officials hurl yellow flags and then their own hats into the "
    "air. Slapstick and harmless — the flying player grabs the bench "
    f"awning and dangles, intact and furious. {NOSPEAK} {NEG}",
    "action"),

 # ---- MAN vs. CAR ----
 _c("car_square",
    f"{MOTION} {PHYSICS} In the empty dusk parking lot, the wiry man "
    "in the sleeveless shirt circles the parked silver sedan in a "
    "boxing stance, fists taped and raised, feinting jabs at its "
    "hood, bouncing on his toes, staring it down; the sedan sits "
    f"parked, headlights off, doing nothing whatsoever. {NOSPEAK} "
    f"{NEG}"),
 _c("car_swing",
    f"{MOTION} {PHYSICS} The wiry man throws one tremendous haymaker "
    "into the sedan's hood — then instantly doubles over, clutching "
    "his fist between his knees, and hops in a tight agonized circle "
    "on one foot; the car's alarm chirps once and its hazard lights "
    "flash politely. The hood is unmarked. Slapstick and harmless. "
    f"{NOSPEAK} {NEG}"),

 # ---- MAN vs. KANGAROO, BOXING RULES ----
 _c("kangaroo_square",
    f"{MOTION} {PHYSICS} In the boxing ring under arena lights, the "
    "tall red kangaroo leans back on its tail and fires two quick "
    "jabs with its forepaws; the lean boxer slips both, keeps his "
    "gloves up, and circles sideways with quick careful footwork, "
    "never stepping straight in. The kangaroo's ears track him. "
    f"{NOSPEAK} {NEG}", "action"),
 _c("kangaroo_pivot",
    f"{MOTION} {PHYSICS} The lean boxer darts around behind the tall "
    "red kangaroo in the ring and taps it politely on the back of "
    "the shoulder; the kangaroo's head swivels fully around in "
    "outrage but its planted feet and tail cannot turn, and it hops "
    "in place in a clumsy half-circle, always a beat behind, as the "
    "boxer keeps stepping neatly behind it, tapping the other "
    f"shoulder. {NOSPEAK} {NEG}", "action"),

 # ---- ONE TANK vs. THE ROMAN LEGION ----
 _c("romans_godbeast",
    f"{MOTION} {PHYSICS} On the dusty plain, the full Roman legion "
    "stands in perfect formation behind its wall of red shields, "
    "spears leveled; the single modern battle tank sits fifty paces "
    "away, engine idling with a low rumble, heat shimmering off its "
    "hull; the entire front rank leans back as one man when the "
    f"turret slowly traverses toward them. {NOSPEAK} {NEG}", "epic"),
 _c("romans_ballista",
    f"{MOTION} {PHYSICS} A huge wooden ballista bolt streaks in and "
    "strikes the battle tank's turret dead center — and snaps in two, "
    "the pieces clattering off the untouched armor; behind their red "
    "shields the Roman soldiers stare, and one steps forward to "
    "gesture at the fallen bolt in open disbelief while the tank "
    f"sits unmoved. {NOSPEAK} {NEG}", "epic"),
 _c("romans_night",
    f"{MOTION} {PHYSICS} Night on the plain lit by torches: hundreds "
    "of Roman soldiers dig a great ring-trench around the parked "
    "battle tank, earth flying rhythmically from their spades, "
    "engineers pacing the rim consulting wax tablets; the tank sits "
    "dark and silent in the center like a sleeping animal. "
    f"{NOSPEAK} {NEG}", "epic"),
 _c("romans_fuel",
    f"{MOTION} {PHYSICS} Bright morning: the battle tank sits mired "
    "nose-down in the huge trench, tracks spinning once then "
    "stopping; the two tank crewmen in coveralls climb sheepishly "
    "out of the open hatch with their hands half-raised, and the "
    "Roman soldiers ringing the trench rim lower a rope and hold out "
    f"a wineskin in welcome. {NOSPEAK} {NEG}", "epic"),

 # ---- SNAKE vs. MONGOOSE vs. STEVE ----
 _c("triangle_standoff",
    f"{MOTION} {PHYSICS} In the scrubby backyard, the king cobra "
    "with hood spread and the gray mongoose circle each other in the "
    "dirt, feinting and reversing; three feet away the baffled man "
    "in the polo shirt holds his garden rake like a spear and edges "
    f"slowly backward toward the house. {NOSPEAK} {NEG}"),
 _c("triangle_alliance",
    f"{MOTION} {PHYSICS} The king cobra and the gray mongoose stop "
    "circling and both turn, in eerie unison, to face the man in "
    "the polo shirt; he freezes mid-step, holds the garden rake out "
    "defensively, mouths a silent apology, and backs away faster; "
    "the cobra's hood stays spread and the mongoose rises on its "
    f"hind legs to watch him go. {NOSPEAK} {NEG}"),

 # ---- THE 6% — ONE MAN'S LADDER ----
 _c("six_pct_rat",
    f"{MOTION} {PHYSICS} In the suburban garage, {POLLGUY} stands on "
    "a folding chair pointing triumphantly down at the small brown "
    "rat, flexing his free arm; the rat simply walks away across the "
    "concrete floor without a glance and disappears under the "
    f"workbench. He steps down and raises both fists anyway. "
    f"{NOSPEAK} {NEG}"),
 _c("six_pct_goose2",
    f"{MOTION} {PHYSICS} On the park lawn, the furious Canada goose "
    "beats its huge wings in the face of {0}, driving him stumbling "
    "backward two steps, wings and honking chaos — and then he "
    "lunges, catches it firmly and gently by the base of the neck at "
    "arm's length, turns his face away from the beating wings, and "
    "holds it there, controlled, until the wings slow and stop. He "
    "sets it down and backs away with both palms out. Realistic and "
    "harmless — the goose is unhurt, merely offended. {1} {2}"
    .format(POLLGUY, NOSPEAK, NEG)),
 _c("six_pct_brag",
    f"{MOTION} {PHYSICS} Dream-sequence cutaway on a bright savanna: "
    f"the huge bull elephant lifts {POLLGUY} clean off the ground by "
    "the one arm he has stuck into its trunk and holds him dangling "
    "at eye level, turning him slightly left and right like a "
    "curious shopper inspecting produce; his legs pedal in the air. "
    f"Slapstick and harmless. {NOSPEAK} {NEG}"),
 ("six_pct_shove", 8,
  f"{MOTION} {PHYSICS} At the backyard barbecue at dusk, {MARCUS} "
  f"says flatly \"You're drunk, dude.\" and shoves {POLLGUY} "
  "sideways off his folding lawn chair; the man topples into the "
  "grass keeping his beer perfectly upright and unspilled, lies "
  "there a moment, and says to the sky: \"Well... now I'm not "
  "bloodlusted.\" Only these two men speak, casual American voices; "
  f"no narrator, no voiceover. {NEG}", "comedy"),

 # ---- BABIES content-filter PROBE (one clip; ep ships only if OK) ----
 ("babies_walkout", 8,
  f"{MOTION} {PHYSICS} In the bright padded gymnasium, {STEVE} backs "
  "away from the vast field of crawling babies with both hands "
  "raised, saying \"Nah, dude, I'm not doing this\" — then turns, "
  "cups his hands to his mouth, and shouts cheerfully across the "
  "gym: \"Hey! Has anyone lost a baby? Or, like, a HUNDRED babies?\" "
  "The babies crawl happily after him. Everyone is safe and happy; "
  "he never touches any baby. Only the man speaks, casual American "
  f"voice; no narrator, no voiceover. {NEG}", "comedy"),
]

# -------------------------------------------------------------- assembly ----
EPISODES = {
 "polar_queue": ["polar_queue_t0_title", "polar_queue_queue",
                 "polar_queue_bored", "polar_queue_hug",
                 "polar_queue_z_winner"],
 "puppies": ["puppies_t0_title", "puppies_charge", "puppies_swarm",
             "puppies_z_winner"],
 "snail": ["snail_t0_title", "snail_deal", "snail_years",
           "snail_z_winner"],
 "walmart": ["walmart_t0_title", "walmart_brief2", "walmart_ball",
             "walmart_chair", "walmart_sale", "walmart_sneer",
             "walmart_clash", "walmart_mace", "walmart_z_winner"],
 "gary_football": ["gary_football_t0_title", "gary_football_locker",
                   "gary_football_wink", "gary_football_snap",
                   "gary_football_maul", "gary_football_z_winner"],
 "car": ["car_t0_title", "car_square", "car_swing", "car_z_winner"],
 "kangaroo": ["kangaroo_t0_title", "kangaroo_square", "kangaroo_pivot",
              "kangaroo_z_winner"],
 "romans": ["romans_t0_title", "romans_godbeast", "romans_ballista",
            "romans_night", "romans_fuel", "romans_z_winner"],
 "triangle": ["triangle_t0_title", "triangle_standoff",
              "triangle_alliance", "triangle_z_winner"],
 "six_pct": ["six_pct_t0_title", "six_pct_poll", "six_pct_rat",
             "six_pct_goose2", "six_pct_brag", "six_pct_shove",
             "six_pct_z_winner"],
}
ORDER = [s for ep in EPISODES.values() for s in ep]

STILLS = {}
for _ep in EPISODES:
    STILLS[f"{_ep}_t0_title"] = 3.0
    STILLS[f"{_ep}_z_winner"] = 4.0
STILLS["six_pct_poll"] = 6.0
STILLS["walmart_sale"] = 4.5
STILLS["walmart_z_winner"] = 4.5
STILLS["romans_z_winner"] = 4.5
KB_LOCK = []

# board file -> production frame (make_batch2_prep.py copies these)
FRAME_SRC = {
 **{f"{ep}_t0_title": f"{ep}/t0_title.png" for ep in EPISODES},
 **{f"{ep}_z_winner": f"{ep}/z_winner.png" for ep in EPISODES},
 "polar_queue_queue": "polar_queue/b1_queue.png",
 "polar_queue_bored": "polar_queue/b2_bored.png",
 "polar_queue_hug": "polar_queue/b3_hug.png",
 "puppies_charge": "puppies/b1_charge.png",
 "puppies_swarm": "puppies/b2_swarm.png",
 "snail_deal": "snail/b1_deal.png",
 "snail_years": "snail/b2_years.png",
 "walmart_brief2": "walmart/b1_brief2.png",
 "walmart_ball": "walmart/b2_ball.png",
 "walmart_chair": "walmart/b3_chair.png",
 "walmart_sale": "walmart/b4_sale.png",
 "walmart_sneer": "walmart/b5_sneer.png",
 "walmart_clash": "walmart/b6_clash.png",
 "walmart_mace": "walmart/b7_mace.png",
 "gary_football_locker": "gary_football/b1_locker.png",
 "gary_football_wink": "gary_football/b2_wink.png",
 "gary_football_snap": "gary_football/b3_snap.png",
 "gary_football_maul": "gary_football/b4_maul.png",
 "car_square": "car/b1_square.png",
 "car_swing": "car/b2_swing.png",
 "kangaroo_square": "kangaroo/b1_square.png",
 "kangaroo_pivot": "kangaroo/b2_pivot.png",
 "romans_godbeast": "romans/b1_godbeast.png",
 "romans_ballista": "romans/b2_ballista.png",
 "romans_night": "romans/b3_night.png",
 "romans_fuel": "romans/b4_fuel.png",
 "triangle_standoff": "triangle/b1_standoff.png",
 "triangle_alliance": "triangle/b2_alliance.png",
 "six_pct_poll": "six_pct/b1_poll.png",
 "six_pct_rat": "six_pct/b2_rat.png",
 "six_pct_goose2": "six_pct/b3_goose2.png",
 "six_pct_brag": "six_pct/b4_brag.png",
 "six_pct_shove": "six_pct/b5_shove.png",
 "babies_walkout": "babies/b3_walkout.png",
}

# ------------------------------------------------------------------ lines ----
LINES = {
 "polar_queue_t0_title": [("ann", "WHO. WOULD. WIN.")],
 "polar_queue_queue": [("ann", "One challenger at a time, by agreement "
                               "among the men. The bear has agreed to "
                               "nothing.")],
 "polar_queue_bored": [("ann", "Challenger four. The bear's heart rate "
                               "has not yet risen.")],
 "polar_queue_hug": [("ann", "The bear is resting. It rests holding "
                             "Kevin.")],
 "polar_queue_z_winner": [("ann", "Five challengers withdrew on foot. "
                                  "The sixth withdrew when released.")],

 "puppies_t0_title": [("ann", "WHO. WOULD. WIN.")],
 "puppies_charge": [("ann", "Eight puppies, eleven weeks old. The man "
                            "has trained for years. Nothing has trained "
                            "him for this.")],
 "puppies_swarm": [("ann", "He is down in four seconds. The licking is "
                           "systematic.")],
 "puppies_z_winner": [("ann", "The surrender is total, and mutual. The "
                              "result is not disputed.")],

 "snail_t0_title": [("ann", "WHO. WOULD. WIN.")],
 "snail_deal": [("ann", "The terms: ten million dollars, one immortal "
                        "snail, one metre an hour, forever.")],
 "snail_years": [("ann", "Year nine. He has moved eleven thousand "
                         "times. It has not stopped once.")],
 "snail_z_winner": [("ann", "The snail has never hurried. The snail "
                            "has never stopped.")],

 # walmart: NO narrator anywhere — muzak and the mace exchange carry it
 "walmart_t0_title": [], "walmart_brief2": [], "walmart_ball": [],
 "walmart_chair": [], "walmart_sale": [], "walmart_sneer": [],
 "walmart_clash": [], "walmart_mace": [], "walmart_z_winner": [],

 "gary_football_t0_title": [("ann", "WHO. WOULD. WIN. Friday night "
                                    "lights.")],
 "gary_football_locker": [],      # the coach has this one
 "gary_football_wink": [],        # the score has this one
 "gary_football_snap": [("ann", "Second and goal. They give it to the "
                                "new kid.")],
 "gary_football_maul": [("ann", "What follows is, technically, a "
                                "tackle.")],
 "gary_football_z_winner": [("ann", "Every flag on the field — thrown, "
                                    "and upheld. So is the touchdown.")],

 "car_t0_title": [("ann", "WHO. WOULD. WIN.")],
 "car_square": [("ann", "The man has trained for months. The sedan "
                        "weighs one point four tonnes and cannot be "
                        "intimidated.")],
 "car_swing": [("ann", "The first strike lands. The scoring is "
                       "unambiguous.")],
 "car_z_winner": [("ann", "The car was never aware a bout occurred. "
                          "The man retires for two to eight weeks.")],

 "kangaroo_t0_title": [("ann", "WHO. WOULD. WIN. Boxing rules.")],
 "kangaroo_square": [("ann", "Two metres of red kangaroo: reach, "
                             "power, and a tail to stand on. The man "
                             "brings footwork.")],
 "kangaroo_pivot": [("ann", "A kangaroo's feet cannot step backward. "
                            "The man has gone where the kangaroo "
                            "cannot follow: behind it.")],
 "kangaroo_z_winner": [("ann", "On points, by footwork. The kangaroo "
                               "remains dangerous from every direction "
                               "it can reach.")],

 "romans_t0_title": [("ann", "WHO. WOULD. WIN.")],
 "romans_godbeast": [("ann", "Day one. Five thousand men in bronze "
                             "meet sixty tonnes of steel.")],
 "romans_ballista": [("ann", "The ballista bolt strikes true. The "
                             "legion awaits a result.")],
 "romans_night": [("ann", "Day six. The beast sleeps at night. Rome "
                          "digs.")],
 "romans_fuel": [("ann", "Day nine. The beast has not eaten in nine "
                         "days. Rome knows a siege when it sees one.")],
 "romans_z_winner": [("ann", "Rome cannot defeat the tank, so Rome "
                             "enlists it. This is how Rome answered "
                             "every weapon it ever met.")],

 "triangle_t0_title": [("ann", "WHO. WOULD. WIN.")],
 "triangle_standoff": [("ann", "The mongoose is immune to the venom. "
                               "The cobra is not immune to the "
                               "mongoose. Steve was doing yard work.")],
 "triangle_alliance": [("ann", "The rivalry is two million years old. "
                               "Steve's involvement is eleven seconds "
                               "old. Both parties have noticed him.")],
 "triangle_z_winner": [("ann", "The mongoose wins, as it usually does. "
                               "Steve reaches the door, as he always "
                               "will.")],

 "six_pct_t0_title": [("ann", "WHO. WOULD. WIN.")],
 "six_pct_poll": [("ann", "Six percent of Americans believe they could "
                          "beat a grizzly bear unarmed. Todd believes "
                          "it too. His friend Marcus has questions. "
                          "Tonight: the ladder.")],
 "six_pct_rat": [("ann", "Round one: the rat. The rat declines to "
                         "engage. The judges score it for Todd.")],
 "six_pct_goose2": [("ann", "Round two: the goose. Five full seconds "
                            "of honest doubt. Then Todd finds the "
                            "neck.")],
 "six_pct_brag": [("todd", "Elephant's easy, bro. You just shove your "
                           "arm up the trunk — boom, it can't "
                           "breathe.")],
 "six_pct_shove": [],             # in-clip dialogue
 "six_pct_z_winner": [("ann", "The record will show: rat, goose. The "
                              "rest of the ladder remains "
                              "theoretical.")],
}

VO_AT = {"six_pct_brag": 0.8}
SUBS = {}
MUTE_CLIPS = set()
SFX = {}

AUDITION_LINE = _s.AUDITION_LINE
