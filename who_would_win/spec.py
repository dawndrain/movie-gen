# WHO WOULD WIN? — single source of truth for anchors, frames, clips, VO.
# Shot names are episode-prefixed: g* = gorilla pilot, d* = dash pilot.

# ---------------------------------------------------------------- style ----

STYLE_IMG = (
    "Photorealistic live-action footage, shot on a digital cinema camera, "
    "crisp natural daylight, rich color, deep focus. NOT animation, NOT a "
    "painting, NOT illustration.")

MOTION = (
    "The scene is alive with brisk energetic real-time motion — everyone "
    "acts at full lifelike speed and actions complete quickly; fur, fabric "
    "and foliage move naturally.")

SILENT = (
    "This is a completely silent film: nobody speaks, no lips move, there "
    "is no narrator and no voiceover, no music plays on screen.")

NEG = (
    "The footage stays photorealistic live-action cinema — NOT animation, "
    "NOT a painting. No on-screen text or captions appear beyond any text "
    "already in the start image, which stays exactly as in the start image. "
    "Every character and animal keeps exactly the face, build, fur and "
    "clothes from the start image and the reference images; each appears "
    "exactly once; no extra people and no extra animals enter the frame "
    "beyond those in the start image.")

# ------------------------------------------------------------ characters ----
# Constants carry permanent identity only (no expressions, no energy states).

GARY = ("a massive adult silverback gorilla with a broad silver-saddled "
        "back, deep black fur, heavy brow and huge shoulders")
OFFICE = ("a soft-bodied middle-aged office worker with neat side-parted "
          "brown hair, wearing a short-sleeved white dress shirt, a striped "
          "tie, an ID badge on a lanyard, khaki slacks and black dress "
          "shoes")
MMA = ("a lean shredded MMA fighter with a shaved head and cauliflower "
       "ears, shirtless, wearing black fight shorts and taped fists")
BLONDE = ("an athletic blonde woman with a high ponytail, wearing a pink "
          "athletic top, black leggings and white trainers")
LITTLE = ("a stocky bearded little person with dwarfism, wearing a red "
          "flannel shirt, blue jeans and brown work boots")
CHAMP = ("a hulking heavyweight boxing champion with dark skin, a shaved "
         "head and a thick neck, wearing gold boxing shorts, red boxing "
         "gloves and a heavyweight championship belt")
FIVE = (f"{OFFICE}; {MMA}; {BLONDE}; {LITTLE}; and {CHAMP}")

PHYSICS = (
    "Real physical weight and momentum throughout: bodies obey gravity, "
    "feet stay planted until they push off, nothing floats, nothing "
    "teleports, impacts land with believable force and follow-through.")

BEAR = ("a huge adult grizzly bear with shaggy brown fur and a shoulder "
        "hump, wearing a white paper race bib printed with a large number 4 "
        "tied across its chest")
SPRINT = ("a lean athletic sprinter with short dark hair, wearing a "
          "skin-tight blue and yellow lycra sprint suit and a white race "
          "bib printed with the number 2")
DAVE = ("an average suburban middle-aged dad with thinning brown hair, "
        "wearing a baggy grey cotton t-shirt, khaki cargo shorts, white "
        "calf-high tube socks, running shoes and a white race bib printed "
        "with the number 3")

JUNGLE = ("a sunlit jungle clearing floored with flattened grass, dense "
          "green rainforest walls behind, shafts of morning light")
TRACK = ("an outdoor athletics stadium: a red running track with white "
         "painted lanes, an infield of green grass, low metal bleachers "
         "with a sparse distant crowd far in the background")

# --------------------------------------------------------------- anchors ----
# (name, aspect, prompt, refs)

