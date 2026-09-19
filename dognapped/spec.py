# DOGNAPPED — animatic spec (single source of truth).
# Live-action photoreal British heist comedy. Director's script in
# TREATMENT.md (2026-07-27); verbatim script lines are sacred, connective
# dialogue written to match. Cuddlepup is "he". Comedy plays DRY (no score
# under gags); sincerity concentrated in the drop-off stretch.

# speaker -> voice_id. PROVISIONAL cast (account at the 30-voice-slot cap;
# picked from in-account roster + premades — see auditions.html to recast,
# re-TTS is cheap).
CAST = {
    "moz":   "ocFGgrLRV9A0UOoopnFj",   # dognapped_moz_wiry — designed Cockney,
                                       # adopted 2026-08-01 (slot cap lifted);
                                       # rank winner of the fresh preview roll
    "brick": "7rQX8r6PVq3gfJ8rZzyE",   # wc_john_north — warm deep, "Mr Spikes"
                                       # read genuinely affectionate
    "voss":  "VRAN0xryQGUWtDuwToRv",   # Henry — royal, elegant, precise diction
    "mrsf":  "byQMr3answnWiGKk0ZUm",   # wc_enid — mature plummy doting
}

ORDER = [
    # ACT ONE — the worst heist ever
    "a01_sign",
    "a02_asleep",
    "a03_breakin",
    "a04_safe",
    "a05_ball",
    "a06_tag",
    "a07_crowbar",
    "a08_photos",
    "a09_car",
    "t01_title",
    "a10_lair",
    "a11_voss",
    "a12_lick",
    # ACT TWO — accidental dog parents
    "b01_zoomies",
    "b02_wrestle",
    "b03_bug",
    "b04_pee",
    "b05_checkout",
    "b06_receipt",
    "b07_walks",
    "b08_bed",
    "b09_chocolate",
    "b10_rug",
    "b11_cuddles",
    "b12_laps",
    "b13_flea",
    "b14_eyes",
    "b15_opsec",
    "b16_job",
    "b17_bank",
    "b18_patio",
    "b19_board",
    "b20_ears",
    "b21_door",
    "b22_glove",
    "b23_meeting",
    # ACT THREE — the return
    "c01_dropoff",
    "c02_reunion",
    "c03_car",
    "c04_quiet",
    "c05_abort",
    "c06_letter",
    "c07_gate",
    "c08_joy",
    "c09_cctv",
    "c10_end",
]

LINES = {
    "a01_sign": [],
    "a02_asleep": [],
    "a03_breakin": [
        ("moz", "Twenty minutes, in and out. They're in Portugal, the "
                "alarm's older than my nan, and everything in that house "
                "is very expensive and very portable."),
    ],
    "a04_safe": [
        ("moz", "Where's all the stuff? Rich people have stuff. "
                "Candlesticks. Little clocks."),
        ("brick", "Safe."),
        ("moz", "That's not a safe, Brick. That's a bank with a house "
                "round it."),
    ],
    "a05_ball": [
        ("brick", "There's a dog."),
        ("moz", "Ignore it. That's the guard dog. It's luring you."),
        ("brick", "He's brought me a ball."),
    ],
    "a06_tag": [
        ("moz", "...His name is Cuddlepup."),
        ("moz", "The sign says BEWARE. Beware of Cuddlepup."),
    ],
    "a07_crowbar": [
        ("brick", "He's sat on the crowbar."),
        ("moz", "Move him, then."),
        ("brick", "...You move him."),
    ],
    "a08_photos": [
        ("moz", "Look at this. Professional portraits. A birthday cake "
                "shaped like a pheasant. These people are smitten."),
        ("moz", "...We're taking the dog."),
    ],
    "a09_car": [
        ("brick", "He got in by himself."),
        ("moz", "Don't say that out loud, Brick. This is a kidnapping."),
    ],
    "t01_title": [],
    "a10_lair": [
        ("brick", "He makes the place look nice."),
    ],
    "a11_voss": [
        ("voss", "I send you for the contents of a safe. You return "
                 "with... a dog. Do you know what happens to men who "
                 "disappoint me—"),
    ],
    "a12_lick": [
        ("voss", "—we will discuss the asset's ransom value. In the "
                 "morning. Nobody speaks of this."),
    ],

    "b01_zoomies": [
        ("moz", "Listen very carefully. We have your dog. We are "
                "dangerous people, and we are going to run him... until "
                "he is EXHAUSTED."),
    ],
    "b02_wrestle": [
        ("brick", "We will WRESTLE him. Vigorously."),
    ],
    "b03_bug": [
        ("moz", "Your dog will be left... like a BUG. A bug on its back. "
                "With its little legs in the air."),
        ("mrsf", "Sorry — is he doing the tummy thing? He wants his tummy "
                 "rubbed. Oh Gerald, they're MONSTERS."),
    ],
    "b04_pee": [
        ("voss", "The asset has made water. On my lair."),
        ("brick", "He needs walks. Dogs get walked. It's a whole thing."),
        ("moz", "Fine. Pet shop. Leash. In, out, sixty seconds."),
    ],
    "b05_checkout": [
        ("moz", "We're already here."),
    ],
    "b06_receipt": [
        ("voss", "Forty pounds... on a plush hedgehog."),
        ("brick", "His name is Mister Spikes."),
    ],
    "b07_walks": [],
    "b08_bed": [],
    "b09_chocolate": [
        ("voss", "'Is chocolate toxic to dogs.' It is. Profoundly."),
    ],
    "b10_rug": [],
    "b11_cuddles": [
        ("mrsf", "Is he getting his cuddles? He needs a LOT of cuddles."),
        ("moz", "He — yes. Cuddles are ongoing. Round the clock. We run "
                "shifts."),
    ],
    "b12_laps": [
        ("mrsf", "And does he have plenty of space to run around?"),
        ("moz", "He has a dedicated indoor circuit."),
    ],
    "b13_flea": [
        ("mrsf", "His flea medicine is due — he takes it every couple of "
                 "months, it's the chewable one, he thinks it's a treat."),
        ("moz", "Wait, which — the chewable one. Okay. Does brand "
                "matter?"),
    ],
    "b14_eyes": [],
    "b15_opsec": [
        ("moz", "If he whines while we're gone... someone could hear him. "
                "Triangulate the sound. Find the lair."),
        ("brick", "Operational security."),
        ("voss", "He is a liability... unsupervised."),
    ],
    "b16_job": [
        ("voss", "I locked up."),
    ],
    "b17_bank": [
        ("moz", "Non-starter."),
    ],
    "b18_patio": [
        ("brick", "This is nice."),
    ],
    "b19_board": [
        ("moz", "Jewellery place is off. No shade in the car park — he'd "
                "cook."),
        ("brick", "New getaway route goes past the grassy verge. In case "
                  "he needs a pee break. Mid-pursuit."),
    ],
    "b20_ears": [
        ("mrsf", "Good night, Cuddlepup. Be a good boy, darling. We love "
                 "you SO much."),
    ],
    "b21_door": [],
    "b22_glove": [
        ("brick", "It's hers. Mrs. Fairfax's. Fell out of the duffel on "
                  "the night."),
        ("brick", "He won't give it up."),
    ],
    "b23_meeting": [
        ("moz", "We can't do nefarious things with a dog running around. "
                "We've established this. Empirically. He's a liability. "
                "We're professionals. We return the dog, we get back to "
                "work. It's just logistics."),
        ("voss", "Obviously."),
        ("brick", "Obviously."),
    ],

    "c01_dropoff": [],
    "c02_reunion": [],
    "c03_car": [
        ("brick", "I'm not crying."),
        ("moz", "Nobody said anything."),
        ("voss", "...Goodbye, Cuddlepup."),
    ],
    "c04_quiet": [],
    "c05_abort": [
        ("moz", "It didn't feel right."),
        ("brick", "Nothing feels right."),
        ("moz", "He was the worst guard dog in England. And the best "
                "security system I have ever seen."),
    ],
    "c06_letter": [
        ("mrsf", "We have known for weeks. Nobody asks that many "
                 "follow-up questions about flea medicine. We are not "
                 "calling the police. It's only that... he misses his "
                 "walks. Tuesdays and Thursdays. We'll pay."),
    ],
    "c07_gate": [
        ("voss", "It might rain."),
    ],
    "c08_joy": [],
    "c09_cctv": [],
    "c10_end": [],
}

