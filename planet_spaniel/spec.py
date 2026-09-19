# PLANET SPANIEL — animatic spec (single source of truth).
# Live-action photoreal wildlife-doc style — NOT painterly (director note
# 2026-07-27). One narrator. v2 (director notes 2026-07-29): Cuddlepup is
# a BOY with no crown mark (the real dog has none); the Blenheim kiss and
# the girl-pup sweetness move to his daughter in the finale. Roast
# chicken -> biscuits. Play/zoomies/tennis-ball-hunt/murmuration/puppy
# shots added. All four cavalier colours in every crowd.

# speaker -> voice_id. Designed winner was design_narr_hushed_0 (A/B
# bracket, 2026-07-27) but the account is over the 30-voice-slot cap, so
# adoption 400'd; premade Brian was Gemini-picked CLOSEST to the winner
# (Daniel second). Winner's generated_voice_id lives in
# auditions/preview_ids.json — free a slot, `make_voices.py save
# narr_hushed 0`, swap the id here, re-TTS.
CAST = {
    "narr": "nPczCjzI2devNBz1zQrb",   # premade Brian (stand-in for designed winner)
}

ORDER = [
    # A — the nest
    "a01_title",
    "a02_dawn",
    "a03_nest_eggs",
    "a04_hatch",
    "a05_hatchlings",
    "a06_cuddlepup",
    "a07_feeding",
    # B — first flight
    "b01_ear_stretch",
    "b02_first_leap",
    "b03_tumble",
    "b04_soar",
    "b05_squadron",
    # B2 — play and the hunt
    "b06_playfight",
    "b07_zoomies",
    "b08_stalk",
    "b09_chase",
    "b10_release",
    # C — the great migration
    "c01_gathering",
    "c1b_murmuration",
    "c02_vformation",
    "c2b_families",
    "c03_stopover",
    "c04_bellyrub",
    "c05_snacks",
    "c06_the_look",
    "c5b_pups",
    "c5c_shoehunt",
    "c07_sofa_peril",
    "c08_storm",
    # D — the wintering grounds
    "d01_arrival_snow",
    "d02_cuddlepile",
    "d03_pile_rotation",
    "d04_hot_springs",
    "d05_spring_bliss",
    # E — return
    "e01_return_flight",
    "e02_courtship",
    "e03_new_nest",
    "e3b_daughter",
    "e04_sunset",
    "e05_end_title",
]

