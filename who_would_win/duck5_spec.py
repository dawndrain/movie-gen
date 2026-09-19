# Round 5 — duck_horses horror pass (director's notes 2026-08-28/29).
# Three notes: (1) horsenado horses were pony-scale — frame-rooted, regen
# with hard duck-scale anchors + real mallards in the herd for scale;
# (2) the chase becomes a fast-cut monster-movie sequence (heels, look-
# back, trip, tree-hide, fence vault); (3) the drake gets motivation with
# no announcer quip: the man is recast loaf-coded (pasty, tan quilted
# puffer), cuddles his tiny horses in the drake's pond, and a drake-POV
# "predator vision" insert shimmers him into a loaf. Subtitle device
# carries it: "Bread." / "BREAD." Score via SCORE_WINDOWS: comedy cue
# dies at the cuddle cut, silence through trigger/chase/hide (heartbeat
# SFX instead), returns at the fence vault.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import spec as _s
import slate_spec as _v1
import round4_spec as _r4

MOTION, NEG = _s.MOTION, _s.NEG
STYLE_IMG, TITLE_STYLE = _s.STYLE_IMG, _s.TITLE_STYLE
NOSPEAK = _v1.NOSPEAK
PHYSICS = _r4.PHYSICS

VO_DIR = "vo5"
CAST = {"ann": _s.CAST["ann"]}

EP_BED = {"duck_horses": "park"}
MUSIC = {"duck_horses": "duck_horses_score"}

# identity constants — permanent identity only, no expression/state (law)
LOAF = ("a pasty doughy middle-aged man with a soft round pale face, short "
        "sandy hair and sloping round shoulders, wearing a light tan "
        "quilted puffer jacket over a cream shirt, khaki trousers and "
        "brown walking shoes")
DRAKE = ("a colossal mallard drake the size of a draft horse, iridescent "
         "green head, yellow bill, white neck ring, chestnut breast, "
         "gray body, orange webbed feet")
TINY = ("tiny horses, each exactly the size of a mallard duck — backs no "
        "higher than a man's mid-shin, about thirty-five centimeters at "
        "the shoulder, with tiny hooves the size of coins")
ALONE = ("Completely alone — no other people anywhere in frame. No text "
         "anywhere.")