# silent shots hold this long
SILENT_HOLD = {
    "a01_sign": 4.0,
    "a02_asleep": 4.5,
    "t01_title": 4.0,
    "b07_walks": 5.0,
    "b08_bed": 4.5,
    "b10_rug": 5.0,
    "b14_eyes": 5.0,
    "b21_door": 4.5,
    "c01_dropoff": 5.0,
    "c02_reunion": 5.5,
    "c04_quiet": 6.0,
    "c08_joy": 5.5,
    "c09_cctv": 6.0,
    "c10_end": 7.0,
}

# locked-off shots (stillness IS the shot; cctv cameras don't move)
KB_LOCK = {"a01_sign", "t01_title", "c09_cctv", "c10_end"}

# music spans: shot -> cue start ("silence" ends a span).
# Gags dry; the villain gets a cue so the lick can kill it.
MUSIC_MARKS = {
    "a03_breakin": "caper",
    "a05_ball": "silence",
    "a09_car": "caper",
    "a11_voss": "villain",
    "a12_lick": "silence",
    "b07_walks": "domestic",
    "b11_cuddles": "silence",
    "b16_job": "caper",
    "b17_bank": "casing",
    "b19_board": "silence",
    "b20_ears": "missing",
    "b23_meeting": "silence",
    "c01_dropoff": "reunion",
    "c04_quiet": "silence",
    "c06_letter": "missing",
    "c07_gate": "end",
}

# ambience spans: shot -> bed start ("none" ends a span)
AMB_MARKS = {
    "a01_sign": "estate",
    "a03_breakin": "mansion",
    "a10_lair": "lair",
    "b05_checkout": "shop",
    "b06_receipt": "lair",
    "b07_walks": "park",
    "b08_bed": "lair",
    "b16_job": "street",
    "b18_patio": "patio",
    "b19_board": "lair",
    "c01_dropoff": "estate",
    "c04_quiet": "lair",
    "c05_abort": "street",
    "c06_letter": "lair",
    "c07_gate": "estate",
    "c09_cctv": "none",
}

MUSIC_DB = -19.0
AMB_DB = -19.0

# ---------------------------------------------------------------- casting ----
# Natural audition lines (no scripted ellipsis — it reads as hesitation)
AUDITION_LINE = {
    "moz": ("Listen very carefully. We have your dog, and we are "
            "dangerous people. Twenty minutes, in and out. Wait, which — "
            "the chewable one. Okay. Does brand matter?"),
    "brick": ("There's a dog. He's brought me a ball. We will wrestle "
              "him. Vigorously. His name is Mister Spikes. Operational "
              "security."),
    "voss": ("I send you for the contents of a safe. You return with a "
             "dog. We will discuss the asset's ransom value in the "
             "morning. Nobody speaks of this."),
    "mrsf": ("Is he getting his cuddles? He needs a lot of cuddles. His "
             "flea medicine is due, it's the chewable one, he thinks it "
             "is a treat. We love you so much."),
}

# ----------------------------------------------------------------- images ----
# Live action. No slowness words anywhere (they leak into clip prompts).
STYLE = ("Photorealistic live-action cinematic film still from a British "
         "heist comedy, shot on a digital cinema camera with anamorphic "
         "lenses, naturalistic motivated lighting, shallow depth of field, "
         "warm rich colour grade, light film grain. Real photography, not "
         "a painting, not an illustration, no text, no words, no "
         "lettering, no watermark, no borders.")
# variant for frames whose on-screen text IS the shot
STYLE_TXT = ("Photorealistic live-action cinematic film still from a "
             "British heist comedy, shot on a digital cinema camera with "
             "anamorphic lenses, naturalistic motivated lighting, shallow "
             "depth of field, warm rich colour grade, light film grain. "
             "Real photography, not a painting, not an illustration, no "
             "watermark, no borders, no text other than specified.")

# constants: identity only — expression, energy, pose and any wardrobe
# that ARCS are per-shot state
CUDD = ("a small adult Blenheim Cavalier King Charles Spaniel with a "
        "silky pearl-white and rich chestnut coat, a chestnut thumb-print "
        "mark centred on the crown of his head, large round dark eyes, "
        "and long feathered chestnut-and-white ears")
MOZ = ("a wiry man in his early forties with a sharp thin face, restless "
       "dark eyes, a crooked once-broken nose, and short scruffy "
       "sandy-ginger hair and ginger stubble")
BRICK = ("an enormous broad-shouldered man in his late thirties with a "
         "shaved head, heavy brow, and a soft kind face")
VOSS = ("a trim man in his late fifties with slicked-back silver hair, a "
        "neatly trimmed silver beard, pale grey eyes behind rimless "
        "spectacles, austere angular features, and immaculate posture")
MRSF = ("a warm silver-bobbed woman in her late sixties in a quilted "
        "olive jacket and pearls")
MRF = ("a tall balding man in his late sixties in a rumpled tweed "
       "jacket")
# per-scene wardrobe state
MOZ_N = "wearing a black beanie, a dark bomber jacket and dark jeans"
BRICK_N = "wearing a black watch cap and a dark canvas work jacket"
VOSS_TN = "wearing a fitted black rollneck sweater and charcoal trousers"
VOSS_CARD = "wearing a soft dove-grey cardigan over a crisp white shirt"
LAIR = ("a dim concrete basement lair with exposed pipes, a long steel "
        "conference table, green-shaded industrial lamps, and stacked "
        "wooden crates")

