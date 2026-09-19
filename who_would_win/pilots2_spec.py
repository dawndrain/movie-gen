# Pilot restages, round 3 (director's notes 2026-08-27).
# GORILLA: the humans are BLOODLUSTED and run a real strategy — one man
# per limb. Two extra gym bros so the limbs are covered. An activist
# ("Save Gary") gets the "bloodlusted" line played over her, then tackles
# a CHALLENGER off the pile instead of the gorilla.
# DASH: Onion-style deadpan sports coverage. The bear starts twenty yards
# BEHIND as a handicap, an aerial shot shows it gaining on both men, and
# it never crosses the line — it pulls up at Dave. Lane two "wins on
# merit". Winner card regenerated accordingly.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import spec as _s

MOTION, PHYSICS, NEG = _s.MOTION, _s.PHYSICS, _s.NEG
STYLE_IMG, TITLE_STYLE = _s.STYLE_IMG, _s.TITLE_STYLE
GARY, FIVE, JUNGLE = _s.GARY, _s.FIVE, _s.JUNGLE
OFFICE, MMA, BLONDE, LITTLE, CHAMP = (_s.OFFICE, _s.MMA, _s.BLONDE,
                                      _s.LITTLE, _s.CHAMP)
BEAR, SPRINT, DAVE, TRACK = _s.BEAR, _s.SPRINT, _s.DAVE, _s.TRACK

CAST = _s.CAST
VO_DIR = "vo_p2"
# INTRO_CLIP = "round4/www_sting"   # broadcast package OFF (Dawn veto 2026-08-28; re-enable only on her sign-off)
TRIM = {"_sting": (0.3, 3.4)}

EP_BED = {"gorilla": "jungle", "dash": "stadium"}
EP_GENRE = {"gorilla": "action", "dash": "action"}
MUSIC = {"gorilla": "gorilla_score", "dash": "dash_score"}

BROS = ("two nearly identical muscular gym bros with short blond hair, "
        "wearing black tank tops, grey shorts and white sneakers")
ACTIVIST = ("a calm young woman with a long brown braid, wearing a "
            "bright green volunteer vest over a white t-shirt, khaki "
            "shorts and hiking boots, holding a small hand-painted "
            "cardboard sign reading SAVE GARY")
SEVEN = f"{FIVE}; and {BROS}"

NOSPEAK = ("No intelligible human speech, dialogue, narration, or "
           "voiceover of any kind, and no on-screen text beyond the "
           "start image; wordless shouts, grunts and battle cries are "
           "allowed; animals and the environment may make natural "
           "sounds.")

# --------------------------------------------------------------- anchors ----
ANCHORS2 = [
    ("bros", "16:9",
     f"{STYLE_IMG} Full-body portrait of {BROS}, standing side by side "
     f"facing the camera in {JUNGLE}, arms crossed, faces clearly "
     "visible. Exactly two men — no one else anywhere in frame, no "
     "animals.", []),
    ("activist", "16:9",
     f"{STYLE_IMG} Full-body portrait of {ACTIVIST}, standing facing "
     f"the camera in {JUNGLE}, serene half-smile, sign held at chest "
     "height with the letters SAVE GARY clearly legible. Exactly one "
     "person — no one else anywhere in frame, no animals.", []),
]