# ---------------------------------------------------------------- frames ----
# (name, aspect, prompt, refs) — refs relative to who_would_win/
NEW_FRAMES = [
 ("duck_horses_b1_tiny2", "16:9",
  f"{STYLE_IMG} Nature-documentary framing: a municipal park lawn beside "
  f"a shallow creek at soft dawn. {LOAF} stands ankle-deep in a flowing "
  f"herd of one hundred {TINY}, galloping in a swirling river around his "
  "feet and over his shoe-tops. Scale is unmistakable: the herd reaches "
  "only to his mid-shin, far below his knees. Three ordinary mallard "
  "ducks stand calmly in the middle of the herd at exactly the same "
  f"shoulder height as the horses. He looks down at the herd. {ALONE}",
  ["anchors/loaf_man.png"]),

 ("duck_horses_b2_trigger", "16:9",
  f"{STYLE_IMG} A municipal park duck pond at soft dawn. {LOAF} sits in "
  "the shallow water at the pond edge facing the camera, cradling three "
  f"{TINY} in his arms and lap, a few more wading around him. Behind "
  "him, out in the pond, only the low dark back and head of an enormous "
  "duck break the water surface, mostly submerged, barely visible — a "
  "long dark shape in the water like a crocodile. He does not see it. "
  f"{ALONE}", ["anchors/loaf_man.png", "anchors/drake_ref.png"]),

 ("duck_horses_b2_pov", "16:9",
  f"{STYLE_IMG} Shot from the high point of view of a giant duck, "
  f"looking steeply down from twice a man's height: {LOAF} sits in the "
  "pond shallows directly below, twisted around to look up into the "
  "camera, clutching one tiny duck-sized horse to his chest, his pale "
  f"round face large and clear in the frame. {ALONE}",
  ["anchors/loaf_man.png"]),

 ("duck_horses_b3_chase", "16:9",
  f"{STYLE_IMG} {LOAF} sprints directly toward the camera across an "
  "empty park lawn at dawn, mouth open, arms pumping, jacket flapping; "
  f"close behind him {DRAKE} charges in pursuit, wings half-spread, "
  f"bill open mid-honk, gaining on him. {ALONE}",
  ["anchors/loaf_man.png", "anchors/drake_ref.png"]),

 ("duck_horses_b3_heels", "16:9",
  "Photorealistic live-action cinema still, ground-level shot at ankle "
  "height on dawn park grass: in the near foreground a running man's "
  "brown walking shoes and khaki trouser cuffs mid-sprint away from the "
  "camera, torn grass flying; two paces behind them, two enormous "
  "orange webbed duck feet, each wider than a trash-can lid, slap the "
  f"turf in pursuit. Only feet and legs visible, no faces. {ALONE}",
  []),

 ("duck_horses_b3_look", "16:9",
  f"{STYLE_IMG} Close tracking shot: {LOAF} mid-sprint across the dawn "
  "park, face turned back over his shoulder, eyes wide; filling the "
  "background directly behind his shoulder, the giant drake's iridescent "
  "green head and huge open yellow bill lunge after him, blurred trees "
  f"beyond. His face is large in frame. {ALONE}",
  ["anchors/loaf_man.png", "anchors/drake_ref.png"]),

 ("duck_horses_b3_trip", "16:9",
  f"{STYLE_IMG} {LOAF} sprawled on the dawn park grass where he has "
  "just fallen, propped on his elbows, twisted around to look back up "
  "past the camera, legs tangled, scattered leaves around him. The duck "
  f"is NOT in this frame. {ALONE}", ["anchors/loaf_man.png"]),

 ("duck_horses_b3_hide", "16:9",
  f"{STYLE_IMG} {LOAF} pressed flat against the trunk of a thick oak "
  "tree in the dawn park, back to the bark, one hand clamped over his "
  "own mouth, eyes wide, looking sideways. The park around the tree is "
  f"empty and still. The duck is NOT in this frame. {ALONE}",
  ["anchors/loaf_man.png"]),

 ("duck_horses_b3_fence", "16:9",
  f"{STYLE_IMG} {LOAF} sprints toward a waist-high black wrought-iron "
  "park fence a few paces ahead of him, arms pumping; behind him across "
  f"the lawn {DRAKE} charges in pursuit, wings spread wide, bill open. "
  f"A paved path lies beyond the fence. {ALONE}",
  ["anchors/loaf_man.png", "anchors/drake_ref.png"]),

 ("duck_horses_z_winner2", "16:9",
  f"{STYLE_IMG} A dawn municipal park lawn: {DRAKE} sits contentedly "
  f"folded like a nesting hen on top of {LOAF}, who lies face-down "
  "flattened on the grass with one arm extended, giving a weary "
  "thumbs-up. Gathered in a loose circle around them, a herd of "
  f"{TINY} watches, with three ordinary mallard ducks standing among "
  "them at the same shoulder height. Across the bottom of the image, "
  "giant distressed yellow block letters read: WINNER: THE DUCK. No "
  "other text anywhere. No other people anywhere in frame.",
  ["anchors/loaf_man.png", "anchors/drake_ref.png"]),
]