LINES = {
    "a01_title": [],
    "a02_dawn": [
        ("narr", "Dawn, in a cider orchard in the west of England. Hidden "
                 "among the blossom is one of nature's most extraordinary "
                 "spectacles. Few have ever seen it. Fewer still have been "
                 "licked by it."),
    ],
    "a03_nest_eggs": [
        ("narr", "The nest of the Cavalier King Charles Spaniel. The mother "
                 "has kept her clutch warm for eleven weeks — turning each "
                 "egg, twice a day, with her nose."),
    ],
    "a04_hatch": [
        ("narr", "And now, at last: the first crack. Breaking the shell is "
                 "the hardest thing a young cavalier will ever do. Almost "
                 "everything, from here on, will be done for it."),
    ],
    "a05_hatchlings": [
        ("narr", "Within the hour, five hatchlings. Blind, damp, the ears "
                 "already enormous — and already climbing over one another "
                 "toward the promise of breakfast."),
    ],
    "a06_cuddlepup": [
        ("narr", "The smallest of the five is a male — the ears already "
                 "two sizes too big for him. We shall call him Cuddlepup. "
                 "Remember him. This is his story."),
    ],
    "a07_feeding": [
        ("narr", "Their mother has flown twelve miles to the foraging "
                 "grounds, and returns with the harvest: bone-shaped "
                 "biscuits. It is not enough. It is never enough."),
    ],

    "b01_ear_stretch": [
        ("narr", "Six weeks old. Cuddlepup at the edge of the nest. The "
                 "ears — by now fully half his wingspan — catch the "
                 "morning wind."),
    ],
    "b02_first_leap": [
        ("narr", "There are no flying lessons. There is only the edge, the "
                 "wind, and total, unearned confidence."),
    ],
    "b03_tumble": [
        ("narr", "The first attempt is rarely a triumph."),
    ],
    "b04_soar": [
        ("narr", "But instinct — ten thousand years of it — takes hold. "
                 "The great ears find their rhythm. And Cuddlepup flies."),
    ],
    "b05_squadron": [
        ("narr", "By midsummer the whole clutch is airborne, patrolling "
                 "the hedgerows on ears their grandmothers would be proud "
                 "of. But the orchard cannot hold them. Autumn is coming."),
    ],

    "b06_playfight": [
        ("narr", "Play, of course, is rehearsal. The pounce. The wrestle. "
                 "The flop. Every skill a cavalier will one day need."),
    ],
    "b07_zoomies": [
        ("narr", "And at dusk comes the frenzy. No one knows what begins "
                 "it. No one knows what ends it. It must simply run its "
                 "course."),
    ],
    "b08_stalk": [
        ("narr", "August. The wild tennis balls have come down to graze "
                 "in the lower meadow. Cuddlepup has never hunted. But "
                 "instinct is older than he is — and it presses his body "
                 "into the grass."),
    ],
    "b09_chase": [
        ("narr", "The charge. A tennis ball can jink unpredictably. But "
                 "it cannot jink forever."),
    ],
    "b10_release": [
        ("narr", "The catch. Yet the kill is never eaten. It is carried. "
                 "It is paraded. And at last it is released — to be "
                 "hunted again tomorrow. Science offers no explanation."),
    ],

    "c01_gathering": [
        ("narr", "October. Across the county, cavaliers gather in their "
                 "hundreds upon the rooftops. Something ancient is "
                 "stirring."),
    ],
    "c1b_murmuration": [
        ("narr", "And on the eve of departure, as if in farewell: the "
                 "great murmuration. Ten thousand cavaliers, turning as "
                 "one in the evening sky."),
    ],
    "c02_vformation": [
        ("narr", "At first light, they rise together. Ahead lies the great "
                 "migration: fifteen hundred miles, to the wintering "
                 "grounds of the high south. None of the young have made "
                 "the journey before. All of them, somehow, know the way."),
    ],
    "c2b_families": [
        ("narr", "The youngest make the crossing in their mother's wake. "
                 "The formation saves their strength. The ears do the "
                 "rest."),
    ],
    "c03_stopover": [
        ("narr", "They cannot cross a continent unaided. Here, at the "
                 "ancient stopover, the villagers have been preparing for "
                 "weeks."),
    ],
    "c04_bellyrub": [
        ("narr", "Each traveller must take on vital reserves. A single, "
                 "thorough belly rub can carry a cavalier forty miles."),
    ],
    "c05_snacks": [
        ("narr", "The villagers ask nothing in return. Or rather — they "
                 "are paid in the only currency a cavalier ever carries."),
    ],
    "c06_the_look": [
        ("narr", "The Look. No human in recorded history has withstood "
                 "it."),
    ],
    "c5b_pups": [
        ("narr", "The puppies, meanwhile, make their own arrangements."),
    ],
    "c5c_shoehunt": [
        ("narr", "And at day's end, when the villagers come home from the "
                 "fields, the oldest ritual of all: the running of the "
                 "shoes. The quarry is prized not for meat — it has none "
                 "— but for glory."),
    ],
    "c07_sofa_peril": [
        ("narr", "But the stopover has its dangers. The sofa. Every "
                 "autumn, thousands of migrants land upon one... and "
                 "simply never leave. The flock cannot wait for them."),
    ],
    "c08_storm": [
        ("narr", "Those who press on must cross the mountains, and the "
                 "mountains make their own weather. Cuddlepup has flown "
                 "four hundred miles. His ears are very tired."),
    ],

    "d01_arrival_snow": [
        ("narr", "And then, below: the wintering grounds. Why the "
                 "cavaliers winter in the coldest valley in Europe, no one "
                 "can say. The prevailing theory is that they simply like "
                 "the cuddling."),
    ],
    "d02_cuddlepile": [
        ("narr", "Against the cold they have a single defence: the pile. "
                 "Two hundred bodies, and at its heart, a warmth no winter "
                 "can touch. The pile turns, all day long, so that each "
                 "may take a turn at the centre."),
    ],
    "d03_pile_rotation": [
        ("narr", "A newcomer must earn his place at the warm centre. "
                 "Cuddlepup — the smallest of his clutch — was built for "
                 "precisely this work."),
    ],
    "d04_hot_springs": [
        ("narr", "And when even the pile is not enough, the valley offers "
                 "a miracle: the springs. Thirty-eight degrees, all winter "
                 "long. The ears, remarkably, float."),
    ],
    "d05_spring_bliss": [
        ("narr", "They will soak for days at a time. Some, it is said, "
                 "for weeks."),
    ],

    "e01_return_flight": [
        ("narr", "Then one morning the light changes, and the north calls. "
                 "They rise from the steam, and turn for home."),
    ],
    "e02_courtship": [
        ("narr", "In the orchard where he hatched, Cuddlepup performs the "
                 "courtship display of his kind: the head-tilt. Held, "
                 "unbroken, for eleven full seconds. She is a ruby, from "
                 "the next valley. She does not resist. No one ever has."),
    ],
    "e03_new_nest": [
        ("narr", "By May, there is a nest in the old orchard once more. "
                 "Five eggs, kept warm beneath two pairs of famous ears — "
                 "and turned, twice a day, with the nose. Just as his "
                 "mother taught him."),
    ],
    "e3b_daughter": [
        ("narr", "And in June: five hatchlings. The smallest is a girl. "
                 "She bears a chestnut kiss upon the crown of her head — "
                 "the mark, they say, of a duchess's thumb. But that is "
                 "another story."),
    ],
    "e04_sunset": [
        ("narr", "And so the oldest story on Planet Spaniel begins again. "
                 "Hatch. Fly. Cuddle. Soak. Be adored. Ten thousand "
                 "springs — and it has never once grown old."),
    ],
    "e05_end_title": [],
}

# silent shots hold this long (title cards)
SILENT_HOLD = {"a01_title": 6.0, "e05_end_title": 8.0}