ANCHORS = [
    ("gary", "16:9",
     f"{STYLE_IMG} Full-body portrait of {GARY}, standing on all fours in "
     f"{JUNGLE}, looking directly at the camera with a calm unimpressed "
     "expression. The gorilla is completely alone — no other animals and no "
     "people anywhere in frame.", []),
    ("lineup2", "16:9",
     f"{STYLE_IMG} Full-body group portrait of exactly five people standing "
     f"shoulder to shoulder in a line facing the camera in {JUNGLE}. From "
     f"left to right: {OFFICE}; {MMA}; {BLONDE}; {LITTLE}; {CHAMP}. All five "
     "stand relaxed with arms at their sides, faces clearly visible, evenly "
     "spaced, full bodies visible head to toe. Exactly five people — no one "
     "else anywhere in frame, no animals.", []),
    ("bear", "16:9",
     f"{STYLE_IMG} Full-body portrait of {BEAR}, standing on all fours on "
     "a red running track, looking directly at the camera. The bear is "
     "completely alone — no people anywhere in frame.", []),
    ("runners", "16:9",
     f"{STYLE_IMG} Full-body portrait of two men standing side by side "
     f"facing the camera on a red running track: on the left, {SPRINT}; on "
     f"the right, {DAVE}. Both stand relaxed, faces clearly visible, full "
     "bodies head to toe. Exactly two people — no one else anywhere in "
     "frame, no animals.", []),
]

# ---------------------------------------------------------------- frames ----
# (name, aspect, prompt, refs) — moment BEFORE the action, never the climax.

TITLE_STYLE = (
    "Bold cinematic versus-poster art, gritty photorealistic composite, "
    "dramatic lighting, filling the entire frame edge to edge — no border, "
    "no frame, no mat.")