# ---------------------------------------------------------------- clips ----
# (name, dur, prompt, genre)
CLIPS = [
 ("duck_horses_b1_tiny2", 8,
  f"{MOTION} {PHYSICS} A herd of one hundred tiny duck-sized horses "
  "gallops in a swirling circling river around the standing man's feet, "
  "manes streaming, hooves drumming; he bends and lifts one tiny "
  "rearing horse at arm's length, overwhelmed and delighted, as the "
  "herd keeps flowing around his shins. The three ordinary mallard "
  "ducks stand calmly in the stream of horses, unbothered. The tiny "
  "horses stay exactly duck-sized, no taller than his mid-shin, from "
  f"first frame to last. The camera does not move. {NOSPEAK} {NEG}",
  "comedy"),

 ("duck_horses_b2_trigger", 8,
  f"{MOTION} {PHYSICS} The man sits in the pond shallows cuddling the "
  "tiny horses in his lap, scratching one under its chin, completely "
  "absorbed; behind him the enormous duck rises silently out of the "
  "pond to its full towering height, water streaming off its chest and "
  "wings, and looks down at the back of his head. He never turns "
  "around; the duck stays behind him and does not attack. The camera "
  f"does not move. {NOSPEAK} {NEG}", "horror"),

 ("duck_horses_b2_pov", 8,
  f"{MOTION} {PHYSICS} High point-of-view shot looking steeply down: "
  "the seated man twists around and looks up directly into the camera; "
  "then his entire body shimmers like heat-haze and transforms into a "
  "giant golden-brown crusty loaf of bread sitting upright in the "
  "shallows — the change starts at his jacket and spreads outward in "
  "one direction only until every part of him is bread, and once "
  "turned he STAYS a loaf of bread to the last frame; the tiny horses "
  f"scatter away through the water. {NOSPEAK} {NEG}", "horror"),

 ("duck_horses_b3_chase", 8,
  f"{MOTION} {PHYSICS} The man sprints directly toward the camera "
  "across the empty park lawn in terror, arms pumping, jacket flapping; "
  "the colossal mallard drake charges after him with fast bounding "
  "waddling strides, wings half-spread, honking, gaining on him with "
  f"every stride. Actions complete quickly. {NOSPEAK} {NEG}", "horror"),

 ("duck_horses_b3_heels", 5,
  f"{MOTION} {PHYSICS} Ground-level shot: the man's shoes pound toward "
  "and past the camera at a flat sprint, tearing up grass; the two "
  "enormous orange webbed feet slap the turf close behind them, each "
  "impact heavy, kicking up mud, closing the gap stride by stride. "
  f"Only feet and legs in frame. {NOSPEAK} {NEG}", "horror"),

 ("duck_horses_b3_look", 5,
  f"{MOTION} {PHYSICS} Close tracking shot moving with the sprinting "
  "man: he glances back over his shoulder and the giant bill SNAPS shut "
  "just behind his shoulder with a loud clack; he whips his head "
  "forward and finds another gear, sprinting harder. The camera tracks "
  f"with him. {NOSPEAK} {NEG}", "horror"),

 ("duck_horses_b3_trip", 5,
  f"{MOTION} {PHYSICS} The fallen man scrambles backward on his elbows "
  "and heels across the grass, fast and desperate, as a huge dark wing "
  "shadow sweeps over him and the ground shakes with heavy approaching "
  "footfalls; he rolls over, shoves himself up and sprints out of "
  f"frame. Actions complete quickly. {NOSPEAK} {NEG}", "horror"),

 ("duck_horses_b3_hide", 8,
  f"{MOTION} {PHYSICS} The man holds absolutely still against the oak "
  "trunk, hand clamped over his mouth, chest rising and falling; one "
  "enormous orange webbed foot steps deliberately into frame beside "
  "the tree and presses slowly into the grass; he squeezes his eyes "
  "shut and presses harder into the bark. The camera does not move. "
  f"{NOSPEAK} {NEG}", "horror"),

 ("duck_horses_b3_fence", 8,
  f"{MOTION} {PHYSICS} The man reaches the waist-high iron fence at a "
  "dead sprint and vaults it hard, tumbling over onto the paved path "
  "and scrambling straight back up to his feet; the colossal drake "
  "pulls up short at the fence behind him, spreads its wings wide and "
  "honks at him over the rail, bill wide open. Actions complete "
  f"quickly. {NOSPEAK} {NEG}", "comedy"),
]