# ---------------------------------------------------------------- frames ----
NEW_FRAMES = [
    ("g2_charge2", "16:9",
     f"{STYLE_IMG} Wide shot of {JUNGLE}. Seven challengers sprint "
     "TOWARD the camera side in full fury, caught mid-stride, faces "
     f"contorted in battle rage, mouths open mid-war-cry: {SEVEN}. At "
     f"the right of frame {GARY} sits on its haunches over a pile of "
     "leafy branches, mid-chew, looking over at them with mild "
     "interest. Exactly seven people and one gorilla — no one else "
     "anywhere in frame.",
     ["anchors/lineup2.png", "anchors/bros.png", "anchors/gary.png"]),
    ("g2b_activist", "16:9",
     f"{STYLE_IMG} In {JUNGLE}: {ACTIVIST} stands perfectly serene in "
     "the foreground at the treeline, sign raised, eyes closed in "
     "peaceful conviction, while behind her the legs and fists of "
     "charging men blur past on both sides, dust and leaves flying. "
     "Exactly one woman in focus — the men are motion-blurred shapes.",
     ["anchors/activist.png", "anchors/lineup2.png"]),
    ("g3_swarm2", "16:9",
     f"{STYLE_IMG} In {JUNGLE}: {GARY} stands upright at center with "
     "natural gorilla proportions, and the plan is in motion — one "
     "muscular gym bro is wrapped around each of the gorilla's legs, "
     f"{MMA} hangs clamped on its right arm, {CHAMP} hauls on its "
     f"left arm, and {OFFICE} clings to its back covering its eyes; "
     f"{BLONDE} and {LITTLE} — he is a little person, standing no "
     "higher than the others' waists — haul on a leg each behind the "
     "bros. The gorilla stands entirely upright and unbothered, "
     "mid-chew. Exactly seven people and one gorilla — no duplicate "
     "people, no extra people.",
     ["anchors/lineup2.png", "anchors/bros.png", "anchors/gary.png"]),
    ("g4_pull2", "16:9",
     f"{STYLE_IMG} In {JUNGLE}: {ACTIVIST} is caught mid flying tackle "
     f"— her sign spinning through the air — arms wrapped around the "
     f"waist of {CHAMP}, dragging him bodily off the arm of {GARY}, "
     "who stands upright examining, with scientific curiosity, "
     f"{MMA} still dangling from its other arm like a bracelet. Around "
     "their feet, scattered in the ferns, lie exactly four others: "
     f"{OFFICE}; {BLONDE}; {LITTLE}; and one gym bro in a black tank "
     "top. Exactly seven men and women plus the woman in the green "
     "vest, one gorilla — each person appears exactly once, no "
     "duplicate people, no extra people.",
     ["anchors/lineup2.png", "anchors/activist.png", "anchors/gary.png"]),
    ("g5_winner2", "16:9",
     f"{STYLE_IMG} In {JUNGLE}: {GARY} sits peacefully on a fallen log "
     f"eating a banana; in front of the gorilla stands {ACTIVIST}, "
     "arms crossed, guarding it and glaring outward at the seven "
     "groaning challengers strewn through the ferns. Across the "
     "bottom of the image, giant distressed yellow block letters "
     "read: WINNER: GARY. No other text anywhere.",
     ["anchors/lineup2.png", "anchors/bros.png", "anchors/activist.png",
      "anchors/gary.png"]),

    ("d2_blocks2", "16:9",
     f"{STYLE_IMG} {TRACK} One single continuous wide shot from the "
     "infield grass. At the CENTER of frame, on the start line, both "
     f"facing to the right, ready to race rightward: {SPRINT} coiled "
     f"in starting blocks in lane two, and {DAVE} standing upright "
     f"doing arm-circle stretches in lane three. At the LEFT edge of "
     "frame, twenty yards back up the track behind the start line, "
     f"{BEAR} crouches low at its own white chalk line, also facing "
     "right, aimed at the runners' backs. In the near foreground a "
     "portly race official in a white polo shirt and red cap holds a "
     "starter pistol to the sky. Exactly three racers and one "
     "official, one seamless photograph, no split panels, no "
     "collage.", ["anchors/runners.png", "anchors/bear.png"]),
    ("d3_aerial", "16:9",
     f"{STYLE_IMG} Aerial drone shot looking steeply down on a red "
     "running track mid-race, white lane lines crisp: in lane two "
     f"{SPRINT} sprints in the lead; well behind him in lane three "
     f"{DAVE} labors along; in lane four {BEAR} gallops flat out, "
     "already level with Dave and visibly gaining on the leader, dust "
     "trailing from its paws. Exactly three racers on the track.",
     ["anchors/runners.png", "anchors/bear.png"]),
    ("d4_dave", "16:9",
     f"{STYLE_IMG} {TRACK} Track-level shot in lane three: {DAVE} "
     "mid-labored-jog, glancing over his shoulder in mild concern; one "
     f"stride behind him {BEAR} looms at full gallop, forepaws "
     "reaching, its shadow already falling across Dave's back. Exactly "
     "one man and one bear — lane two and the finish line are out of "
     "frame.", ["anchors/runners.png", "anchors/bear.png"]),
    ("d5_finish2", "16:9",
     f"{STYLE_IMG} {TRACK} Head-on shot at the finish line: {SPRINT} "
     "breasts the white tape chest-first, arms flung wide, eyes shut "
     "in pure triumph; far behind him, sixty yards back and slightly "
     f"soft with distance, {BEAR} lies settled like a hen on top of "
     f"{DAVE}, who is flattened face-down on lane three with his arms "
     "and tube socks sticking out. Exactly two men and one bear.",
     ["anchors/runners.png", "anchors/bear.png"]),
    ("d6_winner2", "16:9",
     f"{STYLE_IMG} {TRACK} A three-step winners' podium on the infield "
     f"grass: {SPRINT} stands on the tall center step marked 1, a gold "
     "medal around his neck, staring haunted into the middle distance "
     "instead of celebrating. The steps marked 2 and 3 are empty. Far "
     f"behind on the track, {BEAR} still lies contentedly on top of "
     f"{DAVE}, whose arm gives a weak thumbs-up. Across the bottom of "
     "the image, giant distressed yellow block letters read: WINNER: "
     "LANE TWO. Smaller clean white letters below read: ON MERIT. No "
     "other text anywhere.",
     ["anchors/runners.png", "anchors/bear.png"]),
]