# locked-off shots (stillness IS the shot)
KB_LOCK = {"a01_title", "e05_end_title", "c06_the_look"}

# music spans: shot -> cue start ("silence" ends a span).
# Silence under the three driest gags (comedy plays dry — playbook).
MUSIC_MARKS = {
    "a01_title": "dawn",
    "b02_first_leap": "silence",
    "b04_soar": "flight",
    "b08_stalk": "hunt",
    "b10_release": "silence",
    "c01_gathering": "migration",
    "c04_bellyrub": "silence",
    "d01_arrival_snow": "winter",
    "d05_spring_bliss": "silence",
    "e01_return_flight": "home",
}

# ambience spans: shot -> bed start ("none" ends a span)
AMB_MARKS = {
    "a02_dawn": "orchard",
    "b04_soar": "sky",
    "b06_playfight": "orchard",
    "c01_gathering": "village",
    "c02_vformation": "sky",
    "c03_stopover": "village",
    "c08_storm": "storm",
    "d01_arrival_snow": "snow",
    "d04_hot_springs": "spring",
    "e01_return_flight": "sky",
    "e02_courtship": "orchard",
    "e05_end_title": "none",
}

MUSIC_DB = -15.0
AMB_DB = -16.0

# ---------------------------------------------------------------- casting ----
AUDITION_LINE = {
    "narr": ("Dawn, in a cider orchard in the west of England. Hidden among "
             "the blossom is one of nature's most extraordinary spectacles. "
             "The Look. No human in recorded history has withstood it. A "
             "single, thorough belly rub can carry a cavalier forty miles."),
}

# ----------------------------------------------------------------- images ----
# Live action. NOT painterly. No slowness words (they'd leak into clip
# prompts later); no "unsigned" (it renders as literal text — 2026-07-26b).
STYLE = ("Photorealistic live-action wildlife documentary photography, shot "
         "on a cinema camera with a long telephoto lens, natural light, "
         "shallow depth of field, rich fur and feather detail, subtle film "
         "grain, BBC nature-documentary framing. No text, no words, no "
         "lettering, no watermark, no borders, not a painting, not an "
         "illustration.")

# constants: identity only — expression, energy and pose are per-shot
PUP = ("a tiny Blenheim Cavalier King Charles Spaniel puppy with a silky "
       "pearl-white coat and rich chestnut patches, a clean white blaze, "
       "large round dark eyes, and outsized long silky chestnut-and-white "
       "ears")
CUDDLE = ("a young adult Blenheim Cavalier King Charles Spaniel with a "
          "silky pearl-white and rich chestnut coat, a clean white blaze, "
          "large round dark eyes, and spectacularly long feathered "
          "chestnut-and-white ears")
MOTHER = ("an adult tricolour Cavalier King Charles Spaniel with a glossy "
          "black-and-white coat, warm tan points above the eyes, and long "
          "silky black ears")
MATE = ("an adult ruby Cavalier King Charles Spaniel with a solid rich "
        "chestnut-red silky coat, large round dark eyes, and long "
        "feathered deep-red ears")
DAUGHTER = ("a tiny newly hatched Blenheim Cavalier King Charles Spaniel "
            "puppy with a silky pearl-white coat, rich chestnut patches, "
            "and one neat chestnut thumb-print kiss mark centred on the "
            "crown of her head")
COLOURS = ("of all four cavalier colours — chestnut-and-white Blenheim, "
           "black-white-and-tan tricolour, solid chestnut-red ruby, and "
           "glossy black-and-tan")

# anchors: (name, aspect, prompt, refs) — adult is generated FROM the pup
# anchor so the crown mark and face carry across ages.
ANCHORS = [
    ("cuddlepup_pup", "2:3",
     f"Wildlife character portrait of {PUP}, sitting in soft green orchard "
     f"grass among fallen apple blossom, looking just past the camera. "
     f"{STYLE}", []),
    ("mother", "2:3",
     f"Wildlife character portrait of {MOTHER}, standing in orchard grass, "
     f"head raised. {STYLE}", []),
    ("cuddlepup_adult", "2:3",
     f"Wildlife character portrait of {CUDDLE} — the same individual as the "
     f"puppy in the reference image, now grown — standing on a mossy apple "
     f"branch. {STYLE}", ["cuddlepup_pup"]),
    ("mate", "2:3",
     f"Wildlife character portrait of {MATE}, sitting in orchard grass in "
     f"warm evening light. {STYLE}", []),
]

REFS = {}
for _s in ["a05_hatchlings", "a06_cuddlepup", "a07_feeding",
           "b01_ear_stretch", "b02_first_leap", "b03_tumble", "b04_soar",
           "b05_squadron", "b06_playfight", "b08_stalk", "b09_chase",
           "b10_release"]:
    REFS.setdefault(_s, []).append("cuddlepup_pup")
for _s in ["a03_nest_eggs", "a07_feeding"]:
    REFS.setdefault(_s, []).append("mother")
for _s in ["c03_stopover", "c04_bellyrub", "c05_snacks", "c06_the_look",
           "c5c_shoehunt", "c07_sofa_peril", "d03_pile_rotation",
           "d05_spring_bliss", "e02_courtship", "e03_new_nest",
           "e04_sunset"]:
    REFS.setdefault(_s, []).append("cuddlepup_adult")