# --------------------------------------------------------------- episode ----
EPISODES = {
 "duck_horses": ["duck_horses_t0_title", "duck_horses_t1_tape",
                 "duck_horses_b0_habitat", "duck_horses_b1_tiny2",
                 "duck_horses_b1b_pond", "duck_horses_b2_trigger",
                 "duck_horses_b2_pov", "duck_horses_b3_chase",
                 "duck_horses_b3_heels", "duck_horses_b3_look",
                 "duck_horses_b3_trip", "duck_horses_b3_hide",
                 "duck_horses_b3_fence", "duck_horses_z_winner2"],
}

STILLS = {"duck_horses_t0_title": 3.0, "duck_horses_t1_tape": 5.0,
          "duck_horses_z_winner2": 4.0}

LINES = {
 "duck_horses_t0_title": [("ann", "WHO. WOULD. WIN.")],
 "duck_horses_t1_tape": [("ann", "A hundred horses the size of ducks. "
                                 "One duck the size of a horse. He has "
                                 "agreed to fight both.")],
 "duck_horses_b0_habitat": [("ann", "The duck-sized horse is native to "
                                    "the living rooms of North America, "
                                    "where the herds graze at dawn.")],
 "duck_horses_b1_tiny2": [("ann", "The herd is intact, and committed. "
                                  "Each hoof lands with the force of a "
                                  "firm handshake.")],
 "duck_horses_b1b_pond": [("ann", "The horse-sized duck is native to "
                                  "municipal ponds, where a drake "
                                  "requires ninety loaves a day.")],
 "duck_horses_b2_trigger": [("ann", "The drake knows every park regular "
                                    "by face. It knows exactly who "
                                    "brings bread.")],
 "duck_horses_z_winner2": [("ann", "The man clears the fence at a "
                                   "personal best. The decision is "
                                   "unanimous.")],
}

# trims into the source clips, set from the timing strips 2026-08-29
TRIM = {
 "duck_horses_b0_habitat": (0.0, 6.5),
 "duck_horses_b1_tiny2": (0.0, 7.5),
 "duck_horses_b1b_pond": (0.0, 7.5),
 "duck_horses_b2_trigger": (0.0, 7.0),
 "duck_horses_b2_pov": (0.5, 8.0),     # transform done ~5.5 local
 "duck_horses_b3_chase": (1.0, 4.5),
 "duck_horses_b3_heels": (0.5, 2.5),
 "duck_horses_b3_look": (0.0, 2.0),
 "duck_horses_b3_trip": (0.5, 4.0),
 "duck_horses_b3_hide": (1.5, 8.0),    # foot enters ~5.5 source
 "duck_horses_b3_fence": (0.0, 8.0),   # vault 3-5, drake at rail ~6.5
}

# animal-translation subtitles — (text, t0, t1) in trimmed-shot-local time
SUBS = {
 "duck_horses_b2_pov": [("Bread.", 5.6, 7.5)],
 "duck_horses_b3_fence": [("BREAD.", 6.5, 8.0)],
}

# per-shot one-shot SFX — (name, at_seconds[, dB_under_anchor])
SFX = {
 "duck_horses_b1b_pond": [("duck_honk", 5.2)],
 "duck_horses_b2_pov": [("duck_honk", 5.5, 6)],
 "duck_horses_b3_chase": [("heart_fast", 0.0, 12)],
 "duck_horses_b3_heels": [("heart_fast", 0.0, 12)],
 "duck_horses_b3_look": [("heart_fast", 0.0, 12)],
 "duck_horses_b3_trip": [("heart_fast", 0.0, 12)],
 "duck_horses_b3_hide": [("heart_slow", 0.0, 12)],
 "duck_horses_b3_fence": [("duck_honk", 6.4, 6)],
}

MUTE_CLIPS = set()

# score plays only inside these windows; the silence between IS the
# false-safe beat (comedy cue dies at the cuddle cut, returns at the vault)
SCORE_WINDOWS = {
 "duck_horses": [("duck_horses_t1_tape", "duck_horses_b2_trigger"),
                 ("duck_horses_b3_fence", None)],
}