FRAMES = [
    ("g1_title", "16:9",
     f"{TITLE_STYLE} The poster is split down the middle by a jagged "
     "yellow lightning bolt. On the left half: five determined humans "
     f"posed like a fight-night team — {FIVE}. On the right half: {GARY}, "
     "chest out, mid-roar. Giant distressed yellow block letters across "
     "the center read: WHO WOULD WIN? Smaller clean white letters below "
     "read: 5 HUMANS vs. 1 SILVERBACK. No other text anywhere.",
     ["lineup2", "gary"]),
    ("g2_entrance", "16:9",
     f"{STYLE_IMG} Wide shot of {JUNGLE}. The five challengers are "
     "caught MID-EMERGENCE from the dense jungle wall: each is still "
     "waist-deep in giant green leaves, one arm sweeping fronds aside, "
     "one leg mid-stride out of the undergrowth, chin up with a cocky "
     f"half-smile — none of them fully out of the foliage yet: {FIVE}. "
     f"At the right of frame {GARY} sits on its haunches over a "
     "pulled-down pile of leafy branches, mid-chew, looking over at "
     "them mildly. Exactly five people and one gorilla — no one else "
     "anywhere in frame.", ["lineup2", "gary"]),
    ("g3_takedown", "16:9",
     f"{STYLE_IMG} In {JUNGLE}: {MMA} is one stride from {GARY}, caught "
     "at FULL sprint, body low in a wrestler's shot, arms reaching for "
     "the gorilla's legs, dirt kicking up behind his feet. The gorilla "
     "stands on all fours at the right of frame, head turning toward "
     "him. Twenty feet behind the fighter the other four challengers "
     f"({OFFICE}; {BLONDE}; {LITTLE}; {CHAMP}) lean forward eagerly, "
     "fists raised, mid-cheer. Exactly five people and one gorilla — no "
     "one else anywhere in frame.", ["lineup2", "gary"]),
    ("g4_combo", "16:9",
     f"{STYLE_IMG} In {JUNGLE}: {CHAMP} is mid-punch, his red left "
     f"glove landing flush on the chest of {GARY}, who stands upright "
     "at center, head rocked slightly back, blinking. At their feet "
     f"{MMA} lies pinned flat on his stomach under the gorilla's "
     f"resting left hand. Nearby {OFFICE} is calmly lying down on his "
     f"back in the grass, hands folded on his chest. In the background "
     f"{BLONDE} and {LITTLE} exchange a look, mid-step backward toward "
     "the treeline. Exactly five people and one gorilla — no one else "
     "anywhere in frame.", ["lineup2", "gary"]),
    ("g5_winner", "16:9",
     f"{STYLE_IMG} In {JUNGLE}: {GARY} sits peacefully on a fallen log "
     f"beside {BLONDE}, each holding one half of a shared banana. Behind "
     f"them, {OFFICE}, {MMA} and {CHAMP} lie sprawled and dazed in the "
     "ferns. Across the bottom of the image, giant distressed yellow "
     "block letters read: WINNER: GARY. No other text anywhere.",
     ["lineup2", "gary"]),

    ("d1_title", "16:9",
     f"{TITLE_STYLE} The poster is split down the middle by a jagged "
     f"yellow lightning bolt. On the left half: {SPRINT} in a sprinter's "
     f"crouch and {DAVE} standing awkwardly beside him. On the right "
     f"half: {BEAR}, mid-roar on a running track. Giant distressed "
     "yellow block letters across the center read: WHO WOULD WIN? "
     "Smaller clean white letters below read: THE 100-YARD DASH. No "
     "other text anywhere.", ["runners", "bear"]),
    ("d2_blocks", "16:9",
     f"{STYLE_IMG} {TRACK} Side-on wide shot of the starting line. In "
     f"lane two, {SPRINT} coiled in starting blocks in a four-point "
     f"crouch. In lane three, {DAVE} standing upright doing arm-circle "
     f"stretches. In lane four, {BEAR} crouched low like a cat about to "
     f"pounce. At the near edge of the track stands a portly race "
     "official in a white polo shirt and red cap, holding a starter "
     "pistol pointed at the sky, leaning away from the bear. Exactly "
     "three racers and one official — the distant crowd stays tiny and "
     "far away in the bleachers.", ["runners", "bear"]),
    ("d3_gun", "16:9",
     f"{STYLE_IMG} {TRACK} Head-on shot down the lanes from the finish "
     f"line: {SPRINT} set in his blocks in lane two, {DAVE} in a "
     f"halfhearted crouch in lane three, {BEAR} coiled in lane four, all "
     "three facing the camera a hundred yards away, holding still on the "
     "start line the instant before the gun. The distant crowd stays "
     "tiny and far away in the bleachers; no one else on the track.",
     ["runners", "bear"]),
    ("d4_finish", "16:9",
     f"{STYLE_IMG} {TRACK} Side-on shot at full stride mid-race, both "
     f"racers moving left-to-right: {SPRINT} sprinting hard in lane two "
     "at the center of frame, and BEHIND him at the left edge of frame, "
     f"three full body-lengths back in lane four, {BEAR} galloping "
     "flat-out, gaining on him, closing the gap. An unbroken white "
     "finish tape stretches across the track twenty yards ahead of the "
     "sprinter at the right edge of frame. Lane three is empty. The "
     "distant crowd stays tiny and far away in the bleachers; no one "
     "else on the track.", ["runners", "bear"]),
    ("d5_winner", "16:9",
     f"{STYLE_IMG} {TRACK} A three-step winners' podium on the infield "
     f"grass: {BEAR} sits upright on the tall center step marked 1, a "
     f"gold medal on a ribbon in its mouth. {SPRINT} stands on the "
     f"step marked 2 with grass stains down one side of his suit. The "
     f"step marked 3 is empty; far behind it, {DAVE} peeks out from "
     "behind the bleachers. Across the bottom of the image, giant "
     "distressed yellow block letters read: WINNER: THE BEAR. No other "
     "text anywhere.", ["runners", "bear"]),
]

# ----------------------------------------------------------------- clips ----
# (name, dur, prompt, refs) — start frame added by make_batch; stills g1/g5/
# d1/d5 are assembler-side Ken Burns holds, not clips.