for _s in ["e02_courtship", "e03_new_nest"]:
    REFS.setdefault(_s, []).append("mate")
REFS["e3b_daughter"] = ["daughter"]

FRAMES = {
 "a01_title":
    "A cinematic documentary title card: the exact words \"PLANET "
    "SPANIEL\" in elegant thin white serif capitals, centred, and below "
    "in smaller letters the exact words \"a nature documentary\". "
    "Background: an out-of-focus twilight orchard, soft blue-gold bokeh "
    "of blossom and fireflies, photographic. No other text, no watermark.",
 "a02_dawn":
    f"Sweeping aerial wide shot at dawn: a mist-filled cider orchard in "
    f"full white blossom, rows of ancient gnarled apple trees, low golden "
    f"sun breaking through the mist, dew glittering on the grass. {STYLE}",
 "a03_nest_eggs":
    f"A large woven nest of twigs, moss and sheep's wool cradled in the "
    f"fork of an old blossoming apple tree; inside lie five goose-sized "
    f"cream eggs with russet speckles; {MOTHER} sits attentively over the "
    f"clutch, photographed through out-of-focus blossom. {STYLE}",
 "a04_hatch":
    f"Extreme close-up inside the nest: one goose-sized cream egg with "
    f"russet speckles, a fresh jagged crack across its middle, a tiny wet "
    f"chestnut-and-white puppy muzzle just beginning to push through the "
    f"opening shell. {STYLE}",
 "a05_hatchlings":
    f"Inside the nest: five newly hatched Cavalier King Charles Spaniel "
    f"puppies {COLOURS} among broken speckled eggshells, clambering over "
    f"one another with tiny mouths open skyward; one of them is {PUP}. "
    f"{STYLE}",
 "a06_cuddlepup":
    f"Intimate close-up in the nest: {PUP}, sitting among eggshell "
    f"fragments, one huge ear flopped forward over an eye, in a shaft of "
    f"morning light. {STYLE}",
 "a07_feeding":
    f"{MOTHER} alighting on the rim of the large woven twig nest cradled "
    f"in the fork of the old blossoming apple tree, high above the "
    f"orchard floor, ears spread wide like two great wings, a bundle of "
    f"golden bone-shaped dog biscuits held in her mouth; inside the nest "
    f"beneath her, five puppies {COLOURS} scramble over one another with "
    f"mouths agape; one of them is {PUP}. Blossom branches and open air "
    f"behind them — the nest sits in the tree, nowhere near the ground. "
    f"{STYLE}",

 "b01_ear_stretch":
    f"{PUP} standing at the rim of the nest high in the blossoming apple "
    f"tree, enormous ears lifted and streaming in the morning wind like "
    f"two silk banners, the orchard floor far below. {STYLE}",
 "b02_first_leap":
    f"{PUP} launching off the rim of the twig nest high in the "
    f"blossoming apple tree into open air, ears fully spread wide like "
    f"two silky wings, paws tucked, the orchard floor far below him, "
    f"blossom petals swirling in his wake. {STYLE}",
 "b03_tumble":
    f"{PUP} upside down in deep soft meadow grass at the foot of the "
    f"apple tree, all four paws in the air, ears splayed flat on the "
    f"grass like a crashed parachute, petals drifting down onto her "
    f"belly. {STYLE}",
 "b04_soar":
    f"{PUP} in full flight above the blossoming orchard, huge ears "
    f"spread and beating like wings, golden evening light, the treetops "
    f"soft-focused far below. {STYLE}",
 "b05_squadron":
    f"Five young Cavalier King Charles Spaniels flying in loose squadron "
    f"formation low over green hedgerows and late-summer golden fields, "
    f"ears spread like wings; the leader is {PUP}. {STYLE}",

 "b06_playfight":
    f"Deep orchard grass in summer light: a ruby cavalier puppy mid-pounce "
    f"onto {PUP}, both mouths open in mock ferocity as they play-wrestle, "
    f"a tricolour puppy play-bowing beside them, petals scattered. "
    f"{STYLE}",
 "b07_zoomies":
    "Sunset in an orchard meadow: a young Blenheim cavalier puppy "
    "sprinting flat-out in a wide arc, body stretched full length low to "
    "the ground, ears streaming straight behind, turf and petals flying "
    "from his paws, while four puppies of mixed cavalier colours watch "
    f"from the centre of his circle. {STYLE}",
 "b08_stalk":
    f"Low angle through tall golden meadow grass: {PUP} in a crouched "
    f"hunting stalk, body pressed low, one forepaw lifted mid-step, eyes "
    f"locked ahead; in the soft-focus distance a scattered herd of "
    f"bright yellow tennis balls sits grazing in the meadow. {STYLE}",
 "b09_chase":
    f"{PUP} at full sprint across the golden meadow, ears flying, "
    f"closing on dozens of bright yellow tennis balls bouncing and "
    f"scattering away from him in every direction like startled "
    f"gazelle. {STYLE}",
 "b10_release":
    f"{PUP} standing proud in golden evening light, a single yellow "
    f"tennis ball held high in his mouth; around him the rest of the "
    f"tennis-ball herd grazes again, calm, long shadows across the "
    f"meadow. {STYLE}",

 "c01_gathering":
    "Hundreds of Cavalier King Charles Spaniels perched in tidy rows "
    "along the rooftops, chimneys and telephone wires of a golden-stone "
    "English village at cold blue dawn, gathered like swallows before "
    f"migration. {STYLE}",
 "c1b_murmuration":
    "A vast murmuration at dusk over a golden-stone English village: "
    "thousands of flying Cavalier King Charles Spaniels swirling "
    "together in one immense twisting cloud-shape against a deep orange "
    "evening sky, like a starling murmuration — the nearest dogs large "
    "and clearly recognizable as spaniels riding on spread ears, the "
    "farthest dwindling to specks; the flock is a natural mix of all "
    "four Cavalier coat colours — chestnut-and-white Blenheim, "
    "black-white-and-tan tricolour, black-and-tan, and solid ruby — "
    "every visible dog individually distinct in coat and size, no two "
    f"dogs alike. {STYLE}",
 "c02_vformation":
    "A vast V-formation of Cavalier King Charles Spaniels in flight at "
    "high altitude seen from a three-quarter side angle, the V passing "
    "diagonally across frame so each dog's full body is visible — legs "
    "tucked and paddling beneath them, ears spread as wings, bodies in "
    "mid-gallop stride — crossing a dramatic autumn sky of towering "
    "clouds, tiny patchwork landscape far below; the formation is a "
    "natural mix of all four Cavalier coat colours — chestnut-and-white "
    "Blenheim, black-white-and-tan tricolour, black-and-tan, and solid "
    "ruby — every dog individually distinct in coat, size and ear set, "
    f"no two dogs alike, nothing repeated. {STYLE}",
 "c2b_families":
    "In flight among towering autumn clouds: an adult tricolour Cavalier "
    "King Charles Spaniel flying at the front, and trailing behind her a "
    "wobbling line of four puppies of mixed cavalier colours — Blenheim, "
    "ruby, tricolour, black-and-tan — each riding the air on outsized "
    f"spread ears. {STYLE}",
 "c03_stopover":
    f"A flock of Cavalier King Charles Spaniels parachuting down on "
    f"spread ears into a village market square where villagers look up "
    f"with open arms among stalls of sausages and cheese; in the "
    f"foreground, {CUDDLE} descends. {STYLE}",
 "c04_bellyrub":
    f"{CUDDLE} lying flat on her back on warm cobblestones with ears "
    f"spread out on the stone, while the weathered hands of a kneeling "
    f"villager in a wool cardigan rub his belly; behind them waits an "
    f"orderly queue of cavaliers {COLOURS}. {STYLE}",
 "c05_snacks":
    f"Close on weathered human hands offering a sliver of sausage down "
    f"to a seated queue of Cavalier King Charles Spaniels {COLOURS} "
    f"stretching away across the market square; first in the queue is "
    f"{CUDDLE}. {STYLE}",
 "c06_the_look":
    f"Extreme close-up filling the frame: the face of {CUDDLE}, gazing "
    f"directly into the lens with enormous glistening dark eyes, head "
    f"very slightly tilted. {STYLE}",
 "c5b_pups":
    f"In a corner of the village market square: a tumbling heap of "
    f"cavalier puppies {COLOURS} play-wrestling together beside a market "
    f"stall, one mid-pounce with ears flying, watched by an amused "
    f"orderly queue of adult cavaliers. {STYLE}",
 "c5c_shoehunt":
    f"Golden evening light in a cottage hallway: a villager just home "
    f"from the fields steps through the open front door, one worn "
    f"leather boot set down on the flagstones, and {CUDDLE} sprints down "
    f"the hallway at full stretch toward the boot, ears flying, a "
    f"tricolour cavalier racing right behind him. {STYLE}",
 "c07_sofa_peril":
    f"Seen from a cottage doorway at dusk: inside, a deep floral sofa "
    f"glows in warm lamplight, one cavalier already sunk asleep into its "
    f"cushions; on the doorstep in cold blue evening light stands "
    f"{CUDDLE}, looking in. {STYLE}",
 "c08_storm":
    f"A straggling line of Cavalier King Charles Spaniels {COLOURS} "
    "flying through driving rain and ragged grey cloud over a high "
    "mountain pass, ears soaked and heavy, one lightning fork far "
    f"behind them; the lead dog is a chestnut-and-white Blenheim. {STYLE}",

 "d01_arrival_snow":
    "Vast wide shot: a pristine snow-filled alpine valley at dusk under "
    "pink-and-blue winter light, and a long skein of Cavalier King "
    "Charles Spaniels descending toward it out of the sky — the skein a "
    "natural mix of all four Cavalier coat colours, chestnut-and-white "
    "Blenheim, black-white-and-tan tricolour, black-and-tan, and solid "
    f"ruby, every dog individually distinct, no two alike. {STYLE}",
 "d02_cuddlepile":
    "An enormous circular huddle of hundreds of Cavalier King Charles "
    "Spaniels pressed tightly together in falling snow, like emperor "
    "penguins, faint steam rising from the centre of the pile, blue "
    f"winter twilight. {STYLE}",
 "d03_pile_rotation":
    f"Close on the flank of the great cuddle-pile in falling snow: "
    f"{CUDDLE} burrowing into a gap between two larger sleeping "
    f"cavaliers, only her hindquarters and one splayed ear still "
    f"showing, snowflakes caught in her fur. {STYLE}",
 "d04_hot_springs":
    f"A steaming turquoise natural hot spring ringed by deep snowbanks at "
    f"dusk; a dozen Cavalier King Charles Spaniels {COLOURS} soak up to "
    f"their chins, their long ears floating spread out on the water's "
    f"surface, thick steam rising. {STYLE}",
 "d05_spring_bliss":
    f"Extreme close-up: the head of {CUDDLE} resting on a smooth rim "
    f"stone of the steaming hot spring, eyes half closed, ears afloat on "
    f"the turquoise water, snowflakes melting in the rising steam. "
    f"{STYLE}",

 "e01_return_flight":
    "A V-formation of Cavalier King Charles Spaniels flying north over "
    "a greening spring valley, snowmelt rivers shining below, warm "
    "morning light — each dog flies on its own LONG SPREAD EARS held "
    "out like wings, ordinary silky spaniel ears and nothing else: "
    "absolutely no feathered wings, no bird wings, nothing avian on "
    "any dog; the formation a natural mix of all four Cavalier coat "
    "colours, chestnut-and-white Blenheim, black-white-and-tan "
    "tricolour, black-and-tan, and solid ruby, every dog individually "
    f"distinct, no two alike. {STYLE}",
 "e02_courtship":
    f"Two adult Cavalier King Charles Spaniels facing one another on a "
    f"blossoming apple branch: {CUDDLE} holds a deep sideways head-tilt, "
    f"one long ear swung with the tilt, toward {MATE}, who gazes back "
    f"transfixed. {STYLE}",
 "e03_new_nest":
    f"At a woven nest of twigs and wool in the apple-tree fork: {CUDDLE} "
    f"leans in, his nose gently turning one of five goose-sized speckled "
    f"cream eggs, while {MATE} sits curled beside the clutch, blossom "
    f"above them. {STYLE}",
 "e3b_daughter":
    f"Intimate close-up inside the nest in warm June light: {DAUGHTER}, "
    f"sitting among eggshell fragments, the chestnut kiss mark on the "
    f"crown of her head clearly visible, one ear flopped over an eye. "
    f"{STYLE}",
 "e04_sunset":
    f"Silhouette of {CUDDLE} sitting on the topmost branch of an apple "
    f"tree against an enormous amber sunset sky, long ears lifted on the "
    f"breeze. {STYLE}",
 "e05_end_title":
    "A plain black closing card with small white italic serif text, "
    "centred, reading exactly: \"for Cuddlepup\". Nothing else in the "
    "frame, no watermark, no other text.",
}