# ----------------------------------------------------------------- clips ----
GLOCK2 = (f"The seven challengers are {SEVEN}. The gorilla is {GARY}. "
          f"The setting is {JUNGLE}.")
DLOCK2 = (f"The racers are {SPRINT} in lane two, {DAVE} in lane three, "
          f"and {BEAR} in lane four. The setting is {TRACK}.")

CLIPS = [
    ("g2_charge2", 8,
     f"{MOTION} {PHYSICS} {GLOCK2} The seven challengers sprint "
     "flat-out across the clearing in full battle fury, arms pumping, "
     "mouths open in wordless war cries, closing fast on the gorilla; "
     "the silverback looks up from its pile of branches mid-chew, "
     "watches them come, and takes another unhurried bite. Actions "
     f"complete quickly. {NOSPEAK} {NEG}", ["gary"]),
    ("g3_swarm2", 8,
     f"{MOTION} {PHYSICS} {GLOCK2} The challengers hit the gorilla as "
     "one — a man wraps around each limb, one hauls on each arm, one "
     "leaps onto its back and covers its eyes — and for a moment the "
     "pile actually holds, the gorilla swaying half a step; then the "
     "silverback simply stands up to its full height with all of them "
     "still attached, lifting the men on its arms clear off the "
     "ground, and looks around calmly, chewing. Their legs kick. "
     f"Actions complete quickly. {NOSPEAK} {NEG}", ["gary"]),
    ("g4_pull2", 8,
     f"{MOTION} {PHYSICS} {GLOCK2} A young woman in a bright green "
     "volunteer vest sprints into frame straight at the pile — and "
     "flying-tackles the boxing champion off the gorilla's arm, "
     "dragging him away backward through the ferns by his belt while "
     "he protests. The gorilla peels the MMA fighter off its other "
     "arm with two fingers, sets him down gently in the ferns, and "
     "pats his head once. Actions complete quickly. Slapstick and "
     f"harmless — everyone stays intact. {NOSPEAK} {NEG}", ["gary"]),

    ("d2_blocks2", 8,
     f"{MOTION} {PHYSICS} {DLOCK2} The starter pistol fires with a "
     "puff of white smoke: the sprinter bursts from his blocks at top "
     "speed and Dave lurches into a labored jog — while twenty yards "
     "behind the start line the grizzly explodes off its own chalk "
     "mark at a full gallop, closing the handicap with terrifying "
     f"speed. Actions complete quickly. {NOSPEAK} {NEG}", ["bear"]),
    ("d3_aerial", 8,
     f"{MOTION} {PHYSICS} Aerial drone shot straight down on the red "
     "track: the sprinter leads in lane two at full stride; Dave "
     "labors far behind in lane three; the grizzly gallops flat-out "
     "in lane four, drawing level with Dave and still accelerating "
     "toward the leader. The camera holds steady overhead. Actions "
     f"complete quickly. {NOSPEAK} {NEG}", ["bear"]),
    ("d4_dave", 8,
     f"{MOTION} {PHYSICS} {DLOCK2} The grizzly runs Dave down "
     "mid-track: it bowls him over gently, flattens him face-down "
     "under its bulk, settles down on top of him like a hen on a "
     "nest, and begins contentedly licking the back of his head. "
     "Dave's cheek rests on the track; he exhales and gives up. "
     "Slapstick and harmless — Dave stays intact, conscious, "
     f"resigned. Actions complete quickly. {NOSPEAK} {NEG}", ["bear"]),
    ("d5_finish2", 8,
     f"{MOTION} {PHYSICS} {DLOCK2} The sprinter breasts the white "
     "finish tape chest-first, arms flung wide in triumph, and slows "
     "through a victory strut — then glances back up the track and "
     "slowly lowers his arms: sixty yards behind, the grizzly lies "
     "settled on top of Dave in lane three, licking the back of his "
     "head, Dave's arm giving a weak thumbs-up. Actions complete "
     f"quickly. {NOSPEAK} {NEG}", ["bear"]),
]