# anchors: (name, aspect, prompt, refs) — cuddlepup seeded from the
# planet_spaniel adult anchor (same star, cross-film continuity);
# ps_cuddlepup.png is copied into anchors/ by hand, not generated.
ANCHORS = [
    ("cuddlepup", "2:3",
     f"Character portrait of {CUDD} — the same individual dog as the "
     f"reference image — sitting on a dark concrete floor in a shaft of "
     f"warm lamplight, looking just past the camera, tail mid-sweep. "
     f"{STYLE}", ["ps_cuddlepup"]),
    ("moz", "2:3",
     f"Character portrait of MOZ, {MOZ}, {MOZ_N}, standing against a "
     f"dark concrete wall lit by a single practical lamp, caught "
     f"mid-explanation with both hands raised. {STYLE}", []),
    ("brick", "2:3",
     f"Character portrait of BRICK, {BRICK}, {BRICK_N}, standing against "
     f"a dark concrete wall lit by a single practical lamp, arms at his "
     f"sides. {STYLE}", []),
    ("voss", "2:3",
     f"Character portrait of VOSS, {VOSS}, {VOSS_TN}, seated at the head "
     f"of a long steel table in a pool of lamplight, fingers steepled, "
     f"completely alone in the room — no other people anywhere in frame. "
     f"{STYLE}", []),
    ("fairfaxes", "3:2",
     f"Character portrait of a wealthy married couple: MRS FAIRFAX, "
     f"{MRSF}, and MR FAIRFAX, {MRF}, standing together in front of a "
     f"honey-stone English stately home in daylight. {STYLE}", []),
    ("gate_plate", "16:9",
     f"A tall black wrought-iron double gate set in a honey-stone wall, "
     f"the gravel drive and facade of an English stately home beyond, "
     f"mature oaks, afternoon sun. On the gate hangs a polished brass "
     f"plaque engraved with the exact words \"BEWARE OF GUARD DOG\". "
     f"{STYLE_TXT}", []),
    ("lair_plate", "16:9",
     f"Wide interior of {LAIR}, night, pools of green-white lamplight on "
     f"bare concrete, a metal door with a heavy bolt at the far end; the "
     f"room is completely empty — no people, no figures, nobody. {STYLE}",
     []),
]

REFS = {}
for _s in ["a02_asleep", "a05_ball", "a06_tag", "a07_crowbar", "a09_car",
           "a10_lair", "a12_lick", "b01_zoomies", "b02_wrestle", "b03_bug",
           "b07_walks", "b08_bed", "b09_chocolate", "b11_cuddles",
           "b12_laps", "b14_eyes", "b16_job", "b17_bank", "b18_patio",
           "b20_ears", "b21_door", "b22_glove", "c01_dropoff",
           "c02_reunion", "c08_joy", "c09_cctv"]:
    REFS.setdefault(_s, []).append("cuddlepup")
for _s in ["a03_breakin", "a04_safe", "a05_ball", "a06_tag", "a07_crowbar",
           "a08_photos", "b01_zoomies", "b03_bug", "b04_pee",
           "b05_checkout", "b07_walks", "b13_flea", "b15_opsec", "b16_job",
           "b17_bank", "b18_patio", "b19_board", "b23_meeting", "c03_car",
           "c04_quiet", "c05_abort", "c06_letter", "c07_gate"]:
    REFS.setdefault(_s, []).append("moz")
for _s in ["a04_safe", "a05_ball", "a07_crowbar", "b02_wrestle", "b04_pee",
           "b05_checkout", "b06_receipt", "b07_walks", "b08_bed",
           "b11_cuddles", "b15_opsec", "b16_job", "b17_bank", "b18_patio",
           "b22_glove", "b23_meeting", "c03_car", "c04_quiet", "c05_abort",
           "c06_letter", "c07_gate"]:
    REFS.setdefault(_s, []).append("brick")
for _s in ["a11_voss", "a12_lick", "b04_pee", "b06_receipt",
           "b09_chocolate", "b12_laps", "b15_opsec", "b16_job",
           "b19_board", "b23_meeting", "c03_car", "c04_quiet",
           "c06_letter", "c07_gate"]:
    REFS.setdefault(_s, []).append("voss")
for _s in ["a08_photos", "c02_reunion"]:
    REFS.setdefault(_s, []).append("fairfaxes")
for _s in ["a01_sign", "c01_dropoff", "c07_gate", "c08_joy"]:
    REFS.setdefault(_s, []).append("gate_plate")
for _s in ["a10_lair", "a11_voss", "b10_rug", "b12_laps", "b14_eyes",
           "b19_board", "b23_meeting", "c04_quiet"]:
    REFS.setdefault(_s, []).append("lair_plate")
# cap refs at 4 (dog + two humans + plate worst case)
REFS = {k: v[:4] for k, v in REFS.items()}