# ------------------------------------------------------------------ clips ----
# v3 casting note: designed winner "spaniel_narr_hushed" now adopted as
# ElevenLabs voice wdoTgzLEb6GkuKqbzTJW (tier upgrade freed slots,
# 2026-07-31) — kept OFF the film for now; Brian is what the director
# approved. A/B later if she wants a narrator change.

# Per-shot clip ACTION beats. The emitter (make_clips.py) wraps each in
# the motion opener + style/voice/identity locks. NO slowness words
# anywhere — speed comes from active verbs.
MOTION = ("The scene is alive with brisk energetic real-time motion — the "
          "dogs act at full lifelike speed and actions complete quickly; "
          "fur, ears, grass, water and weather all move.")
STYLELOCK = ("The footage stays photorealistic live-action wildlife "
             "documentary film, natural light, long telephoto look, "
             "shallow depth of field; NOT animation, NOT a painting.")
VOICELOCK = ("Nobody speaks and nobody sings; no lips move; there is no "
             "narrator and no voiceover; no on-screen text or captions "
             "appear.")
IDLOCK = ("The dogs keep exactly the coats, markings, faces and ear "
          "colours from the start image and the reference images; each "
          "dog appears exactly once; no extra dogs or people enter the "
          "frame beyond those in the start image.")

