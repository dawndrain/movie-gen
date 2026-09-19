# Round 5 — GARY FOOTBALL rebuild (director's notes 2026-08-28 night).
# Announcer OUT except the title card: the sports-movie parody carries its
# own sincerity in the score and the faces (walmart precedent). Three new
# beats Dawn picked: rival film-room scouting session, ref huddle over the
# rulebook (the Air Bud joke done as a picture, never the line), and the
# reluctant slow-clap from the rival still dangling off the bench awning.
# Both on-field shots restaged from practice-vibe frames to a packed
# Friday-night HOMECOMING game (the old snap frame had NO stands at all —
# and NEG pins the field to whatever the start frame shows; the old maul
# frame was broad daylight, a straight continuity break, likely fed by
# STYLE_IMG's "crisp natural daylight" line — night shots here use
# STYLE_NIGHT instead).
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import spec as _s
import slate_spec as _v1
import round4_spec as _r4

MOTION, NEG = _s.MOTION, _s.NEG
PHYSICS = _r4.PHYSICS
NOSPEAK = _v1.NOSPEAK
GARYF, CHEER = _r4.GARYF, _r4.CHEER

VO_DIR = "vo5"
CAST = {"ann": _s.CAST["ann"]}

STYLE_NIGHT = (
    "Photorealistic live-action footage, shot on a digital cinema camera, "
    "a high-school stadium at night under blazing floodlights, rich color, "
    "deep focus. NOT animation, NOT a painting, NOT illustration.")
STYLE_DARKROOM = (
    "Photorealistic live-action footage, shot on a digital cinema camera, "
    "a dark team film-review room lit only by the projector beam, deep "
    "focus. NOT animation, NOT a painting, NOT illustration.")

# the Homecoming dressing, restated in every game frame (frame decides the
# field's population — see NEG)
HOMECOMING = (
    "It is a packed Friday-night HOMECOMING game: bleachers full of "
    "roaring fans in navy home colors, a long hand-painted banner reading "
    "HOMECOMING on the fence, a glowing stadium scoreboard far in the "
    "background, cheerleaders and marching-band members along the "
    "sideline, floodlight towers blazing against the black sky")
# identity locked to the approved maul2 frame (he's launched from it in
# maul2 and dangles helmet-off in clap — face visible, must be one actor)
RIVAL = ("the rival player, a young Black man in a red jersey numbered "
         "6 with red gloves")

# ---------------------------------------------------------------- frames ----
# (name, aspect, prompt, refs) — refs relative to who_would_win/.
# gary_football_clap is WAVE 2: it refs the new maul2 frame for the awning.

NEW_FRAMES = [
 ("gary_football_scout", "16:9",
  f"{STYLE_DARKROOM} A dark team film room: five football players in red "
  "jerseys and their middle-aged coach in a red polo sit in a row of "
  "folding chairs, seen from behind in silhouette, watching a pull-down "
  "projection screen; on the screen, grainy projected game footage shows "
  f"{GARYF} galloping with the football while defenders dive out of the "
  "way; the projector beam cuts through the dark with dust drifting in "
  "the light. Exactly six seated people, all facing away toward the "
  "screen.",
  ["frames_sub/gary_football_wink2.png"]),
 ("gary_football_snap2", "16:9",
  f"{STYLE_NIGHT} {HOMECOMING}. On the field mid-play: {GARYF}, "
  "wearing a navy football helmet, has just taken the handoff, the "
  "football tucked under one arm, knuckles down in a coiled sprinter's "
  "crouch; he is a real silverback gorilla with true gorilla anatomy "
  "and proportions — thick black fur, bare muscular gorilla arms and "
  "short bowed gorilla legs below the jersey, huge bare gorilla hands "
  "and feet on the turf, no pants, no socks, no shoes — NOT a mascot, "
  "NOT a person in a gorilla costume; his jersey is DEEP NAVY BLUE "
  "exactly as in the reference image, never white — only the number "
  f"00 is white; ten yards upfield {RIVAL}, wearing a red helmet, "
  "plants himself alone in the open gap, squared up and facing the "
  "gorilla. Exactly one gorilla.",
  ["frames_sub/gary_football_maul2.png"]),
 ("gary_football_maul2", "16:9",
  f"{STYLE_NIGHT} {HOMECOMING}. {GARYF}, wearing a navy football "
  "helmet, charges at full gallop with the football tucked under one arm, torn "
  f"sod flying behind him, bearing down on {RIVAL}, wearing a red "
  "helmet, who braces low to tackle; just behind the rival player, the rival team's "
  "sideline bench sits under a taut canvas awning with red-jersey "
  "substitutes watching from it; two officials in black-and-white "
  "striped shirts stand in the background. Exactly one gorilla.",
  ["frames_sub/gary_football_wink2.png"]),
 ("gary_football_refs", "16:9",
  f"{STYLE_NIGHT} Close shot at midfield: three football officials in "
  "black-and-white striped shirts and white caps huddle shoulder to "
  "shoulder, heads bent over one thick open rulebook held by the middle "
  "official; yellow penalty flags lie scattered on the torn turf at "
  "their feet; behind them the packed floodlit bleachers are a blur of "
  "waiting faces. Exactly three people.",
  []),
 # WAVE 2 (refs maul2 for the awning + rival; the frames script
 # downscales maul2 into frames_sub/ between waves — 2k refs fail
 # concurrent submission with "no response received", see playbook)
 ("gary_football_clap", "16:9",
  f"{STYLE_NIGHT} The rival sideline at night: {RIVAL}, helmetless, "
  "grass-stained and furious, hangs suspended from the horizontal "
  "metal front bar of the awning frame over his team's bench — both "
  "fists closed tight around the bar, knuckles wrapped over it, arms "
  "straight and fully extended overhead bearing his whole body "
  "weight, his body hanging straight down with his feet dangling in "
  "empty air far above the bench; below him red-jersey substitutes on "
  "the bench look up at him; beyond, the packed floodlit bleachers "
  "have gone quiet, every face turned toward the field. There is no "
  "banner and no writing anywhere in the frame; jerseys carry only "
  "plain numbers, never words.",
  ["frames_sub/gary_football_maul2.png"]),
]

