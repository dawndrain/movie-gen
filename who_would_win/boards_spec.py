# Storyboards for every un-shot WHO WOULD WIN scenario.
# Each episode: title card + 2-4 beat frames + winner card, plus announcer
# VO lines shown as text on boards.html. Approved episodes graduate to
# spec.py with proper anchors and clip prompts.

STYLE = (
    "Photorealistic live-action footage, shot on a digital cinema camera, "
    "crisp natural light, rich color, deep focus. NOT animation, NOT a "
    "painting, NOT illustration.")

TITLE_STYLE = (
    "Bold cinematic versus-poster art, gritty photorealistic composite, "
    "dramatic lighting, filling the entire frame edge to edge — no border, "
    "no frame, no mat. The poster is split down the middle by a jagged "
    "yellow lightning bolt.")

# The recurring 6%-poll everyman (also usable elsewhere once cast)
POLLGUY = ("a confident average American man in his thirties with short "
           "brown hair, wearing a navy polo shirt, jeans and white sneakers")
ORCA = ("a huge black-and-white orca killer whale with a tall dorsal fin "
        "and a white eye patch")

# ep -> dict(title_sub, left, right, beats=[(slug, vo, desc)...],
#            winner=(vo, text, desc))
EPISODES = {
 "tarzan": dict(
  title_sub="GORILLAS + TARZAN vs. TIGER",
  left="three massive silverback gorillas standing together, and a muscular "
       "long-haired wild man in a leather loincloth mid-yell",
  right="a huge Bengal tiger mid-snarl, fangs bared",
  beats=[
   ("standoff", "Three gorillas, four hundred pounds each. One tiger — "
    "the only cat that hunts apes. Between them: a man raised by apes.",
    "In a sunlit jungle clearing, three massive silverback gorillas stand "
    "in a loose wall, knuckles planted, facing a huge Bengal tiger that "
    "paces low in the grass twenty feet away. Between them, a muscular "
    "long-haired wild man in a leather loincloth beats his chest, mouth "
    "open mid-yell. Exactly three gorillas, one tiger, one man."),
   ("vine", "Tarzan commits to the high ground.",
    "The huge Bengal tiger and the three silverback gorillas all sit in "
    "the grass watching, heads tilted, as the wild man in the leather "
    "loincloth swings past above them on a jungle vine, mid-arc, legs "
    "flailing, clearly having misjudged the swing. Exactly three "
    "gorillas, one tiger, one man."),
  ],
  winner=("Ambush hunters do not fight fair fights. The tiger withdraws. "
   "The gorillas keep the man.",
   "WINNER: NOBODY",
   "The three silverback gorillas sit in a circle around the wild man in "
   "the leather loincloth, grooming his long hair with careful fingers; "
   "in the far background the Bengal tiger walks away down the jungle "
   "path, tail low. Giant distressed yellow block letters across the "
   "bottom read: WINNER: NOBODY.")),

 "tiger_elephant": dict(
  title_sub="TIGERS vs. ELEPHANT",
  left="two Bengal tigers crouched low, stalking",
  right="a huge African bull elephant with wide ears spread, trunk raised",
  beats=[
   ("stalk", "Two tigers can take a young elephant in the dark. This one "
    "is neither young, nor in the dark, nor — as yet — aware of them.",
    "On a dusty savanna at golden hour, two Bengal tigers crouch low in "
    "the yellow grass, mid-stalk, creeping toward a huge bull elephant "
    "that stands facing them, calmly spraying dust over its own back "
    "with its trunk, unbothered. Exactly two tigers and one elephant."),
   ("trumpet", "Six tonnes, at forty kilometres an hour.",
    "The huge bull elephant charges at full speed toward the camera, "
    "ears flat, trunk curled, dust exploding from its feet; in the "
    "foreground the two Bengal tigers sprint away from it in opposite "
    "directions, ears pinned back, bellies low. Exactly two tigers and "
    "one elephant."),
  ],
  winner=("No tiger has ever brought down a healthy adult elephant. "
   "Tonight did not change that.",
   "WINNER: THE ELEPHANT",
   "The huge bull elephant stands center frame calmly eating from an "
   "acacia branch; far behind it, the two Bengal tigers sit side by "
   "side at a distance like two scolded house cats, looking away. "
   "Giant distressed yellow block letters across the bottom read: "
   "WINNER: THE ELEPHANT.")),

 "acacia": dict(
  title_sub="ELEPHANT vs. A TREE (AND ITS ANTS)",
  left="a huge African bull elephant reaching its trunk toward branches",
  right="a lone flat-topped whistling-thorn acacia tree, tiny ants "
        "swarming along its branches in close-up inset style",
  beats=[
   ("tape", "Six tonnes of African elephant. One acacia tree — and the "
    "hundred thousand ants that live inside it.",
    "TALE OF THE TAPE stat card (produced — see the film)."),
   ("bite", "He can strip this tree in an afternoon. The colony has "
    "perhaps eight seconds to change his mind.",
    "On a bright Kenyan savanna, a huge bull elephant wraps its trunk "
    "around a branch of a lone flat-topped whistling-thorn acacia tree "
    "and pulls a mouthful of leaves toward its open mouth. On the "
    "branch, a dense stream of tiny black ants pours toward the trunk. "
    "One elephant, one tree."),
   ("climb", "They go for the trunk.",
    "Extreme close-up: the ant column streams up the elephant's "
    "trunk in an unbroken climbing line (produced)."),
   ("hot", "That is the most sensitive skin in the animal kingdom. "
    '[SUBTITLE, over the trumpeting: "Hot. Hot. HOT."]',
    "The huge bull elephant rears back from the acacia tree mid-panic, "
    "eyes wide, mouth open, trunk flailing high like a man who has "
    "bitten a ghost pepper, dust flying as it stumbles backward. One "
    "elephant, one tree."),
   ("water", "He will drink for an hour. He will not come back.",
    "The huge bull elephant stands chest-deep in a muddy waterhole, "
    "spraying water directly into its own open mouth with its trunk, "
    "eyes still wide, while the lone acacia tree stands untouched on "
    "the horizon behind it. One elephant, one tree."),
  ],
  winner=("The acacia stands — as it has, against elephants, for a "
   "million years.",
   "WINNER: THE TREE",
   "The lone flat-topped whistling-thorn acacia tree stands in golden "
   "evening light, completely intact; far in the background the bull "
   "elephant eats grass instead, facing away from it sulkily. Giant "
   "distressed yellow block letters across the bottom read: WINNER: "
   "THE TREE.")),

 "gray_whales": dict(
  title_sub="ORCAS vs. GRAY WHALES",
  left=f"three orcas — {ORCA} — cutting through the surface in formation",
  right="two huge barnacle-crusted gray whales, a mother and her calf",
  beats=[
   ("tape", "The orca: apex predator of every ocean on Earth. The "
    "gray whale: forty tonnes of mother. The whalers had another "
    "name for her... the devil fish.",
    "TALE OF THE TAPE stat card (produced — see the film)."),
   ("transit", "The pod is not hunting. It does not matter. To a "
    "mother, an orca is never not hunting.",
    f"Three orcas ({ORCA}) pass in single file, clearly in transit; "
    "in the foreground the gray whale mother rolls defensively, "
    "lifting her calf onto her back (produced)."),
   ("circle", "She circles: always turning, always between the calf "
    "and the fins.",
    "The mother swims a tight protective circle around her calf at "
    "the surface, the pod holding at a distance (produced)."),
   ("ring", "Her answer is chemical. And comprehensive.",
    "Underwater shot: the huge barnacle-crusted gray whale mother and "
    "her calf spiral tightly while an enormous billowing brown-green "
    "cloud spreads through the blue water around the three recoiling "
    "orcas, their white patches visible through the murk as they veer "
    "away. Exactly three orcas, two gray whales."),
  ],
  winner=("Ten thousand miles a year, twenty years running. She has "
   "never lost a calf.",
   "WINNER: THE WHALES",
   "Calm ocean surface at sunset: the gray whale mother and calf swim "
   "peacefully side by side, blowholes misting; far behind them three "
   "tall orca dorsal fins retreat toward the horizon. Giant distressed "
   "yellow block letters across the bottom read: WINNER: THE WHALES.")),

 "orca_jaws": dict(
  title_sub="ORCA vs. GREAT WHITE",
  left="a massive great white shark rising open-mouthed from dark water",
  right=ORCA,
  beats=[
   ("jaws", "For sixty million years, nothing in the ocean has hunted "
    "the great white shark.",
    "Dark ocean at dusk, low over the water like a horror film: the "
    "huge dorsal fin of a great white shark cuts the surface toward "
    "the camera, a seal colony panicking on rocks behind. One shark, "
    "nothing else visible."),
   ("flip", "Upside down, a shark simply stops moving. It is called "
    "tonic immobility. The orca knows.",
    f"A single orca ({ORCA}) surges up beneath the great white shark "
    "and flips it belly-up at the surface in a burst of spray, holding "
    "it upside down almost politely, the shark hanging limp and "
    "tranquil. One orca, one shark."),
  ],
  winner=("In 2009, off the Farallon Islands, every great white left "
   "the same afternoon. They did not come back that season.",
   "WINNER: THE ORCA",
   "A wide sunset ocean, completely empty of sharks: one orca dorsal "
   "fin cruises calmly in the foreground while dozens of tiny great "
   "white shark fins flee in a line toward the far horizon like "
   "commuters. Giant distressed yellow block letters across the "
   "bottom read: WINNER: THE ORCA.")),

 "orca_elephant": dict(
  title_sub="ORCA vs. ELEPHANT — HOME AND AWAY",
  left="a huge African bull elephant standing chest-deep in the sea",
  right=ORCA,
  beats=[
   ("water", "Leg one, at sea. The elephant can swim. The orca decides "
    "for how long.",
    f"A huge bull elephant swims gamely in open blue ocean, trunk up "
    f"like a snorkel, while an orca ({ORCA}) circles it with its tall "
    "dorsal fin slicing the surface. One elephant, one orca."),
   ("land", "Leg two, on grass. An orca ashore cannot breathe under its "
    "own weight. The elephant is in no hurry.",
    f"On a wide green coastal meadow, the orca ({ORCA}) lies beached "
    "and helpless on the grass, flippers flapping uselessly, while the "
    "huge bull elephant stands over it, one forefoot resting gently on "
    "the orca's side like a footballer posing with the ball. One "
    "elephant, one orca."),
   ("feast", "By evening, every animal the orca ever wronged has found "
    "the beach.",
    "On the coastal meadow, the beached orca is surrounded in a polite "
    "queue: a grizzly bear wearing a race bib numbered 4, a silverback "
    "gorilla, two Bengal tigers, and — at the very front of the queue "
    "— a huddle of fluffy white baby seals, flippering up the grass "
    "with terrible patience. Each animal appears exactly once."),
  ],
  winner=("The away leg to the sea. The home leg to the land. The "
   "banquet — to the baby seals.",
   "WINNER: TEAM LAND",
   "The meadow at sunset: the fluffy white baby seals lounge draped "
   "over the beached orca like it is furniture, one of them gnawing "
   "contentedly on the tip of its dorsal fin like a teething toy, "
   "while the elephant, the grizzly in its race bib and the "
   "silverback stand in a proud team line-up behind. The orca's "
   "expression is that of an apex predator reconsidering its life. "
   "Giant distressed yellow block letters across the bottom read: "
   "WINNER: TEAM LAND.")),

 "bacteria": dict(
  title_sub="BACTERIA vs. BLUE WHALE",
  left="a glowing microscope view of rod-shaped bacteria dividing",
  right="a majestic blue whale underwater, sunbeams through the water",
  beats=[
   ("scale", "Two hundred tonnes of whale. Two micrometres of "
    "challenger. The largest weight differential in the history of "
    "combat.",
    "Split-screen composite: on the left, a majestic blue whale glides "
    "through sunlit ocean; on the right, an extreme microscope view of "
    "glowing rod-shaped bacteria, one of them mid-division. No people."),
   ("sniffle", "Day twelve. The challenger has doubled every twenty "
    "minutes. The whale has a temperature.",
    "The huge blue whale lies listless near the ocean surface, "
    "surrounded by concerned pilot fish, its blowhole spray weak and "
    "crooked, its eye half-closed, unmistakably a two-hundred-ton "
    "animal feeling sorry for itself. No people."),
  ],
  winner=("The biggest upset in history happens several trillion times "
   "a day.",
   "WINNER: BACTERIA",
   "The glowing microscope view fills the frame: victorious rod-shaped "
   "bacteria arranged in a dense colony that coincidentally forms the "
   "rough shape of a tiny whale. Giant distressed yellow block letters "
   "across the bottom read: WINNER: BACTERIA.")),

 "shrimp_whale": dict(
  title_sub="KRILL vs. BLUE WHALE",
  left="a dense glittering swarm of pink krill shrimp underwater",
  right="a blue whale lunging open-mouthed through the water",
  beats=[
   ("lunge", "Forty million krill a day feed this whale. Today, the "
    "krill stop running.",
    "A blue whale lunges open-mouthed through a dense glittering cloud "
    "of pink krill, throat pleats ballooning, krill scattering in "
    "silver spirals. No people."),
   ("math", "Half a trillion krill outweigh her two to one. No one has "
    "ever tested this.",
    "A dramatic sports-broadcast style graphic panel floating over "
    "dark water: a huge glowing headline reads HOW MANY KRILL TO BEAT "
    "ONE WHALE?, below it a bar chart comparing one tiny krill "
    "silhouette to a whale silhouette, and a huge number reads "
    "500,000,000,000. Clean legible broadcast typography."),
  ],
  winner=("At half a trillion, the krill simply become the ocean. The "
   "whale swims on, through dinner.",
   "WINNER: DRAW (NUTRITIONAL)",
   "The blue whale swims contentedly through an endless pink galaxy of "
   "krill stretching to the horizon underwater, both parties visibly "
   "at peace with the arrangement. Giant distressed yellow block "
   "letters across the bottom read: WINNER: EVERYONE, SOMEHOW.")),

 "polar_queue": dict(
  title_sub="POLAR BEAR vs. MEN (ONE AT A TIME)",
  left="six ordinary men in winter coats queueing in the snow",
  right="a massive polar bear sitting upright on pack ice",
  beats=[
   ("queue", "One challenger at a time, by agreement among the men. "
    "The bear has agreed to nothing.",
    "On bright pack ice, six ordinary men in mismatched winter coats "
    "stand in a neat single-file queue behind a rope barrier; at the "
    "front, a massive polar bear sits upright, one paw raised "
    "mid-swipe at the first man, who leans back out of range. Exactly "
    "six men and one bear."),
   ("bored", "Challenger four. The bear's heart rate has not yet "
    "risen.",
    "The massive polar bear lies on its side on the ice propped on one "
    "elbow, swatting lazily without looking at a man in a winter coat "
    "who is mid-tumble backward; behind the rope, the remaining men "
    "check their watches. Exactly six men and one bear."),
   ("hug", "The bear is resting. It rests holding Kevin.",
    "The massive polar bear lies curled on the ice hugging one man in "
    "a winter coat to its chest like a body pillow, eyes closed, "
    "serene; the man's face is visible over the bear's forearm, "
    "resigned; the remaining men at the rope lean in, one giving him "
    "an encouraging thumbs up. Exactly six men and one bear."),
  ],
  winner=("Five challengers withdrew on foot. The sixth withdrew when "
   "released.",
   "WINNER: THE BEAR",
   "The polar bear sleeps flat on its back on the ice in blissful "
   "starfish pose; the six men tiptoe away in single file across the "
   "ice behind it, Kevin last, straightening his flattened coat. Giant "
   "distressed yellow block letters across the bottom read: WINNER: "
   "THE BEAR.")),

 "puppies": dict(
  title_sub="PUPPIES vs. ONE HUMAN",
  left="a wave of eight golden retriever puppies mid-charge on a lawn",
  right="a fit young man in a t-shirt and shorts in a heroic fight stance",
  beats=[
   ("charge", "Eight puppies, eleven weeks old. The man has trained "
    "for years. Nothing has trained him for this.",
    "On a sunny backyard lawn, eight golden retriever puppies charge "
    "toward the camera in a loose wave, ears flying, tongues out; "
    "facing them a fit young man in a t-shirt and shorts drops into an "
    "exaggerated martial-arts stance. Exactly eight puppies, one man."),
   ("swarm", "He is down in four seconds. The licking is systematic.",
    "The man lies flat on his back on the lawn completely buried under "
    "eight golden retriever puppies climbing his chest and licking his "
    "face, his arms flailing in fake protest, laughing helplessly. "
    "Exactly eight puppies, one man."),
  ],
  winner=("The surrender is total, and mutual. The result is not "
   "disputed.",
   "WINNER: THE PUPPIES",
   "The man lies defeated and beaming on the lawn, all eight puppies "
   "asleep in a pile on his chest, one puppy on his forehead like a "
   "tiny hat. Giant distressed yellow block letters across the bottom "
   "read: WINNER: THE PUPPIES.")),

 "babies": dict(
  title_sub="ONE MAN vs. ONE HUNDRED BABIES",
  left="a vast field of a hundred babies in diapers crawling across a "
       "padded gym floor",
  right="a muscular man in gym clothes standing with crossed arms",
  beats=[
   ("tape2", 'ANN: "Steve. Six foot two, two hundred and ten pounds, '
    'a purple belt in Brazilian jiu-jitsu. The field: one hundred '
    'babies — combined weight, one Steve." STEVE, over him, to '
    'off-camera: "I\'m not going to hit a fucking baby." ANN, without '
    'pausing: "Steve has trained for eight years."',
    "In a bright padded gymnasium, a muscular man in gym clothes "
    "stands half-turned toward the camera mid-objection, palms up, "
    "while behind him a vast field of a hundred babies in diapers "
    "crawls toward him from wall to wall. One man, many babies."),
   ("gas2", "[The babies begin to cry — and then, in perfect unison, "
    "to fill their diapers. No narration: for one long beat, Steve's "
    "face does the considering.]",
    "Close on the muscular man: nose pinched, eyes narrowed, gaze "
    "flicking across the crawling field in genuine calculation — a "
    "man actually running the numbers — while the hundred babies "
    "wail around his ankles, faces screwed up mid-cry. One man, many "
    "babies."),
   ("walkout", 'STEVE, hands raised, backing away: "Nah. Dude, come '
    'on. I\'m not doing this." Then, walking off, hands cupped to his '
    'mouth: "Hey! Has anyone lost a baby?! Or, like — a HUNDRED '
    'babies?!"',
    "The muscular man strides away across the gym mats, both hands "
    "cupped to his mouth mid-shout, while the hundred babies crawl "
    "after him in a vast determined wedge, the leaders at his heels. "
    "One man, many babies."),
  ],
  winner=("The babies remain undefeated. No man has ever engaged.",
   "WINNER: THE BABIES",
   "The muscular man sits cross-legged at the center of the gym mats "
   "in cheerful surrender, both hands raised, while the hundred happy "
   "babies sit in a vast ring around him like a victorious army "
   "encamped, the nearest one holding his water bottle aloft like a "
   "captured standard. Giant distressed yellow block letters across "
   "the bottom read: WINNER: THE BABIES.")),

 "snail": dict(
  title_sub="MAN vs. THE IMMORTAL SNAIL",
  left="an ordinary garden snail on wet asphalt, glistening",
  right="a nervous unshaven man in a hoodie glancing over his shoulder",
  beats=[
   ("deal", "The terms: ten million dollars, one immortal snail, one "
    "metre an hour, forever.",
    "A nervous unshaven man in a hoodie sits in a luxurious penthouse "
    "armchair surrounded by shopping bags and a champagne bucket, but "
    "he is twisted around to stare at the front door, haunted; on the "
    "doormat far across the room, a single tiny garden snail has just "
    "crossed the threshold. One man, one snail."),
   ("years", "Year nine. He has moved eleven thousand times. It has "
    "not stopped once.",
    "The same man, now bearded and gaunt in a worn parka, sleeps "
    "upright on a bench in an empty airport terminal at night, "
    "clutching a duffel bag; in the foreground, on the polished floor "
    "at the far end of the concourse, the tiny garden snail advances, "
    "a long glistening trail behind it. One man, one snail."),
  ],
  winner=("The snail has never hurried. The snail has never stopped.",
   "WINNER: PENDING (THE SNAIL IS PATIENT)",
   "Extreme close-up of the tiny garden snail mid-stride on wet "
   "asphalt at dawn, shot like a war hero, dew glinting on its shell, "
   "endless empty highway stretching ahead of it. Giant distressed "
   "yellow block letters across the bottom read: THE SNAIL IS "
   "PATIENT.")),

 "kangaroo": dict(
  title_sub="MAN vs. KANGAROO — BOXING RULES",
  left="a lean shirtless man in boxing gloves and shorts",
  right="a tall muscular red kangaroo standing upright in a boxing ring",
  beats=[
   ("square", "Two metres of red kangaroo: reach, power, and a tail to "
    "stand on. The man brings footwork.",
    "In a proper boxing ring under arena lights, a tall muscular red "
    "kangaroo stands upright in the center, leaning back on its tail, "
    "forepaws raised, while a lean man in boxing gloves and shorts "
    "circles it sideways with careful footwork. One man, one "
    "kangaroo, empty arena seats."),
   ("pivot", "A kangaroo's feet cannot step backward. The man has gone "
    "where the kangaroo cannot follow: behind it.",
    "The lean boxer stands directly behind the tall red kangaroo in "
    "the ring, tapping it politely on the back of the shoulder; the "
    "kangaroo's head is swiveled fully around in outrage while its "
    "body still faces the wrong way, feet planted, unable to turn. "
    "One man, one kangaroo."),
  ],
  winner=("On points, by footwork. The kangaroo remains dangerous from "
   "every direction it can reach.",
   "WINNER: THE MAN (ON POINTS)",
   "The lean boxer stands on the ring ropes with both gloves raised in "
   "victory; the red kangaroo sits slumped on its tail in the corner "
   "on a tiny stool while a referee fans it with a towel. Giant "
   "distressed yellow block letters across the bottom read: WINNER: "
   "THE MAN. Smaller white letters read: BY FOOTWORK.")),

 "romans": dict(
  title_sub="ONE TANK vs. THE ROMAN LEGION",
  left="a full Roman legion in gleaming armor with shields and standards",
  right="a single modern main battle tank on a dusty plain",
  beats=[
   ("godbeast", "Day one. Five thousand men in bronze meet sixty "
    "tonnes of steel.",
    "On a dusty ancient plain, a full Roman legion in gleaming segmented "
    "armor stands in perfect formation behind a wall of red shields, "
    "spears leveled, facing a single modern main battle tank parked "
    "fifty paces away; the front rank leans back as one man."),
   ("ballista", "The ballista bolt strikes true. The legion awaits a "
    "result.",
    "Close on the modern battle tank's turret: a huge wooden ballista "
    "bolt lies snapped in two pieces on the ground beside its track; "
    "Roman soldiers peer from behind their red shields at the "
    "untouched armor, one soldier gesturing at the bolt in disbelief."),
   ("night", "Day six. The beast sleeps at night. Rome digs.",
    "Night on the plain lit by torches: hundreds of Roman soldiers dig "
    "an enormous trench in a ring around the parked battle tank, earth "
    "flying, engineers consulting wax tablets; the tank sits dark and "
    "silent in the center like a sleeping animal."),
   ("fuel", "Day nine. The beast has not eaten in nine days. Rome "
    "knows a siege when it sees one.",
    "Bright morning: the battle tank sits mired nose-down in the huge "
    "trench, and two sheepish modern tank crewmen in coveralls climb "
    "out of the open hatch with their hands half-raised while Roman "
    "soldiers on the trench rim offer them a rope and a wineskin."),
  ],
  winner=("Rome cannot defeat the tank, so Rome enlists it. This is "
   "how Rome answered every weapon it ever met.",
   "WINNER: ROME (BY PAPERWORK)",
   "Triumphant procession through Roman streets: the battle tank rolls "
   "on a huge flower-garlanded wooden cart pulled by oxen, the two "
   "crewmen in coveralls riding on top wearing laurel wreaths and "
   "waving awkwardly, legionaries marching alongside. Giant "
   "distressed yellow block letters across the bottom read: WINNER: "
   "ROME.")),

 "triangle": dict(
  title_sub="SNAKE vs. MONGOOSE vs. STEVE",
  left="a coiled king cobra with hood spread, and a poised gray mongoose",
  right="a baffled ordinary man in a polo shirt holding a garden rake",
  beats=[
   ("standoff", "The mongoose is largely immune to the venom. The "
    "cobra is not immune to the mongoose. Steve was doing yard work.",
    "In a scrubby backyard, a king cobra with hood spread and a poised "
    "gray mongoose circle each other on the dirt; three feet away an "
    "ordinary baffled man in a polo shirt holds a garden rake like a "
    "spear, clearly uninvited to this. One snake, one mongoose, one "
    "man."),
   ("alliance", "The rivalry is two million years old. Steve's "
    "involvement is eleven seconds old. Both parties have noticed "
    "him.",
    "The king cobra and the gray mongoose stand side by side, both "
    "turned to face the man in the polo shirt, who backs away holding "
    "the garden rake defensively, mouthing an apology. One snake, one "
    "mongoose, one man."),
  ],
  winner=("The mongoose wins, as it usually does. Steve reaches the "
   "door, as he always will.",
   "WINNER: THE MONGOOSE (STEVE: HONORABLE MENTION)",
   "The gray mongoose stands proudly on the defeated cobra's coils "
   "like a hunter posing on a hilltop; in the background Steve peers "
   "out from behind a screen door, rake still in hand. Giant "
   "distressed yellow block letters across the bottom read: WINNER: "
   "THE MONGOOSE.")),

 "six_pct": dict(
  title_sub="THE 6% — ONE MAN'S LADDER",
  left=POLLGUY,
  right="a collage of a rat, a goose, a medium dog, an eagle and a "
        "grizzly bear arranged as an ascending ladder",
  beats=[
   ("poll", "Six percent of Americans believe they could beat a "
    "grizzly bear unarmed. Todd believes it too. His friend Marcus "
    "has questions. Tonight: the ladder.",
    f"A clean sports-broadcast graphic: {POLLGUY} stands confidently "
    "with arms crossed next to a huge glowing poll chart headlined "
    "COULD YOU BEAT IT IN A FIGHT? with bars reading RAT 72%, GOOSE "
    "61%, DOG 49%, EAGLE 30%, GRIZZLY 6%. Clean legible broadcast "
    "typography, one man."),
   ("rat", "Round one: the rat. The rat declines to engage. The "
    "judges score it for Todd.",
    f"In a suburban garage, {POLLGUY} stands on a chair pointing "
    "triumphantly down at a small brown rat that is simply walking "
    "away from him across the floor, unbothered. One man, one rat."),
   ("goose2", "Round two: the goose. Ten pounds of fury against two "
    "hundred of Todd — and for five seconds, honest doubt. Then Todd "
    "finds the neck.",
    f"On a park lawn, {POLLGUY} stands with one arm extended, firmly "
    "and gently gripping a furious Canada goose by the base of the "
    "neck at arm's length, his face turned away from its beating "
    "wings — controlled, credible, a man actually winning. His shirt "
    "is wrecked and his hair chaotic: the doubt came first. One man, "
    "one goose."),
   ("brag", 'TODD, to his friend, beer in hand: "Elephant\'s EASY, '
    'bro. You shove your arm up the trunk — boom, it can\'t breathe." '
    "[Cutaway, as he speaks, of how it would actually go: the "
    "elephant simply lifts Todd off the ground by that arm and holds "
    "him at eye level, mildly curious.]",
    f"Fantasy cutaway on a bright savanna: a huge bull elephant holds "
    f"{POLLGUY} dangling one-armed in the curl of its trunk, feet "
    "kicking above the grass, at exact eye level, examining him with "
    "mild curiosity. One man, one elephant."),
   ("shove", 'MARCUS, shoving him off his lawn chair: "You\'re drunk, '
    'dude." TODD, from the grass, beer upright and unspilled: '
    '"...Well. NOW I\'m not bloodlusted."',
    f"A backyard barbecue at dusk: {POLLGUY} is caught mid-topple "
    "sideways off a folding lawn chair, keeping his beer perfectly "
    "level, while a tall friend in a baseball cap stands over him "
    "mid-shove with a deadpan expression. Two men."),
  ],
  winner=("The record will show: rat, goose. The rest of the ladder "
   "remains theoretical.",
   "WINNER: TODD (THROUGH GOOSE)",
   f"{POLLGUY} lies flat on his back on the lawn beside the tipped "
   "chair, beer still held upright, free fist raised in triumph; the "
   "Canada goose stands on his chest, at ease, like a conquered but "
   "unbothered summit. Giant distressed yellow block letters across "
   "the bottom read: WINNER: TODD. Smaller clean white letters read: "
   "THROUGH GOOSE.")),

 "duck_horses": dict(
  title_sub="100 DUCK-SIZED HORSES vs. 1 HORSE-SIZED DUCK",
  left="a flowing herd of a hundred tiny horses each the size of a duck",
  right="a single colossal mallard duck the size of a draft horse",
  beats=[
   ("tape", "A hundred horses the size of ducks. One duck the size of "
    "a horse. He has agreed to fight both.",
    "TALE OF THE TAPE stat card (produced — see the film)."),
   ("habitat", "The duck-sized horse is native to the living rooms of "
    "North America, where the herds graze at dawn.",
    "House-hippo-style habitat beat: the herd grazing a living-room "
    "carpet at dawn, resigned golden retriever on the sofa "
    "(produced)."),
   ("tiny", "The herd is intact, and committed. Each hoof lands with "
    "the force of a firm handshake.",
    "In a suburban park, a man in a rugby shirt stands knee-deep in a "
    "flowing herd of a hundred tiny horses, each the size of a duck, "
    "galloping around and over his shoes in a circling river of tiny "
    "manes; he holds one tiny rearing horse at arm's length, "
    "overwhelmed. One man, many tiny horses."),
   ("bigduck", "The duck is a different proposition. Drakes fear "
    "nothing, remember everything — and are, technically, dinosaurs.",
    "On the same park lawn, the man in the rugby shirt sprints "
    "directly toward the camera, mouth open in a scream, pursued by a "
    "single colossal mallard duck the size of a draft horse, its bill "
    "open mid-honk, wings half-spread, gaining on him. One man, one "
    "enormous duck."),
  ],
  winner=("The man clears the fence at a personal best. The decision "
   "is unanimous.",
   "WINNER: THE DUCK",
   "The colossal mallard duck sits contentedly on top of the man, who "
   "lies face-down and flattened on the park lawn like a folded "
   "deckchair, giving a weak thumbs up; the hundred tiny horses "
   "watch from a respectful distance in a semicircle. Giant "
   "distressed yellow block letters across the bottom read: WINNER: "
   "THE DUCK.")),

 "orca_seals": dict(
  title_sub="ORCAS vs. BABY SEALS (AND FRIENDS)",
  left=f"two orcas — {ORCA} — spy-hopping menacingly",
  right="a huddle of fluffy white baby seals on an ice floe",
  beats=[
   ("menace", "Seal pups, four days old. For the pod, this is not a "
    "fight. It is lunch.",
    f"Two orcas ({ORCA}) spy-hop side by side out of gray water beside "
    "a small ice floe crowded with fluffy white baby seals, who huddle "
    "together, enormous black eyes wide. Two orcas, several baby "
    "seals, no other animals."),
   ("cavalry", "Gray whales answer, from miles away, the sound of any "
    "small mammal in distress. Whose it is has never mattered. "
    '[SUBTITLE over the orca whistle: "Come on. This again."]',
    "The two orcas turn from the seal floe to face the open sea, where "
    "two enormous barnacle-crusted gray whales surge toward them side "
    "by side through the swell like arriving cavalry, bow-waves "
    "breaking over their heads. Two orcas, two whales, the seal floe "
    "in the foreground."),
  ],
  winner=("The seals never learn who saved them. The whales do not "
   "stay to be thanked.",
   "WINNER: THE BABYSITTERS",
   "The baby seals lounge on their floe in perfect safety while the "
   "two gray whales float protectively on either side like parked "
   "buses; the orcas' dorsal fins shrink toward the horizon. Giant "
   "distressed yellow block letters across the bottom read: WINNER: "
   "THE BABYSITTERS.")),

 "rabid_kid": dict(
  title_sub="ONE HOUSE vs. ONE FERAL TEN-YEAR-OLD PER DAY",
  left="a tidy suburban house with a white picket fence",
  right="a wild-eyed ten-year-old boy in a backwards cap mid-sprint",
  beats=[
   ("day1", "One fortified house. One feral ten-year-old per day. The "
    "homeowner believes preparation matters.",
    "A tidy suburban living room fortified like a bunker: furniture "
    "stacked into barricades, sofa cushions taped to the walls; a "
    "wild-eyed ten-year-old boy in a backwards cap bursts through the "
    "front door mid-leap, backpack flying, while the homeowner in a "
    "cardigan braces behind the barricade holding a couch cushion as "
    "a shield. One man, one child."),
   ("day5", "Day five. The fortifications hold. Nothing else does.",
    "The same living room in ruins: curtains down, a lamp in the "
    "fishtank, cereal everywhere; the homeowner in the torn cardigan "
    "kneels amid the wreckage while the ten-year-old in the backwards "
    "cap rides the vacuum cleaner down the staircase mid-whoop. One "
    "man, one child."),
  ],
  winner=("The child was never once touched. Children never are. The "
   "house is sold as-is.",
   "WINNER: THE TEN-YEAR-OLDS (UNDEFEATED)",
   "The homeowner stands in his front yard before the wrecked house, "
   "hair wild, holding a FOR SALE BY OWNER sign he has clearly just "
   "hammered in; at the end of the street, silhouetted like gunslingers "
   "at high noon, tomorrow's ten-year-old waits on a bmx bike. Giant "
   "distressed yellow block letters across the bottom read: WINNER: "
   "THE TEN-YEAR-OLDS.")),

 "persistence": dict(
  title_sub="MAN vs. ANTELOPE — THE PERSISTENCE HUNT",
  left="a lean long-distance runner in shorts jogging steadily, calm",
  right="a magnificent kudu antelope glancing back over its shoulder, "
        "wide-eyed",
  beats=[
   ("tape", "The kudu: sixty miles an hour. The man: eleven. But a "
    "kudu cannot sweat — and a man does almost nothing else.",
    "TALE OF THE TAPE stat card (produced — see the film)."),
   ("horror1", "Two hours in. The kudu has sprinted eleven times. The "
    "man has not sprinted once. He is still coming.",
    "Golden savanna shot framed like a horror film: in the foreground "
    "a magnificent kudu antelope pants heavily in the shade of a "
    "thorn tree, flanks heaving, looking back over its shoulder; far "
    "behind it on the heat-shimmering horizon, a lean human runner "
    "jogs toward it, unhurried, perfectly upright. One antelope, one "
    "man."),
   ("pov", "He does not chase. He follows.",
    "Framed between the kudu's own horns: the runner approaching "
    "dead center through the heat shimmer, slasher-framed "
    "(produced)."),
   ("horror2", "The kudu's heart: two hundred beats a minute. The "
    "man's: one hundred and ten. He has stopped for water.",
    "Extreme close-up of the kudu antelope's rolling terrified eye; "
    "reflected in the eye and framed between its horns in the "
    "background, the runner has stopped on a rise to calmly drink "
    "from a water bottle, silhouetted against the sun like a slasher "
    "villain. One antelope, one man."),
  ],
  winner=("Nothing on the savanna outruns him. Nothing yet has "
   "outlasted him.",
   "WINNER: THE MAN (EVENTUALLY, ALWAYS)",
   "Sunset: the exhausted kudu antelope lies folded in the grass, "
   "done, while the runner sits beside it cross-legged, patting its "
   "neck consolingly and offering it the water bottle. Giant "
   "distressed yellow block letters across the bottom read: WINNER: "
   "THE MAN. Smaller white letters read: IT JUST KEPT COMING.")),

 "goose_triangle": dict(
  title_sub="MAN vs. GOOSE vs. AIRPLANE",
  left="a furious Canada goose with wings spread wide, and an ordinary "
       "man cowering",
  right="a commercial passenger jet on an airport taxiway",
  beats=[
   ("bread", "Round one. The man brings bread, the traditional "
    "tribute. The goose accepts it. The attack continues.",
    "On an airport perimeter lawn, a furious Canada goose chases an "
    "ordinary man in a windbreaker in a tight circle, wings spread "
    "enormous, neck extended flat like a spear; the man's dropped "
    "bread bag spills slices across the grass. One man, one goose."),
   ("engine", "Round two. Aviation has met this bird before. The jet "
    "stays grounded; the goose walks away intact.",
    "On the airport taxiway, a commercial passenger jet sits parked "
    "with both engines visibly stuffed with drifting white feathers, "
    "maintenance crew standing under the wing with clipboards and "
    "defeated postures; the Canada goose walks away across the tarmac "
    "in the foreground, completely fine, slightly annoyed. One goose, "
    "one airplane, three crew."),
  ],
  winner=("The goose remains the only combatant in this series to "
   "defeat man and machine in one afternoon.",
   "WINNER: THE GOOSE",
   "The Canada goose stands on the roof of the airport control tower "
   "like a conquering general, wings slightly raised, surveying the "
   "runways below where jets wait in a meek line. Giant distressed "
   "yellow block letters across the bottom read: WINNER: THE GOOSE.")),

 "emu": dict(
  title_sub="THE GREAT EMU WAR",
  left="a squad of Australian soldiers in slouch hats with a mounted "
       "machine gun on a vintage truck",
  right="a tall emu staring directly into the camera with prehistoric "
        "indifference",
  beats=[
   ("grass", "November, 1932. The Australian Army marches on the "
    "emus. This is a true story.",
    "Golden wheat field at dusk, shot with dread: a squad of "
    "Australian soldiers in slouch hats stands back-to-back around a "
    "machine gun mounted on a vintage truck, scanning the "
    "chest-high wheat; all around them, a dozen emu heads rise from "
    "the wheat on long necks like periscopes, watching."),
   ("rout", "The emus scatter into packs at fifty kilometres an hour. "
    "The truck cannot aim. The gun has jammed.",
    "The gun truck bounces firing wide while the emus sprint away "
    "scattering, untouched (produced)."),
   ("stats2", "Six weeks. Nine thousand eight hundred rounds — against "
    "flightless birds the size of a door — for one emu in ten. The "
    "Army withdraws. Twice.",
    "A dramatic war-documentary graphic over sepia battlefield "
    "footage: huge glowing tally numbers read ROUNDS FIRED: 9,860 / "
    "EMUS: 986 / RATIO: 10 TO 1, beside a proud emu silhouette with "
    "a general's cap. Clean legible broadcast typography."),
   ("kitchen", 'ANN: "Their commander compared them to tanks." Then, '
    "the boy, whispering, Australian: \"Don't move. It's after the "
    'scones." The emu drums — SUBTITLE: "The scones. All of them."',
    "Close on a farmhouse kitchen window from inside: an emu's head "
    "and long neck lean slowly into frame through the open window, "
    "one huge orange eye fixed on the camera, exactly like a raptor "
    "casing the kitchen; on the table, an untouched plate of scones."),
  ],
  winner=("The guns went home in December. The emus remain, to this "
   "day, undefeated on home soil.",
   "WINNER: THE EMUS (AGAIN)",
   "A vast wheat field at sunset: hundreds of emus stand at ease in "
   "loose ranks like a victorious army being reviewed, while the "
   "vintage army truck drives away small and defeated on the horizon "
   "road. Giant distressed yellow block letters across the bottom "
   "read: WINNER: THE EMUS. Smaller white letters read: STILL.")),

 "vending": dict(
  title_sub="SHARK vs. VENDING MACHINE",
  left="a great white shark bursting up open-mouthed through the surface",
  right="a brightly lit snack vending machine standing alone under a "
        "spotlight",
  beats=[
   ("tape", "Four thousand pounds of bite force. Zero moving parts. "
    "The bookmakers cannot separate them.",
    "A boxing tale-of-the-tape broadcast graphic: on the left a great "
    "white shark mid-breach, on the right a brightly lit snack "
    "vending machine under a spotlight; between them glowing stat "
    "rows read BITE FORCE: 4,000 PSI vs SNACK RETENTION: ABSOLUTE, "
    "and TOP SPEED: 35 MPH vs TOP SPEED: 0. Clean legible broadcast "
    "typography."),
   ("rock", "A challenger rocks the machine off its feet. The machine "
    "has him by four hundred kilograms.",
    "In a dim office break room, a man in a suit rocks a tall snack "
    "vending machine toward himself at a terrifying angle, both hands "
    "on its sides, one foot braced on the glass, his tie thrown over "
    "his shoulder; the machine looms over him mid-tilt. One man, one "
    "machine."),
   ("nearmiss", "The bag drops. The machine settles. He will never "
    "know.",
    "The same break room: the man in the suit walks away peacefully "
    "opening his chips; behind him the vending machine rocks back "
    "into place at a residual angle, one corner still an inch off "
    "the floor, unnoticed. One man, one machine."),
   ("sharkside", "Across town, the shark bites a cage, a surfboard, "
    "and nothing else all week. Everyone lives.",
    "Underwater: a great white shark gnaws unconvincingly on the "
    "corner of a steel dive cage while the diver inside films it at "
    "arm's length on a phone, visibly unimpressed; a bitten "
    "surfboard floats at the surface above. One shark, one diver."),
  ],
  winner=("The tale of the tape, corrected: sharks, five a year. "
   "Machines, thirteen. The machine wins on patience.",
   "WINNER: THE VENDING MACHINE (BY DECISION)",
   "The brightly lit vending machine stands under a single spotlight "
   "with a championship belt draped over its glass front and "
   "confetti settling around it; in a large aquarium tank behind it, "
   "the great white shark sulks, nose pressed to the glass. Giant "
   "distressed yellow block letters across the bottom read: WINNER: "
   "THE MACHINE.")),

 "toddler": dict(
  title_sub="MAN vs. TODDLER (HE MUST LOSE CONVINCINGLY)",
  left="a fit young father in a t-shirt kneeling in a mock fight stance",
  right="a determined toddler in dinosaur pajamas with tiny fists up",
  beats=[
   ("rules", "The assignment: he must go down, and she must believe "
    "it. Judges are present.",
    "In a cozy living room, a determined toddler in dinosaur pajamas "
    "stands with tiny fists raised facing her father, a fit young "
    "man kneeling in an exaggerated fight stance; on the sofa behind "
    "them, the mother holds up a judge's scorecard reading 4. One "
    "man, one toddler, one judge."),
   ("flop", "The palm strike lands on his knee. He travels four "
    "metres.",
    "The father launches himself backward through the air across the "
    "living room rug in a spectacular theatrical flop, limbs flung "
    "wide like a struck footballer, while the toddler in dinosaur "
    "pajamas stands with one tiny palm still extended, awed by her "
    "own power; the mother on the sofa holds up a scorecard reading "
    "6.5. One man, one toddler, one judge."),
  ],
  winner=("The champion remains undefeated at home. The judge scores "
   "it ten, for commitment.",
   "WINNER: THE TODDLER (SPLIT DECISION)",
   "The toddler in dinosaur pajamas stands with one foot planted on "
   "her flattened father's chest, arms raised in victory; he lies "
   "with eyes shut and one thumb up; the mother holds up a final "
   "scorecard reading 10. Giant distressed yellow block letters "
   "across the bottom read: WINNER: THE TODDLER.")),

 "bees": dict(
  title_sub="GIANT HORNET vs. THE BEE BALL",
  left="a huge Japanese giant hornet in menacing close-up",
  right="a dense vibrating ball of hundreds of honeybees",
  beats=[
   ("scout", "A giant hornet kills forty bees a minute, and their "
    "stings cannot pierce its armor. The bees close in anyway.",
    "Macro photography at a wooden hive entrance: a huge Japanese "
    "giant hornet stands at the threshold while hundreds of small "
    "honeybees calmly converge on it from every side, the nearest "
    "already climbing onto its legs and wings."),
   ("oven", "Four hundred bees shiver in unison. Inside the ball, "
    "forty-six degrees. The hornet dies at forty-five. The bees die "
    "at fifty.",
    "Macro shot: a dense quivering ball of hundreds of honeybees "
    "completely engulfing the hornet, glowing faintly at its core in "
    "thermal-camera style false color, with a broadcast-graphic "
    "thermometer overlay beside it reading 46°C and climbing. Clean "
    "legible typography on the overlay."),
  ],
  winner=("The bees survive the hornet by four degrees. It has always "
   "been enough.",
   "WINNER: THE BEES (BY FONDUE)",
   "Macro shot at the hive entrance: the honeybees disperse from a "
   "steaming, dazed, slightly rumpled hornet lying on its back with "
   "its legs curled; two bees remain beside it like officials "
   "confirming the result. Giant distressed yellow block letters "
   "across the bottom read: WINNER: THE BEES.")),

 "yacht": dict(
  title_sub="ORCAS vs. SUPERYACHT",
  left=f"three orcas — {ORCA} — surfacing in formation near a rudder",
  right="a gleaming white superyacht at anchor, champagne party on deck",
  beats=[
   ("party", "The yacht cost two hundred million dollars. The orcas "
    "are here for one part of it.",
    f"A gleaming white superyacht at anchor in a sparkling bay, tiny "
    "champagne party visible on the top deck; in the foreground "
    f"three orcas ({ORCA}) surface in formation, all three angled "
    "toward the yacht's stern with visible intent."),
   ("rudder", "Since 2020, one pod off Gibraltar has removed several "
    "hundred rudders. Science has no explanation. The orcas offer "
    "none.",
    "Underwater beneath the yacht's hull: one orca calmly holds the "
    "detached rudder in its mouth like a trophy fish while the other "
    "two inspect the empty rudder post, professional as marine "
    "surveyors; champagne bubbles drift down from above."),
  ],
  winner=("The yacht is under tow. The pod is undefeated in four "
   "years. The crowd on the shore has picked its side.",
   "WINNER: THE ORCAS (CROWD FAVORITE)",
   "The superyacht is towed away at a sad angle by a small tugboat "
   "while the three orcas spy-hop in a row watching it leave; on the "
   "shore, a crowd of onlookers holds up phones and one hand-painted "
   "sign reading GO ORCAS. Giant distressed yellow block letters "
   "across the bottom read: WINNER: THE ORCAS.")),

 "octopus": dict(
  title_sub="OCTOPUS vs. MAXIMUM SECURITY",
  left="a giant Pacific octopus pressed against aquarium glass, one eye "
       "to the camera",
  right="a bank of security monitors and a night guard with a thermos",
  beats=[
   ("plan", "Half a billion neurons, most of them in the arms. The "
    "tank is rated escape-proof. Both claims are tested tonight.",
    "A dim aquarium at night: a giant Pacific octopus presses against "
    "the inside of its tank glass, one huge eye level with a yellow "
    "sign on the lid reading SECURED; across the hall, a night guard "
    "dozes before a bank of security monitors, thermos in hand."),
   ("squeeze", "Anything larger than its beak is negotiable. The gap "
    "is two centimetres. The beak is smaller.",
    "Close shot: the octopus pours itself improbably through the "
    "narrow gap under its tank lid, three arms already out and "
    "reaching for the floor, its body flattening like poured honey; "
    "on the security monitor in the background, the tank shows "
    "EMPTY."),
  ],
  winner=("In 2016, in New Zealand, this actually happened. The "
   "octopus was named Inky. He was never recaptured.",
   "WINNER: THE OCTOPUS",
   "A wet eight-armed trail of suction-cup prints leads across the "
   "aquarium floor tiles from the empty open tank to a small floor "
   "drain with its grate neatly set aside; the night guard stands "
   "over it scratching his head, thermos dangling. Giant distressed "
   "yellow block letters across the bottom read: WINNER: THE "
   "OCTOPUS.")),

 "chimp_arm": dict(
  title_sub="CHIMP vs. BODYBUILDER — ARM WRESTLING",
  left="a hulking oiled bodybuilder in a tank top flexing at a table",
  right="a relaxed adult chimpanzee sitting at the same table eating "
        "an apple",
  beats=[
   ("chalk", "Pound for pound, a chimpanzee is roughly twice as "
    "strong. The bodybuilder outweighs him by sixty kilograms. The "
    "bookmakers are split.",
    "An official arm-wrestling championship table under arena lights: "
    "a hulking oiled bodybuilder in a tank top grips hands with a "
    "relaxed adult chimpanzee, forearms locked upright; a referee in "
    "stripes crouches level with their grip; the chimp holds a "
    "half-eaten apple in its free hand and looks off into the crowd. "
    "One man, one chimp, one referee."),
   ("slam", "The pin takes four seconds. The chimp does not put down "
    "the apple.",
    "The same table: the bodybuilder's arm is pinned flat to the pad, "
    "his whole body twisted with effort, veins standing; the "
    "chimpanzee is looking the other way entirely, taking a bite of "
    "the apple, its winning arm still casually in place. The referee "
    "slaps the table. One man, one chimp, one referee."),
  ],
  winner=("Twice the force per kilogram. It was over before the "
   "referee crouched.",
   "WINNER: THE CHIMP (WHILE SNACKING)",
   "The chimpanzee sits on the winner's table wearing the champion's "
   "medal upside down and eating a second apple; the bodybuilder "
   "ices his arm in the background while a coach consoles him. "
   "Giant distressed yellow block letters across the bottom read: "
   "WINNER: THE CHIMP.")),

 "falcon_f1": dict(
  title_sub="PEREGRINE FALCON vs. F1 CAR",
  left="a peregrine falcon in a full vertical dive, wings tucked",
  right="a sleek Formula 1 car mid-blur on a straight",
  beats=[
   ("grid", "Eleven hundred horsepower on the straight. Above it, a "
    "bird that hunts by falling.",
    "A race circuit start line: a sleek Formula 1 car sits on the "
    "grid, heat shimmering off its engine cover; on the pit wall "
    "beside it a peregrine falcon perches by a tiny race bib "
    "numbered 1, and high above, empty blue sky. One car, one "
    "falcon."),
   ("dive", "The car reaches two hundred and ten. The falcon passes "
    "it, vertically, at two hundred and forty-two.",
    "Split composite: the F1 car screams down the straight at full "
    "blur, and above it the peregrine falcon plummets in a full "
    "vertical stoop, wings tucked into a teardrop, already ahead; a "
    "broadcast speed graphic reads CAR: 210 MPH / BIRD: 242 MPH. "
    "Clean legible typography."),
  ],
  winner=("The stewards review the footage. The falcon remains the "
   "fastest animal that has ever lived.",
   "WINNER: THE FALCON",
   "The peregrine falcon perches on the F1 car's halo on the finish "
   "straight, wings folded, while the driver sits in the cockpit "
   "with his visor up, gesturing at it in dispute; a steward "
   "shrugs. Giant distressed yellow block letters across the bottom "
   "read: WINNER: THE FALCON. Smaller white letters read: BY "
   "GRAVITY.")),

 "lions_sun": dict(
  title_sub="ONE BILLION LIONS vs. THE SUN",
  left="an endless sea of lions covering rolling hills to the horizon",
  right="the blazing sun in space, huge and indifferent",
  beats=[
   ("assembly", "One billion lions: two hundred million tonnes of "
    "apex predator. The opponent outweighs them ten billion billion "
    "to one.",
    "An endless golden savanna where every hill to the horizon is "
    "carpeted with standing lions, thousands upon thousands, all "
    "facing and squinting up at the blazing sun; in the foreground "
    "one commander lion stands on a rock wearing a tiny general's "
    "beret."),
   ("mission", "The approach corridor holds at five thousand five "
    "hundred degrees. No material known to lions survives it.",
    "A retro mission-control room: rows of anxious lions in "
    "headsets sit at glowing consoles before a giant wall screen "
    "showing a diagram of a rocket trajectory from Earth to the "
    "sun with a tiny lion silhouette inside and a temperature "
    "readout of 5,500°C; one lion in the foreground removes its "
    "headset with a paw. Clean legible screen typography."),
  ],
  winner=("The sun remains undefeated in four point six billion "
   "consecutive title defenses.",
   "WINNER: THE SUN",
   "Sunset over the savanna: the billion lions all lie down "
   "peacefully across the hills, basking in the warm golden light "
   "of the opponent they have wisely chosen to enjoy instead; the "
   "commander lion's beret hangs on a thorn branch. Giant "
   "distressed yellow block letters across the bottom read: "
   "WINNER: THE SUN.")),

 "moose": dict(
  title_sub="MOOSE vs. HATCHBACK — THE MOOSE TEST",
  left="a huge bull moose standing calmly in the middle of a forest road",
  right="a small silver hatchback mid-swerve, cones flying",
  beats=[
   ("stand", "Sweden tests every new car against this exact moment. "
    "The moose is the constant.",
    "A straight pine-forest road at dawn: a huge bull moose stands "
    "broadside across the centerline, utterly calm, chewing; far "
    "down the road a small silver hatchback approaches between "
    "rows of orange traffic cones. One moose, one car."),
   ("swerve", "The manoeuvre succeeds at sixty-eight kilometres an "
    "hour. The moose's heart rate is unchanged.",
    "The small silver hatchback slaloms violently around the "
    "standing bull moose, up on two wheels, cones scattering; the "
    "moose continues chewing, eyes half-closed, not one muscle "
    "moved. One moose, one car."),
  ],
  winner=("Half a tonne, on legs the height of a hood. The moose wins "
   "every test it has ever attended by standing still.",
   "WINNER: THE MOOSE (DID NOTHING)",
   "The silver hatchback sits nose-deep in a snowbank off the road "
   "shoulder, hazard lights on, driver standing beside it on the "
   "phone; the bull moose remains exactly where it was on the "
   "centerline, chewing, eyes serene. Giant distressed yellow "
   "block letters across the bottom read: WINNER: THE MOOSE.")),

 "car": dict(
  title_sub="MAN vs. CAR",
  left="a determined wiry man in a sleeveless shirt with taped fists, "
       "mid-warmup",
  right="an ordinary silver mid-size sedan parked under a single "
        "streetlight",
  beats=[
   ("square", "The man has trained for months. The sedan weighs one "
    "point four tonnes and cannot be intimidated.",
    "An empty parking lot at dusk: a determined wiry man in a "
    "sleeveless shirt and taped fists circles a parked ordinary "
    "silver sedan in a boxing stance, fists up, staring it down; the "
    "sedan sits there, parked, headlights off. One man, one car."),
   ("swing", "The first strike lands. The scoring is unambiguous.",
    "The wiry man mid-hop on one foot clutching his other foot with "
    "both hands, face contorted in silent agony, beside the sedan "
    "whose bumper is completely unmarked; his one thrown punch has "
    "left a tiny smudge on the hood. The car's alarm lights flash. "
    "One man, one car."),
  ],
  winner=("The car was never aware a bout occurred. The man retires "
   "for two to eight weeks.",
   "WINNER: THE CAR (DID NOT PARTICIPATE)",
   "The silver sedan sits pristine under the streetlight wearing a "
   "championship belt draped over its hood; beside it the wiry man "
   "sits on the curb with his foot in a bucket of ice and one hand "
   "bandaged. Giant distressed yellow block letters across the "
   "bottom read: WINNER: THE CAR.")),

 "ants_humans": dict(
  title_sub="EVERY ANT vs. EVERY HUMAN",
  left="a vast dark river of ants flowing across a landscape",
  right="a crowd of humans of all kinds filling a city square",
  beats=[
   ("stats", "Twenty quadrillion ants. Eight billion humans. By "
    "weight, the humans have it four to one. The ants do not fight "
    "by weight.",
    "A dramatic split broadcast graphic: on the left a vast dark "
    "river of ants flowing over a green landscape, on the right an "
    "aerial crowd of humans filling a city square; glowing stat "
    "text reads ANTS: 20,000,000,000,000,000 vs HUMANS: "
    "8,000,000,000. Clean legible broadcast typography."),
   ("picnic", "The war begins where it has always begun: the picnic "
    "front.",
    "A sunny park picnic in chaos: a family leaps up from a "
    "checkered blanket as a perfectly organized column of ants "
    "carries off an entire frosted birthday cake overhead like "
    "pallbearers, marching in formation toward the treeline. Four "
    "people, many ants."),
  ],
  winner=("Humanity holds the cities. The ants hold everything "
   "beneath them. No treaty has ever been signed.",
   "WINNER: THE ANTS (DE FACTO)",
   "A quiet suburban kitchen at night: on the counter, the ants "
   "have arranged themselves into neat cursive text reading WE "
   "WERE HERE FIRST beside a single stolen sugar cube on display "
   "like a trophy. Giant distressed yellow block letters across "
   "the bottom read: WINNER: THE ANTS.")),

 "walmart": dict(
  title_sub="$100 AT WALMART vs. ONE ROMAN LEGIONARY",
  left="a determined average man pushing an empty shopping cart at "
       "speed, a crumpled shopping list in one fist",
  right="a Roman legionary in full segmented armor with a large "
        "rectangular scutum shield and gladius, standing at parade rest",
  beats=[
   # NO NARRATOR this episode (director, 2026-08-27): store muzak
   # carries it, plus the one dialogue exchange at the end. Imagined
   # fights play on a Roman battlefield; the real one in the parking
   # lot.
   ("brief2", "[No narrator. Cheerful store muzak begins, and never "
    "stops. On the door: the flyer sets the terms.]",
    "The glass front doors of a big-box superstore, seen from the "
    "cart corral: a determined average man in a t-shirt studies a "
    "taped-up flyer on the door that reads, in plain printed letters: "
    "FIGHT A ROMAN LEGIONARY — PARKING LOT, 3 PM — $100 GEAR LIMIT. "
    "Through the glass behind it, far off between the parked cars, a "
    "Roman legionary in full segmented armor waits at parade rest "
    "beside his tall rectangular shield. One man, one legionary."),
   ("ball", "[He weighs a soccer ball in one hand — SMASH CUT to the "
    "fantasy: a Roman battlefield, the ball arcing into the "
    "legionary's groin, the shield wall collapsing in sympathy. Back "
    "in the aisle: he nods. The ball goes in the cart.]",
    "Fantasy cutaway on a dusty Roman battlefield under dramatic "
    "clouds: the man in his t-shirt caught in a full soccer "
    "follow-through, the ball frozen an inch from the groin of a "
    "wincing legionary whose whole shield line flinches in unison "
    "behind him. One man, several legionaries."),
   ("chair", "[Sporting goods. The folding chair, appraised like a "
    "blade — SMASH CUT: the battlefield again, the legionary's sword "
    "arm tangled hopelessly in the folding mechanism.]",
    "A big-box store aisle: the man holds a folding camp chair up at "
    "arm's length, appraising it with the gravity of a swordsmith, "
    "eyes narrowed; his cart already holds a bicycle helmet, an air "
    "horn and a pool noodle; at the end of the aisle a store employee "
    "in a blue vest watches without comment. Two people."),
   ("sale", "[A lava lamp goes in the cart. It is not for the fight. "
    "It was forty percent off.]",
    "Close on the shopping cart in a home-goods aisle: among the "
    "soccer ball, bicycle helmet, air horn and pool noodle sits a "
    "boxed lava lamp with a large red 40% OFF sticker; the man's "
    "hand rests on it protectively, his face lit with quiet "
    "satisfaction. One man."),
   ("sneer", "[Another shopper rolls past — baseball bat, pepper "
    "spray, duct tape, nothing else. He looks into our man's cart, "
    "and gives the slow, professional head-shake. Our man waits for "
    "him to turn the corner — then quietly copies: bat. Spray.]",
    "A big-box store aisle: two shopping carts passing — a stranger "
    "in a windbreaker with a cart holding only a baseball bat, a "
    "canister of pepper spray and duct tape, caught mid contemptuous "
    "sidelong sneer at our man's cart of toys and the lava lamp; our "
    "man stares after him, stung. Two men."),
   ("clash", "[3 PM. The parking lot. The legionary advances in "
    "textbook form. Our man raises the spray. The muzak, faintly, "
    "swells.]",
    "A supermarket parking lot at golden hour: the legionary advances "
    "in textbook form behind his raised scutum; ten feet away the man "
    "stands behind his shopping cart barricade wearing the bicycle "
    "helmet, the air horn raised high in one fist like a war trumpet, "
    "the folding chair held lion-tamer style in the other. One man, "
    "one legionary."),
   ("mace", 'LEGIONARY, on the asphalt, clutching his face: "DUDE. '
    'You used REAL mace?! You were supposed to bring a PROP, what '
    'the hell, man!" MAN, frozen mid-apology: "I— I didn\'t realize! '
    'Oh my god, I\'m so dumb — are you okay? Do you want the air '
    'horn?"',
    "The parking lot: the Roman legionary sits on the asphalt with "
    "his helmet off, eyes screwed shut, clutching his face with one "
    "hand and pointing an accusing finger with the other; the scutum "
    "lies flat beside him; our man stands over him holding the spray "
    "canister at arm's length like it might go off again, his other "
    "hand raised in horrified apology. One man, one legionary."),
  ],
  winner=("[No narration. They share the chips. The lava lamp goes "
   "home. The muzak plays them out.]",
   "WINNER: FORFEIT (REAL MACE)",
   "The supermarket parking lot at dusk: the Roman legionary sits IN "
   "the shopping cart, helmet off, one eye still red, turning the air "
   "horn over in his hands with scholarly interest, while the man in "
   "the bicycle helmet leans on the cart handle mid-apology, both "
   "sharing a large bag of chips; the boxed lava lamp rides in the "
   "cart's child seat. Giant distressed yellow block letters across "
   "the bottom read: WINNER: FORFEIT.")),

 # Sports-movie format, played completely straight (director,
 # 2026-08-27): every underdog trope in the book — then the game.
 "gary_football": dict(
  title_sub="GARY, RUNNING BACK",
  left="a massive silverback gorilla wearing football shoulder pads "
       "and a jersey numbered 00, helmet tucked under one arm",
  right="a rival football team captain in a red jersey pointing and "
        "laughing",
  beats=[
   ("locker", 'COACH, quietly, hand on Gary\'s shoulder pad: "They '
    'said you don\'t belong in this league, son. Show \'em what '
    'you\'re made of." [Gary, moved, wipes one eye — and '
    "absent-mindedly crushes the football flat, like a paper cup.]",
    "A dim locker room before the game: a weathered old coach in a "
    "cap crouches face to face with a massive silverback gorilla in "
    "football shoulder pads and a jersey numbered 00, one hand on "
    "its shoulder pad, mid heart-to-heart; around them the human "
    "players listen with shining eyes. One gorilla, one coach, "
    "several players."),
   ("wink", "[The captain of the cheer squad catches Gary's eye and "
    "winks. Gary, after some thought, winks back — with both eyes.]",
    "Under stadium floodlights at the edge of the field: a "
    "cheerleader with pom-poms mid-wink toward the camera side; in "
    "the foreground the massive silverback in pads and jersey 00 "
    "blinks back at her with both eyes at once, helmet under one "
    "arm. One gorilla, one cheerleader."),
   ("snap", "[The ball is snapped. The rival safety squares up on "
    "Gary and beats his chest, taunting. A mistake, in hindsight.]",
    "On the floodlit field mid-play: the massive silverback in "
    "jersey 00 gallops upfield on three limbs with the football "
    "tucked under one arm, while a rival player in a red jersey "
    "plants himself in the gap ahead, beating his own chest in "
    "taunt. One gorilla, several players."),
   ("maul", "[What follows is, technically, a tackle. The officials "
    "throw every flag they are carrying, and then their hats.]",
    "The moment after impact: the rival red-jersey player sails "
    "through the air toward his own team's bench, helmet spinning "
    "off separately, while the silverback in jersey 00 continues "
    "into the end zone without breaking stride; three officials in "
    "the foreground hurl yellow flags and their own hats into the "
    "air. Slapstick and harmless — the flying player is intact, "
    "already grabbing the bench awning. One gorilla, several "
    "players, three officials."),
  ],
  winner=("[Every flag on the field, upheld. The touchdown, also "
   "upheld. The crowd has adopted him.]",
   "WINNER: STATE (FLAGS UPHELD)",
   "The end zone under floodlights: the silverback in jersey 00 "
   "spikes the football so hard it sticks in the turf, while behind "
   "him the scoreboard reads HOME 6 — VISITORS 0, the crowd on its "
   "feet; the rival player dangles unhurt from the bench awning in "
   "the background. Giant distressed yellow block letters across the "
   "bottom read: WINNER: STATE.")),
}