CLIPS = {
 "a02_dawn": ("Aerial shot: the camera glides forward over the misty "
     "blossoming orchard treetops; mist drifts and thins, sun rays "
     "strengthen through the trees, blossom petals blow across the "
     "frame."),
 "a03_nest_eggs": ("Locked-off static camera. The tricolour mother "
     "adjusts her position over the clutch, nudges one speckled egg "
     "back under her chest with her nose, then settles; blossom drifts "
     "down past the nest."),
 "a04_hatch": ("Locked-off static camera, extreme close-up. The cracked "
     "egg rocks, the crack widens and spreads, shell fragments lift and "
     "fall away, and the tiny wet puppy muzzle pushes through, breaking "
     "the shell open until the whole head emerges, blinking. The crack "
     "only ever widens; once broken, the shell STAYS broken."),
 "a05_hatchlings": ("Locked-off static camera. The five mixed-colour "
     "hatchlings clamber over one another with mouths opening skyward, "
     "paws paddling; one puppy topples off the heap onto the nest "
     "lining and scrambles back up."),
 "a06_cuddlepup": ("Locked-off static camera, intimate close-up. The "
     "puppy shakes the flopped ear off his eye with a quick head "
     "shake, looks up toward the camera, and tilts his head to one "
     "side."),
 "a07_feeding": ("The camera does not move. The tricolour mother, just "
     "alighted on the nest rim high in the apple tree, leans down and "
     "sets the bundle of golden bone-shaped biscuits among the "
     "puppies, and the puppies surge over one another to reach them, "
     "tails wagging fast. The mother stays standing on the nest rim "
     "from first frame to last, solid and fully visible the whole "
     "clip, watching the puppies eat — she never fades, never "
     "dissolves, never vanishes, never leaves the frame."),
 "b01_ear_stretch": ("Locked-off static camera. Wind gusts lift both of "
     "the puppy's enormous ears; they stream and flutter like banners; "
     "he leans into the gusts, paws gripping the nest rim, blossom "
     "petals whipping past."),
 "b02_first_leap": ("The puppy springs off the nest rim into open air "
     "high in the apple tree; his ears snap out wide like wings; he "
     "wobbles, dips sharply, flaps hard to catch the air — and then "
     "tumbles downward past the blossom branches, dropping below the "
     "nest and out of the bottom of the frame, blossom swirling in "
     "his wake. He falls DOWN toward the orchard floor, never back "
     "into the nest."),
 "b03_tumble": ("The camera does not move. The upside-down puppy rocks, "
     "rolls over onto his paws, shakes grass and petals off in a quick "
     "full-body shake, then looks straight into the camera and gives "
     "one tiny yip — his mouth opens once in a small silent bark, "
     "wide-legged stance, tail up."),
 "b04_soar": ("The puppy flies forward over the orchard treetops, "
     "enormous ears beating like wings in fast strong strokes; he "
     "banks in a wide arc and the camera tracks alongside him, golden "
     "light flaring; the treetops rush past below."),
 "b05_squadron": ("Camera tracks alongside: the five young cavaliers fly "
     "in loose squadron formation low over the hedgerows, ears beating "
     "fast, the formation wobbling; the lead puppy banks and the "
     "others follow raggedly."),
 "b06_playfight": ("Locked-off static camera. The ruby puppy pounces "
     "onto the Blenheim puppy and they tumble over each other "
     "wrestling, mouths open in mock ferocity; the tricolour puppy "
     "play-bows and springs into the tangle."),
 "b07_zoomies": ("The puppy sprints flat-out away from the camera down "
     "the open orchard corridor, shrinking far into the distance at "
     "full speed, turf and petals flying from his paws; then he wheels "
     "around and sprints the whole way back TOWARD the camera, ears "
     "streaming behind him, growing large in frame; the four watching "
     "puppies spin in place to track him."),
 "b08_stalk": ("Locked-off static camera, low angle through the grass. "
     "The puppy creeps forward one deliberate paw at a time in a "
     "hunting crouch, then freezes mid-step, one forepaw raised; in "
     "the distance the herd of tennis balls shifts and rolls in small "
     "hops as it grazes."),
 "b09_chase": ("The puppy explodes into a full sprint toward the herd; "
     "dozens of tennis balls scatter, bouncing wildly away in every "
     "direction; he closes fast on one fleeing ball, ears streaming "
     "flat behind him."),
 "b10_release": ("The puppy parades in a proud high-stepping circle "
     "with the tennis ball held high in his mouth, then sets it down "
     "on the grass; the ball rolls away back toward the grazing herd "
     "and he watches it go, tail wagging."),
 "c01_gathering": ("Locked-off static camera. The rows of cavaliers on "
     "the roof ridge shuffle and resettle, ears fluttering in the cold "
     "wind; two more cavaliers land on the sagging telephone wire and "
     "it bounces under their weight."),
 "c1b_murmuration": ("Locked-off static camera. The vast murmuration "
     "of flying cavaliers turns as one, the cloud-shape twisting and "
     "folding over the village rooftops; the nearest spaniels flap "
     "past on beating ears. The flock keeps its mixed coat colours "
     "from the start image — Blenheim, tricolour, black-and-tan and "
     "ruby — every dog distinct, no two alike."),
 "c02_vformation": ("Camera tracks alongside: the vast V-formation "
     "drives forward through the towering clouds, hundreds of ears "
     "beating in rhythm, cloud streamers rushing past; the formation "
     "rises and the landscape drops away below. The camera stays on "
     "the three-quarter side view from the start image — each dog's "
     "whole body visible, legs paddling in mid-gallop stride beneath "
     "them — and the formation keeps its mixed coat colours: "
     "Blenheim, tricolour, black-and-tan and ruby, every dog "
     "distinct, no two alike."),
 "c2b_families": ("Camera tracks alongside: the tricolour mother flies "
     "steadily at the front while her line of four mixed-colour "
     "puppies wobbles along behind her; the last puppy dips, flaps "
     "frantically, and catches back up to the line."),
 "c03_stopover": ("The flock parachutes down into the market square on "
     "spread ears alone — there are no fabric parachutes and no cords "
     "or strings anywhere, only ears catching the air — dogs touching "
     "down one after another across the cobbles; the villagers raise "
     "their arms in welcome; the Blenheim lands in the foreground and "
     "trots forward."),
 "c04_bellyrub": ("Locked-off static camera. The kneeling villager rubs "
     "the Blenheim's belly vigorously with both hands; the dog's hind "
     "leg kicks in fast reflex thumps, ears spread flat on the "
     "cobbles; the queue of waiting cavaliers shuffles forward one "
     "place."),
 "c05_snacks": ("Locked-off static camera. The weathered hands lower "
     "the sliver of sausage; the first cavalier in the queue takes it "
     "delicately and steps aside chewing; the queue advances one "
     "place and the next cavalier sits up at attention."),
 "c06_the_look": ("Locked-off static camera, extreme close-up. The dog "
     "holds almost perfectly still, gazing into the lens; his eyes "
     "glisten and widen slightly; he blinks once and tilts his head a "
     "few degrees further. The stillness is the shot."),
 "c5b_pups": ("Locked-off static camera. The heap of mixed-colour "
     "puppies wrestles and tumbles; one puppy pounces in ears-first; "
     "another tumbles out of the pile, shakes itself off in a quick "
     "blur, and dives straight back in."),
 "c5c_shoehunt": ("The villager steps through the front door and sets "
     "the worn leather boot down; the Blenheim sprints down the "
     "hallway at full stretch, seizes the boot by its laces, skids on "
     "the flagstones, and races away with it as the tricolour gives "
     "chase."),
 "c07_sofa_peril": ("Locked-off static camera from the doorstep. Inside, "
     "the sleeping cavalier sinks deeper into the sofa cushions; on "
     "the doorstep the Blenheim takes one step toward the warm "
     "lamplight, stops, and looks back over his shoulder toward the "
     "evening sky."),
 "c08_storm": ("The straggling line of cavaliers fights forward through "
     "driving rain, buffeted sideways by gusts, soaked ears beating "
     "heavily; rain streams across the frame; lightning flashes far "
     "behind the mountain ridge. The line keeps its mixed coat "
     "colours exactly as in the start image."),
 "d01_arrival_snow": ("Locked-off static wide shot. The long skein of "
     "cavaliers descends out of the pink dusk sky into the snowy "
     "valley, the line banking down toward the valley floor; loose "
     "snow blows off the drifts. The skein keeps its mixed coat "
     "colours from the start image — Blenheim, tricolour, "
     "black-and-tan and ruby — every dog distinct, no two alike."),
 "d02_cuddlepile": ("Locked-off static camera. Snow falls steadily on "
     "the great circular pile of cavaliers; the pile breathes and "
     "shifts; steam rises from its centre; one outer dog stands, "
     "shakes off snow, and burrows back in against its neighbours."),
 "d03_pile_rotation": ("Locked-off static close-up. The Blenheim "
     "burrows into the gap between the two larger sleeping dogs, "
     "hindquarters wriggling, one splayed ear the last thing to "
     "disappear; the neighbouring dogs shift and close around him; "
     "snowflakes keep falling."),
 "d04_hot_springs": ("Locked-off static camera. Steam billows off the "
     "turquoise water; the soaking cavaliers bob, long ears floating "
     "spread on the surface; one dog paddles across the pool leaving "
     "a V-wake; snow falls into the steam."),
 "d05_spring_bliss": ("Locked-off static extreme close-up. The dog's "
     "eyes drift half closed; his chin slides lower onto the rim "
     "stone; his ears float on the water; steam curls past; a "
     "snowflake lands on his nose and melts."),
 "e01_return_flight": ("Camera tracks alongside: the V-formation drives "
     "north over the greening valley, ears beating strongly, snowmelt "
     "rivers glinting and rushing past below; the formation lifts "
     "over a ridge line into warm light. The formation keeps its "
     "mixed coat colours from the start image — Blenheim, tricolour, "
     "black-and-tan and ruby — every dog distinct, no two alike."),
 "e02_courtship": ("Locked-off static camera. The Blenheim tilts his "
     "head deep to one side and holds it; the ruby's ears rise; she "
     "mirrors the tilt with her own head; blossom petals drift down "
     "between them on the branch."),
 "e03_new_nest": ("Locked-off static camera. The Blenheim leans in and "
     "rolls one speckled egg over with his nose in a quick practised "
     "motion; the ruby adjusts herself around the clutch; both settle "
     "over the eggs as blossom drifts."),
 "e3b_daughter": ("Locked-off static close-up. The newly hatched puppy "
     "shakes eggshell fragments off with a tiny full-body shake, one "
     "ear flopping over her eye; she bows her head, the chestnut kiss "
     "mark catching the light, then looks up."),
 "e04_sunset": ("The camera does not move. Silhouette shot: a steady "
     "breeze streams the dog's long ears and the white feathering of "
     "his tail sideways, rippling his coat; blossom petals blow past; "
     "he turns his head to a calm profile against the enormous amber "
     "sun; lit clouds drift; the orchard sways below. The breeze "
     "keeps his ears and tail moving from first frame to last."),
}