FRAMES = {
 # ---- ACT ONE ----
 "a01_sign":
    "Close-up on the polished brass plaque bolted to the black "
    "wrought-iron gate of the stately home in the reference image, "
    "engraved with the exact words \"BEWARE OF GUARD DOG\", afternoon "
    f"sun glinting on the brass, gravel drive out of focus beyond the "
    f"bars. {STYLE_TXT}",
 "a02_asleep":
    f"Seen through the bars of a black wrought-iron gate: {CUDD} fast "
    f"asleep flat on his back on a sunlit gravel drive, all four paws "
    f"in the air, tongue out one side of his mouth, ears spread on the "
    f"gravel. {STYLE}",
 "a03_breakin":
    f"Night exterior of the stately home. MOZ, {MOZ}, {MOZ_N}, crouched "
    f"at a tall sash window prying it open with a crowbar, a huge "
    f"accomplice silhouetted behind him keeping watch, moonlit lawn, "
    f"one warm window glowing upstairs. {STYLE}",
 "a04_safe":
    f"Grand drawing room at night lit only by two torch beams: MOZ, "
    f"{MOZ}, {MOZ_N}, and BRICK, {BRICK}, {BRICK_N}, both beams "
    f"converging on a massive Victorian cast-iron safe, black with gold "
    f"pinstriping and a brass dial, set into the wall between empty "
    f"picture-rail shelves. {STYLE}",
 "a05_ball":
    f"Night interior: BRICK, {BRICK}, {BRICK_N}, kneeling at the huge "
    f"black Victorian safe with a drill, looking down at {CUDD}, who "
    f"sits at his knee having just dropped a yellow tennis ball beside "
    f"the drill bag, tail mid-wag; MOZ, {MOZ}, {MOZ_N}, stares from the "
    f"doorway. {STYLE}",
 "a06_tag":
    f"Extreme close-up at night: a torch beam catching a brass bone-"
    f"shaped tag on the red collar of {CUDD}, engraved with the exact "
    f"word \"CUDDLEPUP\", the dog's chestnut ear and delighted upturned "
    f"face soft in the beam's edge. {STYLE_TXT}",
 "a07_crowbar":
    f"Night interior on a parquet floor: {CUDD} sitting squarely on top "
    f"of a crowbar, gazing up with shining eyes, while MOZ, {MOZ}, "
    f"{MOZ_N}, and BRICK, {BRICK}, {BRICK_N}, crouch on either side "
    f"looking at each other, neither reaching for it. {STYLE}",
 "a08_photos":
    f"A torch beam sweeping a wall of lavish gilt-framed photographs: "
    f"professional studio portraits of {CUDD}, a photo of the couple "
    f"from the reference image in party hats beside the same spaniel "
    f"and a birthday cake shaped like a pheasant, a formal oil painting "
    f"of the spaniel; MOZ, {MOZ}, {MOZ_N}, stares at the wall, torch "
    f"raised. {STYLE}",
 "a09_car":
    f"Night street outside the estate wall: a battered dark getaway "
    f"hatchback with its rear door open, {CUDD} mid-hop onto the back "
    f"seat, tail high, while MOZ, {MOZ}, {MOZ_N}, holds the door and "
    f"looks around nervously. {STYLE}",
 "t01_title":
    "A cinematic title card: the exact word \"DOGNAPPED\" in heavy "
    "white ransom-note-style cut-out letters on black, one letter "
    "replaced by a paw print. No other text, no watermark.",
 "a10_lair":
    f"Wide shot of {LAIR}: in the centre of the bare concrete floor "
    f"stands {CUDD}, radiant under the green-white lamplight, tail a "
    f"blur, investigating a stack of crates, tiny and luminous against "
    f"the grim room. {STYLE}",
 "a11_voss":
    f"VOSS, {VOSS}, {VOSS_TN}, seated at the head of the long steel "
    f"table in {LAIR}, fingers steepled in a pool of lamplight, fixing "
    f"a cold stare down the table at MOZ, {MOZ}, {MOZ_N}, who stands "
    f"twisting his beanie in his hands. {STYLE}",
 "a12_lick":
    f"Close on VOSS, {VOSS}, {VOSS_TN}, at the head of the steel table: "
    f"{CUDD} has both front paws on his chest and is licking his entire "
    f"face, one long ear flung across the man's shoulder; Voss's eyes "
    f"are shut and his composure is collapsing. {STYLE}",

 # ---- ACT TWO ----
 "b01_zoomies":
    f"In {LAIR}: MOZ, {MOZ}, {MOZ_N}, hunched over a burner flip phone "
    f"at the steel table trying to look menacing, while behind him "
    f"{CUDD} tears past in a full-speed blur of ears, mid-zoomies. "
    f"{STYLE}",
 "b02_wrestle":
    f"In {LAIR}: BRICK, {BRICK}, {BRICK_N}, sitting rigid on a sagging "
    f"sofa with {CUDD} cuddled asleep in his lap, leaning sideways to "
    f"growl into the burner phone that MOZ, just out of frame, holds "
    f"toward him. {STYLE}",
 "b03_bug":
    f"In {LAIR}: {CUDD} flopped on his back on the concrete in the "
    f"lamplight, paws in the air, gazing upside-down at MOZ, {MOZ}, "
    f"{MOZ_N}, who stands over him describing him into the burner "
    f"phone with a helpless gesture. {STYLE}",
 "b04_pee":
    f"In {LAIR}: MOZ, {MOZ}, {MOZ_N}, mopping a puddle on the concrete "
    f"with a string mop and a look of horror, BRICK, {BRICK}, "
    f"{BRICK_N}, pointing at the culprit, and VOSS, {VOSS}, {VOSS_TN}, "
    f"standing rigid with his eyes closed; {CUDD} sits beside the "
    f"puddle, deeply pleased. {STYLE}",
 "b05_checkout":
    f"Bright pet-shop checkout: on the conveyor a red leash, a squeaky "
    f"rubber pheasant, a rope tug, and a treat-dispensing ball; MOZ, "
    f"{MOZ}, {MOZ_N}, deadpan at the till while BRICK, {BRICK}, "
    f"{BRICK_N}, stands behind him cradling a plush hedgehog "
    f"protectively in both huge hands. {STYLE}",
 "b06_receipt":
    f"In {LAIR}: VOSS, {VOSS}, {VOSS_TN}, seated at the steel table "
    f"holding a very long till receipt at arm's length between two "
    f"fingers, reading it under the lamp; BRICK, {BRICK}, {BRICK_N}, "
    f"stands opposite holding the plush hedgehog. {STYLE}",
 "b07_walks":
    f"Daytime park path in autumn sun: BRICK, {BRICK}, {BRICK_N}, "
    f"walking {CUDD} on a red leash, the little dog trotting grandly "
    f"ahead, while MOZ, {MOZ}, {MOZ_N}, follows carrying a treat pouch "
    f"and poo bags, both men scanning the park like bodyguards. {STYLE}",
 "b08_bed":
    f"In {LAIR}: BRICK, {BRICK}, in shirtsleeves, sanding a handsome "
    f"half-built wooden dog bed on the steel table, sawdust in the "
    f"lamplight, while {CUDD} sits at his feet supervising, head "
    f"tilted. {STYLE}",
 "b09_chocolate":
    f"In {LAIR}: VOSS, {VOSS}, {VOSS_TN}, at the steel table lit by a "
    f"laptop's glow, a chocolate torte pushed to arm's length, reading "
    f"the screen with grave concern while {CUDD} sits beside his chair "
    f"gazing up at the torte. {STYLE}",
 "b10_rug":
    f"Wide shot of {LAIR} transformed by degrees: a warm patterned rug "
    f"on the concrete, a wicker toy basket, the plush hedgehog sitting "
    f"on its own labelled crate, a whiteboard of heist diagrams with a "
    f"feeding schedule taped in one corner, and {CUDD} asleep in a "
    f"handsome wooden dog bed at the centre. {STYLE}",
 "b11_cuddles":
    f"In {LAIR}: BRICK, {BRICK}, {BRICK_N}, pinned flat on the sagging "
    f"sofa under {CUDD}, who is asleep sprawled across his chest; "
    f"Brick's phone sits on a crate just beyond his outstretched "
    f"fingertips and he is mouthing a word toward MOZ, {MOZ}, {MOZ_N}, "
    f"who holds the burner phone and covers the mouthpiece. {STYLE}",
 "b12_laps":
    f"In {LAIR}: {CUDD} at full sprint rounding the corner of the long "
    f"steel conference table, ears streaming, while VOSS, {VOSS}, "
    f"{VOSS_TN}, and two seated henchmen in dark jackets wait with "
    f"folded hands and papers paused, watching him pass like commuters "
    f"at a level crossing; to one side MOZ, {MOZ}, {MOZ_N}, stands "
    f"holding the burner phone to his ear mid-call. {STYLE}",
 "b13_flea":
    f"In {LAIR}: the burner phone lying flat in the middle of the steel "
    f"table, screen glowing, on speakerphone; MOZ, {MOZ}, {MOZ_N}, "
    f"hunched over the table beside it, writing carefully on a notepad, "
    f"a finger raised for quiet; the concrete walls are bare and "
    f"unmarked — absolutely no graffiti anywhere. {STYLE}",
 "b14_eyes":
    f"Low angle inside {LAIR}, seen from just behind and between the "
    f"three figures in ski masks with duffel bags who stand at the "
    f"metal door with their backs to camera, their dark shoulders "
    f"framing the shot: {CUDD} sits square on the concrete a few feet "
    f"in front of them, face aimed up directly at the three men — and "
    f"so toward the camera — giving the full Cavalier arsenal: "
    f"enormous shining eyes, head tilted, one front paw lifted. "
    f"{STYLE}",
 "b15_opsec":
    f"At the metal door of {LAIR}: MOZ, {MOZ}, {MOZ_N}, ski mask "
    f"pushed up on his forehead, hand on the door bolt, delivering a "
    f"rationalisation; BRICK, {BRICK}, {BRICK_N}, and VOSS, {VOSS}, "
    f"{VOSS_TN}, nodding along much too quickly, duffel bags on "
    f"shoulders. {STYLE}",
 "b16_job":
    f"Night interior of a dark office mid-burglary, torch beams and an "
    f"open floor safe: MOZ, {MOZ}, and BRICK, {BRICK}, both in ski "
    f"masks working the safe, VOSS, {VOSS}, in a ski mask holding not "
    f"a weapon but a red leash, at the end of which {CUDD} sits in a "
    f"tiny harness, delighted. {STYLE}",
 "b17_bank":
    f"Daytime high street: MOZ, {MOZ}, {MOZ_N}, and BRICK, {BRICK}, "
    f"{BRICK_N}, with {CUDD} on his red leash, all three stopped dead "
    f"before the glass door of a grand stone bank, on which hangs a "
    f"small sign with the exact words \"NO DOGS\". {STYLE_TXT}",
 "b18_patio":
    f"Sunlit cafe patio with wrought-iron tables: MOZ, {MOZ}, {MOZ_N}, "
    f"BRICK, {BRICK}, {BRICK_N}, and VOSS, {VOSS}, {VOSS_TN}, having a "
    f"genuinely lovely lunch, while {CUDD} sits up at the fourth chair "
    f"with his nose in a small paper cup of whipped cream. {STYLE}",
 "b19_board":
    f"In {LAIR}: VOSS, {VOSS}, {VOSS_TN}, standing motionless before "
    f"the whiteboard, hands clasped behind his back; the board shows "
    f"heist blueprints in a neat table whose final column is headed "
    f"with the exact words \"DOG OK?\" and filled with a straight "
    f"column of red X marks; MOZ, {MOZ}, {MOZ_N}, points at a map "
    f"with a marker. {STYLE_TXT}",
 "b20_ears":
    f"In {LAIR}: a burner phone on speaker glowing mid-call on the "
    f"steel table, and behind it {CUDD} up on his hind legs peering "
    f"over the back of the sagging sofa, ears lifted high, searching "
    f"the room for the voices. {STYLE}",
 "b21_door":
    f"Night, lamps low: a heavy riveted metal door with a big bolt "
    f"fills the background of the frame, and curled asleep tight "
    f"against its base is {CUDD}, nose pressed into the door's bottom "
    f"gap where a thin line of streetlight leaks in across the "
    f"concrete. {STYLE}",
 "b22_glove":
    f"In {LAIR}: {CUDD} curled in his wooden dog bed around a single "
    f"cream leather lady's glove, chin resting on it; BRICK, {BRICK}, "
    f"{BRICK_N}, crouched down at a respectful distance, watching. "
    f"{STYLE}",
 "b23_meeting":
    f"In {LAIR}: MOZ, {MOZ}, {MOZ_N}, standing at the steel table "
    f"delivering a presentation nobody is enjoying, BRICK, {BRICK}, "
    f"{BRICK_N}, staring at the tabletop, VOSS, {VOSS}, {VOSS_TN}, "
    f"staring at the middle distance; every face is turned carefully "
    f"away from the wooden dog bed in the corner. {STYLE}",

 # ---- ACT THREE ----
 "c01_dropoff":
    f"Dawn at the wrought-iron gate of the stately home from the "
    f"reference image: {CUDD} sitting neatly on the gravel beneath the "
    f"brass plaque, a thick folded document tied to his red collar "
    f"with string, morning mist on the drive behind him. {STYLE}",
 "c02_reunion":
    f"Down the gravel drive in dawn light, the couple from the "
    f"reference image sprint toward the gate — MRS FAIRFAX, {MRSF}, "
    f"dressing gown flying, MR FAIRFAX, {MRF}, in wellingtons — while "
    f"{CUDD} bounds toward them, ears streaming, pure joy. {STYLE}",
 "c03_car":
    f"Through the windscreen of a parked battered dark navy-blue "
    f"hatchback down the street at dawn — the car's paint is dark, not "
    f"red: MOZ, {MOZ}, {MOZ_N}, at the wheel staring ahead, "
    f"BRICK, {BRICK}, {BRICK_N}, beside him with wet eyes and a set "
    f"jaw, VOSS, {VOSS}, {VOSS_TN}, in the back seat with terrible "
    f"posture, all three watching something out of frame. {STYLE}",
 "c04_quiet":
    f"Wide shot of {LAIR}, silent and dim: the empty wooden dog bed in "
    f"the lamplight, the plush hedgehog in its spot on the labelled "
    f"crate, the toy basket, the whiteboard untouched, three men "
    f"seated far apart not talking. {STYLE}",
 "c05_abort":
    f"Night street outside a dark unattended warehouse: MOZ, {MOZ}, "
    f"{MOZ_N}, and BRICK, {BRICK}, {BRICK_N}, walking away from the "
    f"open loading door, ski masks dangling from their hands, heads "
    f"down. {STYLE}",
 "c06_letter":
    f"In {LAIR}: VOSS, {VOSS}, {VOSS_CARD}, reading a handwritten "
    f"letter aloud under the lamp at the steel table, a lint roller "
    f"beside his elbow, while MOZ, {MOZ}, {MOZ_N}, and BRICK, {BRICK}, "
    f"{BRICK_N}, lean in from either side. {STYLE}",
 "c07_gate":
    f"Daytime at the wrought-iron gate from the reference image, brass "
    f"plaque gleaming: waiting at the bars stand MOZ, {MOZ}, {MOZ_N}, "
    f"holding a red leash, BRICK, {BRICK}, {BRICK_N}, holding a yellow "
    f"tennis ball, and VOSS, {VOSS}, {VOSS_CARD}, holding a very small "
    f"folded spaniel-sized yellow raincoat. {STYLE}",
 "c08_joy":
    f"Low wide shot up the gravel drive from the open gate from the "
    f"reference image: {CUDD} at full gallop toward the camera, ears "
    f"flying, gravel scattering, the stately home soft in the sun "
    f"behind him. {STYLE}",
 "c09_cctv":
    f"Grainy black-and-white overhead security-camera still, timestamp "
    f"burned into the corner, harsh monochrome: in a grand hallway two "
    f"masked burglars kneel by a huge Victorian safe while {CUDD} sits "
    f"in front of it offering one paw to the nearer burglar, tail "
    f"mid-wag. {STYLE_TXT}",
 "c10_end":
    "A solid pure black background filling the entire frame edge to "
    "edge — not a physical card, no table, no surface, no borders — "
    "with small white italic serif text centred, reading exactly: "
    "\"for Cuddlepup\". Nothing else in the frame, no watermark, no "
    "other text.",
}