GLOCK = (f"The five challengers are {FIVE}. The gorilla is {GARY}. "
         f"The setting is {JUNGLE}.")
DLOCK = (f"The racers are {SPRINT} in lane two, {DAVE} in lane three, and "
         f"{BEAR} in lane four. The setting is {TRACK}.")
# d4 lock deliberately omits Dave — lock text summons absent characters
DLOCK4 = (f"The racers are {SPRINT} in lane two and {BEAR} in lane four. "
          f"There are exactly two racers on the track and no one else — "
          f"the man in the grey t-shirt is NOT in this shot. The setting "
          f"is {TRACK}.")

CLIPS = [
    ("g2_entrance", 8,
     f"{MOTION} {PHYSICS} {GLOCK} The five challengers stride out of the "
     "treeline foliage one after another, shoving the huge leaves aside, "
     "chins up, rolling their shoulders and cracking their knuckles, "
     "each settling into a cocky fighting stance in a loose line. The "
     "silverback looks up from its pile of branches mid-chew, looks them "
     "up and down, and takes another unhurried bite. The camera does "
     f"not move. {SILENT} {NEG}", ["lineup2", "gary"]),
    ("g3_takedown", 8,
     f"{MOTION} {PHYSICS} {GLOCK} The MMA fighter is ALREADY at a full "
     "sprint from the very first frame — he closes the last stride "
     "instantly and slams a double-leg takedown into the gorilla's "
     "legs; the impact actually rocks the silverback back one full "
     "step, and the four challengers behind pump their fists and cheer. "
     "Then the gorilla calmly lowers its weight, flattens the fighter "
     "face-down under its chest, and settles on top of him like a "
     "sandbag, resting its chin on one hand. The fighter's legs kick "
     f"uselessly. Actions complete quickly. {SILENT} {NEG}",
     ["lineup2", "gary"]),
    ("g4_combo", 8,
     f"{MOTION} {PHYSICS} {GLOCK} The boxing champion fires a crisp "
     "jab-jab-cross into the standing silverback's chest — real punches "
     "that land clean; the gorilla's head rocks back and it blinks, "
     "genuinely surprised. Then the gorilla gives one open-handed shove "
     "to the champion's chest: he staggers backward three steps and "
     "sits down hard on the grass, skidding to a stop, gloves down. "
     "The office worker calmly lies down flat on his back beside them "
     "and folds his hands. In the background the blonde woman and the "
     "little person turn and jog away toward the treeline. Actions "
     f"complete quickly. {SILENT} {NEG}", ["lineup2", "gary"]),

    ("d2_blocks", 8,
     f"{MOTION} {DLOCK} On the start line: the sprinter settles into his "
     "blocks and freezes in a coiled four-point crouch; Dave windmills "
     "through arm-circle stretches and touches his toes with a grunt; "
     "the grizzly's hindquarters sway side to side like a cat about to "
     "pounce, and it paws twice at the track surface, tearing it. The "
     "race official raises the starter pistol high, arm trembling, and "
     "takes two shuffling steps away from lane four. The camera does "
     f"not move. {SILENT} {NEG}", ["runners", "bear"]),
    ("d3_gun", 8,
     f"{MOTION} {DLOCK} The starter pistol fires with a puff of white "
     "smoke: the grizzly explodes off the line at a full gallop, all "
     "four paws pounding, closing fast toward the camera; the sprinter "
     "bursts from his blocks arms pumping at top speed; Dave takes one "
     "step, then turns ninety degrees, hurdles the lane rope and "
     "sprints off the track toward the bleachers, arms flailing. "
     f"Actions complete quickly. {SILENT} {NEG}", ["runners", "bear"]),
    ("d4_finish", 8,
     f"{MOTION} {PHYSICS} {DLOCK4} The grizzly is BEHIND the sprinter "
     "and closing fast: it gallops up from three body-lengths back and "
     "RUNS HIM DOWN one stride before the finish line — it bowls him "
     "over and flattens him face-down on the track under its bulk, "
     "then clamps its jaws gently on the back collar of his sprint "
     "suit like a mother cat carrying a cub, drags him the final "
     "stride, and bursts through the white finish tape with the "
     "sprinter dangling from its mouth — the tape snaps across the "
     "bear's chest. Past the line the bear sets the sprinter down "
     "flat, plants one forepaw on his back, and roars in triumph. "
     "Slapstick and harmless — the sprinter stays intact and unhurt, "
     "conscious, exasperated. The camera tracks right with the "
     f"racers. Actions complete quickly. {SILENT} {NEG}",
     ["runners", "bear"]),
]