# -------------------------------------------------------------- assembly ----
EPISODES = {
    "gorilla": ["g1_title", "g2_charge2", "g2b_activist", "g3_swarm2",
                "g4_pull2", "g5_winner2"],
    "dash": ["d1_title", "d2_blocks2", "d3_aerial", "d4_dave",
             "d5_finish2", "d6_winner2"],
}
ORDER = [s for ep in EPISODES.values() for s in ep]

STILLS = {"g1_title": 3.0, "g2b_activist": 4.5, "g5_winner2": 3.5,
          "d1_title": 3.5, "d6_winner2": 4.0}
KB_LOCK = []

LINES = {
    "_sting": [("ann", "WHO. WOULD. WIN.")],   # unused while package off
    "g1_title": [("ann", "WHO. WOULD. WIN.")],
    "g2_charge2": [("ann", "Seven challengers. Six months of training. "
                           "Every one of them has sworn to finish "
                           "this.")],
    "g2b_activist": [("ann", "All seven are, by their own account, "
                             "fully bloodlusted.")],
    "g3_swarm2": [("ann", "One man per limb. The plan is textbook — and "
                          "for three full seconds, the textbook is "
                          "winning.")],
    "g4_pull2": [("ann", "There is late support. For the gorilla.")],
    "g5_winner2": [("ann", "There is no winner. There is only Gary.")],

    "d1_title": [("ann", "WHO. WOULD. WIN. The hundred-yard dash.")],
    "d2_blocks2": [("ann", "In the interest of fair competition, "
                           "officials have awarded the humans a "
                           "twenty-yard head start.")],
    "d3_aerial": [("ann", "Lane two runs a ten-flat pace. The bear runs "
                          "thirty miles an hour. The math reaches Dave "
                          "first.")],
    "d4_dave": [("ann", "The bear pulls up sixty yards short of the "
                        "line.")],
    "d5_finish2": [("ann", "A personal best — and a famous victory, "
                           "won, the record will show, entirely on "
                           "merit.")],
    "d6_winner2": [("ann", "You don't have to outrun the bear, folks. "
                           "You just have to outrun Dave.")],
}

VO_AT = {}
SUBS = {}
MUTE_CLIPS = set()
SFX = {
    "_sting": [("whoosh_hit", 0.05)],
    "g3_swarm2": [("big_thud", 1.0)],
    "d2_blocks2": [("pistol_crack", 0.2)],
    "d4_dave": [("crowd_gasp", 2.6)],
    "d5_finish2": [("crowd_gasp", 4.8)],
}

AUDITION_LINE = _s.AUDITION_LINE