# ------------------------------------------------------------------ clips ----
# Film pass (2026-08-01). Emitted by make_clips.py; assembled by make_film.py.
# Dialogue shots carry their own performed audio (std + per-speaker --audio
# refs, speakers assigned by ref order). Mute shots are silent clips with VO
# overlaid on the assembler timeline. OVERLAY lines are never performed
# on-screen: Mrs Fairfax exists only as a phone voice / letter voice.
# NOTE: the crown thumb-print in CUDD is retired for clips (canon: the mark
# belongs to Cuddlepup's daughter — planet_spaniel v2 correction).

DOG = ("the small adult Blenheim Cavalier King Charles Spaniel with the "
       "pearl-white and chestnut coat and long feathered ears")

MOTION = ("The scene is alive with brisk energetic real-time motion — "
          "everyone acts at full lifelike speed and actions complete "
          "quickly; fabric, fur and ears move naturally.")

STYLELOCK = ("The footage stays photorealistic live-action cinema — a "
             "British heist comedy shot on a digital cinema camera with "
             "anamorphic lenses, naturalistic motivated lighting, shallow "
             "depth of field, warm rich colour grade, light film grain; NOT "
             "animation, NOT a painting. No on-screen text or captions "
             "appear beyond any text already in the start image, which "
             "stays exactly as in the start image.")

MUTELOCK = ("This is a completely silent film: nobody speaks, no lips "
            "move, there is no narrator and no voiceover, no music plays "
            "on screen.")

IDLOCK = ("The location, walls and set dressing stay exactly as in the "
          "start image — no added graffiti, no new furniture, no redecoration. "
          "Every character keeps exactly the face, build and clothes from "
          "the start image and the reference images; the dog keeps exactly "
          "the coat, markings, face and ear colours from the start image "
          "and the reference images; each character and the dog appears "
          "exactly once; no extra people, no extra dogs, no bystanders "
          "enter the frame beyond those in the start image.")