# ----------------------------------------------------------------- clips ----
# (name, seconds, prompt, genre)

CLIPS = [
 ("gary_football_scout", 8,
  f"{MOTION} {PHYSICS} In the dark film room, the projected footage "
  "plays: on the screen the gorilla in the navy 00 jersey gallops "
  "through defenders who dive out of the way; the row of seated "
  "red-jersey players watches; one player drops his head into his "
  "hands; at the end of the row the coach leans over, reaches out, and "
  "clicks the projector off — the screen dies and the room goes black. "
  f"{NOSPEAK} {NEG}", "comedy"),
 ("gary_football_snap2", 8,
  f"{MOTION} {PHYSICS} On the floodlit field, the gorilla in the navy "
  "00 jersey bursts from his crouch and gallops upfield on three limbs "
  "at terrifying speed, football tucked under one arm, torn sod flying "
  f"behind him; ahead {RIVAL} plants himself in the gap and beats his "
  "chest twice in taunt; the packed stands leap to their feet roaring, "
  f"waving navy pennants. {NOSPEAK} {NEG}", "action"),
 ("gary_football_maul2", 8,
  f"{MOTION} {PHYSICS} The gorilla in the navy 00 jersey runs straight "
  f"through {RIVAL} — the hit launches the man in a high harmless arc "
  "toward his own team's bench, his helmet spinning off separately, "
  "while the gorilla continues into the end zone without breaking "
  "stride; the officials hurl yellow flags and then their own hats "
  "into the air, and the packed stands gasp as one. Slapstick and "
  "harmless — the flying player grabs the front edge of the bench "
  f"awning and dangles from it, intact and furious. {NOSPEAK} {NEG}",
  "action"),
 ("gary_football_refs", 8,
  f"{MOTION} {PHYSICS} The three officials stand huddled over the open "
  "rulebook; the middle official flips pages, then flips faster, "
  "licking his thumb, turning right through to the last page — "
  "nothing; he looks up; the three exchange a long look; one shrugs; "
  "the middle official snaps the book shut, turns to face the field, "
  "and shoots both arms straight up in the touchdown signal, and the "
  f"other two throw their arms up with him. {NOSPEAK} {NEG}",
  "comedy"),
 ("gary_football_clap", 8,
  f"{MOTION} {PHYSICS} Still dangling from the awning edge, the rival "
  "player in the red jersey numbered 6 looks around at the hushed "
  "stadium, scowls, hangs on by one hand — and grudgingly begins to "
  "clap, striking his free hand against the forearm of his hanging "
  "arm: one clap, a pause, another clap, the rhythm steadily building; "
  "below him his red-jersey teammates rise from the bench and take up "
  "the clapping, and the packed stands erupt into applause and "
  f"cheering. {NOSPEAK} {NEG}", "comedy"),
]

# -------------------------------------------------------------- assembly ----

EPISODES = {
 "gary_football": ["gary_football_t0_title", "gary_football_scout",
                   "gary_football_locker", "gary_football_wink2",
                   "gary_football_snap2", "gary_football_maul2",
                   "gary_football_refs", "gary_football_clap",
                   "gary_football_sunset", "gary_football_z_winner"],
}

STILLS = {
 "gary_football_t0_title": 3.0, "gary_football_z_winner": 4.0,
}

# trims set after the shoot (round-4 doctrine: trim to content); kept
# clips carry their round-4 trims forward. maul2 ends at the crowd gasp
# ON PURPOSE: its native tail shows the dangle (with a regrown helmet)
# and a Seedance coverage cut of officials signaling touchdown — both
# would pre-empt the refs and clap beats; trimming makes the clap clip
# a delayed reveal AND hides the helmet-regrowth blooper.
TRIM = {
 "gary_football_wink2": (0.0, 4.5),
 "gary_football_snap2": (0.0, 6.8),
 "gary_football_maul2": (0.0, 6.5),
 "gary_football_sunset": (0.0, 5.5),
}

# announcer OUT except the title card (Dawn 2026-08-28 night): characters
# and the score carry the parody; the winner card is text-only.
LINES = {
 "gary_football_t0_title": [("ann", "WHO. WOULD. WIN. Friday night "
                                    "lights.")],
 "gary_football_scout": [], "gary_football_locker": [],
 "gary_football_wink2": [], "gary_football_snap2": [],
 "gary_football_maul2": [], "gary_football_refs": [],
 "gary_football_clap": [], "gary_football_sunset": [],
 "gary_football_z_winner": [],
}

MUSIC = {"gary_football": "gary_score"}   # new wall-to-wall sincere cue
EP_BED = {"gary_football": "stadium"}
SUBS = {}
SFX = {}
MUTE_CLIPS = set()
INTRO_CLIP = None   # broadcast package stays off (Dawn veto 2026-08-28)