# -------------------------------------------------------------- assembly ----
# ORDER drives both the animatic and the film; stills are Ken Burns holds.

ORDER = ["g1_title", "g2_entrance", "g3_takedown", "g4_combo", "g5_winner",
         "d1_title", "d2_blocks", "d3_gun", "d4_finish", "d5_winner"]

EPISODES = {
    "gorilla": ["g1_title", "g2_entrance", "g3_takedown", "g4_combo",
                "g5_winner"],
    "dash": ["d1_title", "d2_blocks", "d3_gun", "d4_finish", "d5_winner"],
}

STILLS = {"g1_title": 3.0, "g5_winner": 3.5, "d1_title": 3.5, "d5_winner": 4.0}
KB_LOCK = []          # stills that must hold locked-off (none — all push)

# announcer VO, one line per shot (assembly-side, bridges into the clip)
CAST = {"ann": "tvwbgWXb5Dd8aw44eDZg"}  # www_announcer_trailer_bass_2 (deep)
# Dawn prefers the deep voice. The 2026-08-26 "unintelligible" verdict was
# a false accusation — the real culprit was the stereo-segment half-speed
# concat bug in make_film.py. fight_gravel_1 = lO4nTIBucCc17CoHqL3T (backup).
LINES = {
    "g1_title": [("ann", "WHO. WOULD. WIN.")],
    "g2_entrance": [("ann", "Five challengers. One silverback. The humans "
                            "came prepared. Gary was having breakfast.")],
    "g3_takedown": [("ann", "The takedown LANDS! Gary moves an entire "
                            "step. Gary sits down. The fighter is now "
                            "furniture.")],
    "g4_combo": [("ann", "A clean one-two! Gary felt that one. Gary "
                         "replies with... one arm.")],
    "g5_winner": [("ann", "There is no winner. There is only Gary.")],

    "d1_title": [("ann", "WHO. WOULD. WIN. The hundred-yard dash.")],
    "d2_blocks": [("ann", "Lane two: a regional sprint champion. Lane "
                          "three: Dave. Lane four: six hundred pounds of "
                          "grizzly bear.")],
    "d3_gun": [("ann", "And they're away! The grizzly hits thirty miles an "
                       "hour. Dave has left the venue entirely.")],
    "d4_finish": [("ann", "The bear takes the tape! And the champion. The "
                          "bear takes everything.")],
    "d5_winner": [("ann", "You don't have to outrun the bear, folks. You "
                          "just have to outrun Dave.")],
}

# one-shot SFX layered at assembly (clips are silent): shot -> [(name, at_sec)]
SFX = {
    "g3_takedown": [("big_thud", 2.2)],
    "d3_gun": [("pistol_crack", 0.05), ("crowd_gasp", 2.8)],
    "d4_finish": [("crowd_gasp", 2.2), ("bear_roar", 5.6)],
}

AUDITION_LINE = (
    "WHO. WOULD. WIN. Tonight: five ordinary humans step into the jungle "
    "against one silverback gorilla. The humans have a plan. The gorilla "
    "has four hundred pounds of not caring. There is no winner. There is "
    "only Gary.")