# per-speaker accent sentences; {ref} filled with FIRST/SECOND/THIRD
ACCENT = {
    "moz":   ("MOZ speaks in a fast dry working-class London Cockney "
              "accent — never American, never posh, never theatrical — "
              "his voice matching the {ref} audio reference"),
    "brick": ("BRICK speaks in an unhurried deep plain northern English "
              "accent — never American — his voice matching the {ref} "
              "audio reference"),
    "voss":  ("VOSS speaks in clipped precise upper-class English "
              "received pronunciation — never American — his voice "
              "matching the {ref} audio reference"),
}
SPEECH_CLOSE = ("Only the characters visible on screen speak, mouths "
                "moving naturally in sync with their words; there is no "
                "narrator and no voiceover; nobody offscreen speaks; no "
                "extra dialogue beyond the quoted lines; nobody mutters, hums "
                "or ad-libs.")

STILLS = {"t01_title", "c10_end"}          # text cards stay stills
CAM_LOCK = {"a01_sign", "c09_cctv"}        # + "the camera does not move"

# shot -> line indices overlaid at assembly (not performed on screen)
OVERLAY = {
    "a06_tag": [0, 1],       # moz VO over the tag close-up
    "a10_lair": [0],         # brick VO over the wide
    "b03_bug": [1],          # mrsf phone voice
    "b11_cuddles": [0],      # mrsf phone voice
    "b12_laps": [0],         # mrsf phone voice
    "b13_flea": [0],         # mrsf phone voice
    "b20_ears": [0],         # mrsf on speakerphone
    "b23_meeting": [1, 2],   # voss+brick deadpan "Obviously." over the wide
    "c06_letter": [0],       # mrsf letter voice over voss reading
}
# overlay lines that get the tinny phone EQ at assembly
PHONE = {"b03_bug", "b11_cuddles", "b12_laps", "b13_flea", "b20_ears"}

CLIPS = {
 "a01_sign":
    "Afternoon sun flares and glints across the polished brass plaque; "
    "leaf shadows flutter over the black iron bars; the engraved plaque "
    "stays fixed and sharp. The driveway and lawn beyond the gate stay "
    "completely empty for the whole shot: no people and no animals "
    "appear anywhere. The camera does not move.",
 "a02_asleep":
    f"{DOG} stays fast asleep flat on his back on the gravel, all four "
    "paws in the air; his paws paddle in a dream, an ear flops over, his "
    "tongue lolls further out, his chest rises and falls with deep "
    "sleeping breaths.",
 "a03_breakin":
    f"Night. MOZ, {MOZ}, {MOZ_N}, works the crowbar under the sash window "
    "and levers it open with a quick jerk while whisper-briefing over his "
    "shoulder: “Twenty minutes, in and out. They're in Portugal, the "
    "alarm's older than my nan, and everything in that house is very "
    "expensive and very portable.” He swings a leg over the sill. The "
    "huge silhouetted accomplice behind him keeps watch, head turning.",
 "a04_safe":
    f"Night interior, two torch beams. MOZ, {MOZ}, {MOZ_N}, sweeps his "
    "beam across empty shelves and pulls open a drawer, complaining: "
    "“Where's all the stuff? Rich people have stuff. Candlesticks. "
    f"Little clocks.” BRICK, {BRICK}, {BRICK_N}, holds his beam on "
    "the huge black Victorian safe and says flatly: “Safe.” Moz "
    "turns, stares up at the safe, and says: “That's not a safe, "
    "Brick. That's a bank with a house round it.”",
 "a05_ball":
    f"Night interior. BRICK, {BRICK}, {BRICK_N}, kneels at the safe with "
    f"a drill as {DOG} drops a yellow tennis ball beside the drill bag, "
    "tail wagging hard. Brick looks down and says: “There's a "
    f"dog.” MOZ, {MOZ}, {MOZ_N}, hisses from the doorway: "
    "“Ignore it. That's the guard dog. It's luring you.” The "
    "dog nudges the ball against Brick's knee; Brick softens and says: "
    "“He's brought me a ball.”",
 "a06_tag":
    f"The torch beam steadies on the engraved brass bone-shaped tag as it "
    "turns on the red collar; the engraving stays exactly as in the start "
    f"image; {DOG} tilts his delighted face up into the beam edge, tail "
    "wagging in a blur behind him.",
 "a07_crowbar":
    f"Night, parquet floor. {DOG} sits squarely on the crowbar gazing up "
    f"with shining eyes, tail sweeping the floor. BRICK, {BRICK}, "
    f"{BRICK_N}, crouched on one side, says: “He's sat on the "
    f"crowbar.” MOZ, {MOZ}, {MOZ_N}, crouched opposite, says: "
    "“Move him, then.” They look at each other a long beat; "
    "neither reaches for it; Brick says: “...You move him.”",
 "a08_photos":
    f"Night. MOZ, {MOZ}, {MOZ_N}, pans his torch beam across the wall of "
    "gilt-framed portraits of the spaniel, stopping on the birthday-cake "
    "photograph, and says: “Look at this. Professional portraits. A "
    "birthday cake shaped like a pheasant. These people are smitten.” "
    "A beat; the beam holds; his face resolves into a decision and he "
    "says: “...We're taking the dog.”",
 "a09_car":
    f"Night street. {DOG} hops up onto the back seat of the battered "
    f"hatchback by himself, circles once and settles, tail high. BRICK, "
    f"{BRICK}, {BRICK_N}, watching, says: “He got in by "
    f"himself.” MOZ, {MOZ}, {MOZ_N}, scans the street and hisses: "
    "“Don't say that out loud, Brick. This is a kidnapping.” "
    "and shuts the car door with exaggerated care.",
 "a10_lair":
    f"{DOG} trots across the bare concrete of the lair investigating the "
    "stacked crates, tail a wagging blur, nose working along the floor, "
    "radiant under the green-white lamplight; he glances back over his "
    "shoulder mid-explore.",
 "a11_voss":
    f"VOSS, {VOSS}, {VOSS_TN}, fingers steepled in the lamplight, fixes a "
    f"cold stare down the steel table at MOZ, {MOZ}, {MOZ_N}, who twists "
    "his beanie in his hands. Voss says with icy precision: “I send "
    "you for the contents of a safe. You return with... a dog. Do you "
    "know what happens to men who disappoint me—” and stops "
    "mid-sentence, his eyes flicking down at something rising below the "
    "edge of the table.",
 "a12_lick":
    f"{DOG} has both front paws on the chest of VOSS, {VOSS}, {VOSS_TN}, "
    "and licks his entire face over and over, one long ear flung across "
    "the man's shoulder; Voss keeps his eyes shut, rigid, composure "
    "collapsing, and says between licks in clipped precision: “—"
    "we will discuss the asset's ransom value. In the morning. Nobody "
    "speaks of this.”",
 "b01_zoomies":
    f"MOZ, {MOZ}, {MOZ_N}, hunches over the burner flip phone at the "
    "steel table trying to sound menacing: “Listen very carefully. "
    "We have your dog. We are dangerous people, and we are going to run "
    f"him... until he is EXHAUSTED.” Behind him {DOG} tears past "
    "down the LENGTH of the steel table from the far end toward the "
    "camera, ears streaming, paws drumming the steel, blurs right "
    "past Moz's elbow and leaps off the end of the table out of "
    "frame, then tears back across the concrete floor in the "
    "background the other way; Moz never breaks his stare into the "
    "phone and never looks at the dog.",
 "b02_wrestle":
    f"BRICK, {BRICK}, {BRICK_N}, sits rigid on the sagging sofa with "
    f"{DOG} sprawled asleep across his lap, and leans sideways toward "
    "the burner phone held into frame from the edge, keeping perfectly "
    "still so the dog stays asleep, and whisper-growls into it: “We "
    "will WRESTLE him. Vigorously.”",
 "b03_bug":
    f"{DOG} lies flopped on his back on the concrete, paws in the air, "
    f"tail thumping. MOZ, {MOZ}, {MOZ_N}, stands over him speaking into "
    "the burner phone with a menacing flourish: “Your dog will be "
    "left... like a BUG. A bug on its back. With its little legs in the "
    "air.” Then he holds the phone slightly away from his ear and "
    "listens, looking down helplessly at the happily wiggling dog; while "
    "he listens he does not speak again.",
 "b04_pee":
    f"In the lair: VOSS, {VOSS}, {VOSS_TN}, stands rigid with his eyes "
    "closed and says with terrible control: “The asset has made "
    f"water. On my lair.” BRICK, {BRICK}, {BRICK_N}, points at the "
    "dog and says reasonably: “He needs walks. Dogs get walked. "
    f"It's a whole thing.” MOZ, {MOZ}, {MOZ_N}, wrings the string "
    "mop into a bucket with a look of horror and says: “Fine. Pet "
    "shop. Leash. In, out, sixty seconds.” Beside the puddle "
    f"{DOG} sits deeply pleased, tail sweeping.",
 "b05_checkout":
    f"Bright pet-shop checkout, the red leash and dog toys rolling along "
    f"the conveyor. MOZ, {MOZ}, {MOZ_N}, stands deadpan at the till and "
    "says: “We're already here.” Behind him BRICK, "
    f"{BRICK}, {BRICK_N}, cradles the plush hedgehog protectively in "
    "both huge hands and turns it away from the bagging area.",
 "b06_receipt":
    f"VOSS, {VOSS}, {VOSS_TN}, holds the very long till receipt at arm's "
    "length between two fingers, reading down it under the lamp, and "
    "says with distaste: “Forty pounds... on a plush "
    f"hedgehog.” Across the table BRICK, {BRICK}, {BRICK_N}, pulls "
    "the plush hedgehog a little closer to his chest and says: “His "
    "name is Mister Spikes.”",
 "b07_walks":
    f"Autumn park path. {DOG} trots grandly ahead on the red leash, ears "
    f"bouncing, tail high. BRICK, {BRICK}, {BRICK_N}, holds the leash; "
    f"MOZ, {MOZ}, {MOZ_N}, follows with the treat pouch; both men "
    "continuously scan the park like bodyguards, heads turning in "
    "opposite directions.",
 "b08_bed":
    f"BRICK, {BRICK}, in shirtsleeves, sands the half-built wooden dog "
    "bed with quick even strokes, sawdust drifting through the "
    f"lamplight; he blows the dust off and tests the edge with his "
    f"thumb. At his feet {DOG} supervises, head tilting from one side "
    "to the other.",
 "b09_chocolate":
    f"VOSS, {VOSS}, {VOSS_TN}, lit by the laptop glow, reads the screen "
    "with grave concern and says: “'Is chocolate toxic to dogs.' "
    "It is. Profoundly.” His hand, already sliding the plate with the "
    "chocolate torte toward the spaniel, freezes; he looks guiltily from "
    f"the dog's pleading upturned eyes to the screen and back, wavers a "
    "long beat, then reluctantly draws the plate away out of reach. "
    f"Beside his chair {DOG} tracks the torte with his eyes, ears "
    "drooping as it recedes.",
 "b10_rug":
    f"The transformed lair holds in the lamplight: {DOG} asleep in the "
    "wooden dog bed at the centre, his side rising and falling; he "
    "stretches all four legs, resettles deeper into the bed, and his "
    "tail gives two dreaming thumps.",
 "b11_cuddles":
    f"BRICK, {BRICK}, {BRICK_N}, lies pinned flat on the sofa under "
    f"{DOG}, who sleeps sprawled across his chest; Brick strains his "
    "fingertips toward his phone on the crate just out of reach and "
    f"mouths a silent word. MOZ, {MOZ}, {MOZ_N}, covers the burner "
    "phone's mouthpiece and listens first, then uncovers it and answers "
    "brightly: “He — yes. Cuddles are ongoing. Round the "
    "clock. We run shifts.”",
 "b12_laps":
    f"{DOG} — a genuinely small toy-breed dog, barely knee-height, tiny "
    "next to the furniture and the men — sprints flat-out around the "
    "corner of the long steel table, ears streaming, claws scrabbling "
    "on the turn, and blurs past the "
    f"seated men. VOSS, {VOSS}, {VOSS_TN}, and exactly two henchmen in "
    "dark jackets track him with their eyes only, papers paused, like "
    f"commuters at a level crossing. MOZ, {MOZ}, {MOZ_N}, stands aside "
    "with the burner phone, listens first, then says into it: “He "
    "has a dedicated indoor circuit.” as the dog rockets past "
    "again.",
 "b13_flea":
    f"The burner phone lies flat on the steel table on speakerphone, "
    f"screen glowing up, and stays exactly where it is. MOZ, {MOZ}, "
    f"{MOZ_N}, hunches over the table beside it, writing carefully on "
    "the "
    "notepad, one finger raised for quiet; he listens intently for a "
    "long moment, nodding as he writes, then says into the phone: "
    "“Wait, which — the chewable one. Okay. Does brand "
    "matter?” and underlines something twice.",
 "b14_eyes":
    f"Low angle at the metal door: {DOG} sits square on the concrete "
    "facing the three figures at the door, his shining upturned face "
    "fully visible to them, and deploys the full Cavalier arsenal — "
    "enormous shining eyes aimed straight up at the men, a head tilt to "
    "one side then the other, one front paw lifting. The three figures "
    "in ski masks with duffel bags look down directly into his eyes, "
    "stand frozen, then wilt: shoulders drop, duffel bags sag to the "
    "floor, in unison.",
 "b15_opsec":
    f"At the metal door, ski mask pushed up, hand on the bolt, MOZ, "
    f"{MOZ}, {MOZ_N}, rationalises: “If he whines while we're "
    "gone... someone could hear him. Triangulate the sound. Find the "
    f"lair.” BRICK, {BRICK}, {BRICK_N}, nodding along much too "
    f"quickly, adds: “Operational security.” VOSS, {VOSS}, "
    f"{VOSS_TN}, adjusts his duffel strap and says: “He is a "
    "liability... unsupervised.” All three nod at each other, "
    "entirely convinced.",
 "b16_job":
    f"Torch beams sweep a dark office. MOZ, {MOZ}, and BRICK, {BRICK}, "
    "both in ski masks, work the open floor safe fast, passing bundles. "
    f"VOSS, {VOSS}, in a ski mask, stands holding the red leash; {DOG} "
    "sits in his tiny harness at the end of it, delighted, tail "
    "polishing the floor. Voss says flatly: “I locked up.” "
    "The other two freeze one beat mid-crime, then carry on.",
 "b17_bank":
    f"Daytime high street. MOZ, {MOZ}, {MOZ_N}, BRICK, {BRICK}, "
    f"{BRICK_N}, and {DOG} on his red leash stand stopped dead before "
    "the grand bank's glass door and its small sign; the sign stays "
    "exactly as in the start image. Moz reads it, says: “Non-"
    "starter.” and all three turn on the spot and walk back the "
    "way they came, the dog trotting happily at heel.",
 "b18_patio":
    f"Sunlit cafe patio. {DOG} sits up at the fourth chair with his "
    "nose buried in the little paper cup, coming up with whipped cream "
    f"on his nose. BRICK, {BRICK}, {BRICK_N}, leans back with his tea "
    f"and says contentedly: “This is nice.” MOZ, {MOZ}, "
    f"{MOZ_N}, raises his mug in lazy agreement; VOSS, {VOSS}, "
    f"{VOSS_TN}, very nearly smiles, and catches himself.",
 "b19_board":
    f"MOZ, {MOZ}, {MOZ_N}, taps the map with a marker and says: "
    "“Jewellery place is off. No shade in the car park — he'd "
    f"cook.” BRICK, {BRICK}, {BRICK_N}, traces a route with one "
    "huge finger and says: “New getaway route goes past the grassy "
    "verge. In case he needs a pee break. Mid-pursuit.” VOSS, "
    f"{VOSS}, {VOSS_TN}, stands motionless before the whiteboard, hands "
    "clasped behind his back, staring at the red X column; the board's "
    "text stays exactly as in the start image.",
 "b20_ears":
    f"The burner phone glows mid-call on the steel table. Behind it "
    f"{DOG} rises on his hind legs over the back of the sagging sofa, "
    "ears lifting high; then he scrambles over the sofa back, trots "
    "straight to the steel table and rises up on his hind legs with "
    "both front paws on the table edge, nose stretched toward the "
    "glowing phone, staring at it from point-blank range, ears "
    "swiveling, tail wagging hard, entirely focused on the phone.",
 "b21_door":
    f"Night, lamps low. {DOG} lies curled tight against the base of "
    "the metal door, nose pressed into the bottom gap where the thin "
    "line of streetlight leaks in; his ribs rise and fall; one ear "
    "twitches at a sound outside; the light line flickers as something "
    "passes in the street.",
 "b22_glove":
    f"{DOG} lies curled in the wooden dog bed around the single cream "
    "leather glove, chin resting on it, eyes open. BRICK, {BRICK}, "
    f"{BRICK_N}, crouched at a respectful distance, says quietly: "
    "“It's hers. Mrs. Fairfax's. Fell out of the duffel on the "
    "night.” A beat; the dog's eyes lift to Brick without his "
    "chin leaving the glove; Brick adds: “He won't give it "
    "up.”",
 "b23_meeting":
    f"MOZ, {MOZ}, {MOZ_N}, stands at the steel table delivering a "
    "presentation nobody is enjoying, pacing two steps each way: "
    "“We can't do nefarious things with a dog running around. "
    "We've established this. Empirically. He's a liability. We're "
    "professionals. We return the dog, we get back to work. It's just "
    f"logistics.” He plants both hands on the table. BRICK, "
    f"{BRICK}, {BRICK_N}, stares at the tabletop; VOSS, {VOSS}, "
    f"{VOSS_TN}, stares into the middle distance; every face stays "
    "carefully turned away from the wooden dog bed in the corner.",
 "c01_dropoff":
    f"Dawn mist on the drive. {DOG} sits neatly on the gravel beneath "
    "the brass plaque, the folded document tied to his red collar; his "
    "head turns to track something far up the drive; his tail sweeps "
    "the gravel twice; he stays exactly where he was told to stay.",
 "c02_reunion":
    f"Down the gravel drive in dawn light MRS FAIRFAX, {MRSF}, sprints "
    f"with her dressing gown flying, and MR FAIRFAX, {MRF}, pounds "
    f"after her in wellingtons; {DOG} races straight at them from the "
    "first frame — never turning, never veering away, one continuous "
    "beeline with ears streaming — and launches into her arms in a "
    "joyous wriggling collision; Mr Fairfax drops to his knees beside "
    "them.",
 "c03_car":
    f"Through the windscreen of the parked dark hatchback at dawn: "
    f"BRICK, {BRICK}, {BRICK_N}, wet-eyed with a set jaw, says: "
    f"“I'm not crying.” MOZ, {MOZ}, {MOZ_N}, at the wheel, "
    "staring dead ahead, says: “Nobody said anything.” A long "
    f"beat. VOSS, {VOSS}, {VOSS_TN}, in the back seat with terrible "
    "posture, says quietly: “...Goodbye, Cuddlepup.” Nobody "
    "starts the car.",
 "c04_quiet":
    f"The lair sits dim and silent: the empty wooden dog bed in the "
    "lamplight, the plush hedgehog on its labelled crate. MOZ, "
    f"{MOZ}, {MOZ_N}, VOSS, {VOSS}, {VOSS_TN}, and BRICK, {BRICK}, "
    f"{BRICK_N}, sit far apart from each other, not talking, barely "
    "moving. Moz slowly spins the burner phone once flat on the steel "
    "table; it turns lazily in place like a bottle and drifts to a "
    "stop, ordinary sliding physics, staying flat on the table; nobody "
    "picks it up.",
 "c05_abort":
    f"Night street. MOZ, {MOZ}, {MOZ_N}, and BRICK, {BRICK}, {BRICK_N}, "
    "walk away from the dark warehouse's open loading door, ski masks "
    "dangling from their hands. Moz says: “It didn't feel "
    "right.” Brick says: “Nothing feels right.” Moz "
    "stops, looks back at the door, and says: “He was the worst "
    "guard dog in England. And the best security system I have ever "
    "seen.”",
 "c06_letter":
    f"VOSS, {VOSS}, {VOSS_CARD}, reads the handwritten letter under the "
    "lamp, the lint roller at his elbow; his eyes travel down the page "
    f"and he turns it over; MOZ, {MOZ}, {MOZ_N}, and BRICK, {BRICK}, "
    f"{BRICK_N}, lean in from either side, reading along; at the end "
    "all three look up at each other at once.",
 "c07_gate":
    f"At the wrought-iron gate MOZ, {MOZ}, {MOZ_N}, holds the red "
    f"leash, BRICK, {BRICK}, {BRICK_N}, holds the yellow tennis ball, "
    f"and VOSS, {VOSS}, {VOSS_CARD}, holds up a tiny yellow dog "
    "raincoat with a little hood — obviously cut for a very small dog, "
    "doll-sized in his hands — and shakes it out so its miniature shape "
    "is unmistakable. Voss glances up at the sky, then down at the "
    "little dog coat, and says: “It might rain.” Beyond the bars the "
    "gate begins to swing open.",
 "c08_joy":
    f"{DOG} gallops flat-out down the gravel drive toward the camera, "
    "ears flying straight back, paws pounding, gravel scattering "
    "behind him, tongue out, pure joy; he grows huge in frame and "
    "bursts past the camera position.",
 "c09_cctv":
    f"Grainy monochrome overhead security footage, timestamp fixed in "
    "the corner exactly as in the start image: the two masked burglars "
    f"kneel at the huge safe; {DOG} offers one paw to the nearer "
    "burglar; the burglar takes the paw and shakes it solemnly; the "
    "dog's tail wags. The image stays grainy black-and-white; the "
    "camera does not move.",
}
