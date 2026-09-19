# PERSISTENCE HUNT — full horror rebuild (director's notes 2026-08-28).
# Dawn: "a horror movie where the human is the horrifying, unstoppable
# monster" — darkness, real stakes, a false-safe roller coaster. Diagnosis
# of v3: the horror was only in the prose (all daylight, flat escalation,
# wall-to-wall score, consolation-gag ending). The rebuild:
#  - cold open mid-chase, title sting DELAYED to after the first scare
#    (spec.STING_AT_SHOT; A/B vs. conventional placement = reorder EPISODES)
#  - time-of-day arc as escalation: golden hour -> dusk -> night
#  - false-safe beat: kudu beds down, score OUT (spec.SCORE_WINDOWS),
#    first silence of the film, then his footstep metronome fades in
#  - the monster's sound motif: footsteps_jog, same tempo every time,
#    mixed closer (fewer dB under anchor) as he closes
#  - ending lands the stakes: shadow falls over the folded kudu, hard cut
#    to black. The drink-sharing gag is CUT. Comedy lives in the format
#    played straight + the water-bottle beat (include/cut at assembly).
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import spec as _s
import slate_spec as _v1

CAST = {"ann": _s.CAST["ann"]}
VO_DIR = "vo_ph"
STING_AT_SHOT = "persistence_t0_title"

EP_BED = {"persistence": "savanna"}
EP_GENRE = {"persistence": "horror"}
MUSIC = {"persistence": "persistence_score"}
# score plays cold-open through the water bottle, dies for the false-safe,
# returns for the night approach + kill; the winner card is DRY.
SCORE_WINDOWS = {"persistence": [
    ("persistence_h1_sprint", "persistence_h4_settle"),
    ("persistence_h6_night", "persistence_z_winner2"),
]}

STYLE_DUSK = (
    "Photorealistic live-action footage, shot on a digital cinema camera, "
    "deep golden-hour dusk light, the sun low and huge, long shadows, rich "
    "color, deep focus. NOT animation, NOT a painting, NOT illustration.")
STYLE_NIGHT = (
    "Photorealistic live-action footage, shot on a digital cinema camera, "
    "a moonlit African savanna at night, deep blue darkness, cold silver "
    "moonlight rim light, deep focus. NOT animation, NOT a painting, NOT "
    "illustration.")

# (name, aspect, prompt, refs) — refs are paths relative to who_would_win/.
# Ordered so later frames can reference earlier ones (generate in order).
FRAMES = [
    ("persistence_h1_sprint", "16:9",
     f"{_s.STYLE_IMG} A magnificent kudu antelope at full gallop across "
     "open golden savanna, body stretched mid-stride, all four hooves off "
     "the ground, dust kicking up behind it, ears pinned back — beautiful "
     "wildlife-documentary action photography. Far behind it on the "
     "heat-shimmering horizon, one tiny lone human figure, upright. One "
     "antelope, one distant man, nobody else anywhere.",
     ["frames/persistence_b1_horror1.png"]),
    ("persistence_h3_bottle", "16:9",
     f"{STYLE_DUSK} Wide shot on the open savanna at dusk: on a low rise, "
     "a lone lean runner in shorts stands silhouetted pitch-black against "
     "the blazing orange sky, calmly tipping a water bottle to his mouth, "
     "his other hand resting on his hip, completely at ease. The land "
     "below him already lies in deep shadow. Framed like a slasher-film "
     "villain on the ridge. One man, completely alone — no animals, no "
     "other people anywhere in frame.",
     ["frames/persistence_b1_horror1.png"]),
    ("persistence_h4_settle", "16:9",
     f"{STYLE_NIGHT} The last deep blue of twilight: a kudu antelope lies "
     "folded in tall dry grass inside a thicket of thorn scrub, legs "
     "tucked beneath it, head held low, eyes half-closed, flanks dark "
     "with sweat, utterly spent, hidden. Darkness is closing in around "
     "the thicket. One antelope, completely alone — no people anywhere "
     "in frame.",
     ["frames/persistence_b1_horror1.png"]),
    ("persistence_h5_snap", "16:9",
     f"{STYLE_NIGHT} Night, near-darkness inside a thicket of thorn "
     "scrub: the same kudu antelope still lying folded in the tall dry "
     "grass but with its head snapped up high on its neck, eyes wide and "
     "white-rimmed, ears rammed forward, body rigid, staring out into "
     "the black open savanna. One antelope, completely alone — no people "
     "anywhere in frame.",
     ["frames/persistence_h4_settle.png"]),
    ("persistence_h6_night", "16:9",
     f"{STYLE_NIGHT} Moonlit open savanna at night: a lone runner "
     "mid-stride, coming straight toward the camera, a featureless "
     "pitch-black silhouette against the deep blue night sky and a huge "
     "low moon, perfectly level and even, close now, his face completely "
     "unreadable in darkness. Framed like a slasher-film monster. One "
     "man, completely alone — no animals, no other people anywhere in "
     "frame.",
     ["frames/persistence_h3_bottle.png"]),
    ("persistence_h7_end", "16:9",
     f"{STYLE_NIGHT} Night, silver moonlight on tall grass: the "
     "exhausted kudu antelope lies folded on its side in the grass, head "
     "drooping to the ground, done; falling across its pale flank lies "
     "the long dark moon-shadow of a standing man, head and shoulders of "
     "the shadow draped over the animal's body. At the very edge of "
     "frame, the man's lower legs and running shoes. One antelope, one "
     "man barely entering frame, nobody else anywhere.",
     ["frames/persistence_h4_settle.png"]),
    ("persistence_z_winner2", "16:9",
     f"{STYLE_NIGHT} Night savanna under a huge low moon: the lone "
     "runner walks away from the camera across the silver moonlit grass, "
     "small and steady, heading for the horizon. The tall grass in the "
     "foreground is empty and still. Giant distressed yellow block "
     "letters across the bottom read: WINNER: THE MAN. Smaller clean "
     "white letters below read: IT JUST KEPT COMING. No other text "
     "anywhere.",
     ["frames/persistence_z_winner.png"]),
]

# ---------------------------------------------------------------- sounds ----
# ElevenLabs sound-generation one-shots (make_ph_assets.py sfx)
SOUNDS = {
    "footsteps_jog": (12.0,
        "Steady rhythmic footfalls of a single human runner jogging on dry "
        "cracked earth and grit, a perfectly even metronome rhythm that "
        "never changes tempo, dry outdoor air, no breathing, no voices, no "
        "music, no other sounds, steady seamless loop."),
    "heart_fast": (10.0,
        "A racing animal heartbeat pounding very fast at two hundred beats "
        "per minute, deep muffled double-thump, urgent and strained, no "
        "music, no other sounds, steady seamless loop."),
    "heart_slow": (10.0,
        "A single calm human heartbeat at a relaxed even resting pace, "
        "deep muffled double-thump, unhurried and steady, no music, no "
        "other sounds, steady seamless loop."),
    "kudu_snort": (2.5,
        "One single sharp alarmed snort from a large antelope, a quick "
        "explosive nasal blast, dry night air, no other sounds."),
    "kudu_gallop": (8.0,
        "A large antelope galloping at full speed across dry savanna "
        "ground, fast pounding hoofbeats receding, dust and grit, no "
        "voices, no music, no other sounds."),
    "night_crickets": (16.0,
        "African savanna at night: a steady bed of soft crickets and one "
        "distant nightjar call, a light night breeze moving through dry "
        "grass, steady seamless loop, no sudden events, no music."),
}

# ----------------------------------------------------------------- clips ----
MOTION, NEG = _s.MOTION, _s.NEG
NOSPEAK = _v1.NOSPEAK
import round4_spec as _r4
PHYSICS = _r4.PHYSICS   # the strengthened GROUND-lock physics block

# (name, seconds, prompt, start_frame) — start_frame names frames_sub/<x>.png;
# h5_snap starts from the SETTLE frame so the clip performs the snap-up
# (playbook: never paint the climax into the start frame).
CLIPS = [
    ("persistence_h1_sprint", 12,
     f"{MOTION} {PHYSICS} The kudu antelope gallops flat-out across the "
     "open savanna away from the distant runner, hooves pounding, dust "
     "exploding behind it, a full-speed sprint — then it pulls up hard in "
     "a skid of dust, stands with heaving flanks, and whips its head "
     "around to look back: far behind on the heat-shimmering horizon, the "
     "lone human runner keeps coming at the same even jog, level and "
     "upright, never breaking rhythm. The camera does not move. "
     f"{NOSPEAK} {NEG}", "persistence_h1_sprint"),
    ("persistence_h3_bottle", 8,
     f"{MOTION} {PHYSICS} The runner stands silhouetted pitch-black "
     "against the blazing dusk sky, tips the water bottle high and "
     "drinks, lowers it — then steps forward and settles back into his "
     "even jogging stride, coming down the rise toward the camera, calm "
     "and rhythmic. His face stays in black shadow the whole time; he "
     "remains a silhouette. The camera does not move. "
     f"{NOSPEAK} {NEG}", "persistence_h3_bottle"),
    ("persistence_h4_settle", 12,
     f"{MOTION} {PHYSICS} Night falling. The exhausted kudu lies folded "
     "in the tall grass inside the thorn thicket; its heaving flanks ease "
     "into a settled rhythm of breathing, its eyelids droop heavy, its "
     "head sinks lower toward the grass, its ears relax — the animal is "
     "finally letting itself rest, hidden in the dark. It stays lying "
     "down from first frame to last. The camera does not move. "
     f"{NOSPEAK} {NEG}", "persistence_h4_settle"),
    ("persistence_h5_snap", 5,
     f"{MOTION} {PHYSICS} The resting kudu's head SNAPS up high on its "
     "neck in one sharp movement — eyes flying wide, ears ramming "
     "forward, whole body going rigid — and it holds that frozen stare "
     "out into the black savanna, nostrils flaring with quick breaths. "
     "The snap happens immediately and completes quickly; the kudu stays "
     "lying down. The camera does not move. "
     f"{NOSPEAK} {NEG}", "persistence_h4_settle"),
    ("persistence_h6_night", 8,
     f"{MOTION} {PHYSICS} The runner jogs straight toward the camera out "
     "of the moonlit night, arms and legs pumping in a perfect even "
     "metronome rhythm, growing larger against the huge low moon with "
     "every stride, always level, never breaking pace; his face stays "
     "completely black and unreadable, a silhouette from first frame to "
     "last. The camera does not move. "
     f"{NOSPEAK} {NEG}", "persistence_h6_night"),
    ("persistence_h7_end", 8,
     f"{MOTION} {PHYSICS} The exhausted kudu lies on its side in the "
     "moonlit grass, flank rising and falling in heavy breaths; the "
     "standing man's long moon-shadow advances across the kudu's pale "
     "flank in one direction only, covering more of the animal with each "
     "second — the shadow never retreats — as the man's legs at the edge "
     "of frame take one step closer and stop. The kudu's eye rolls up to "
     "follow him. The camera does not move. "
     f"{NOSPEAK} {NEG}", "persistence_h7_end"),
]

# -------------------------------------------------------------- assembly ----
EPISODES = {
    "persistence": [
        "persistence_h1_sprint",     # cold open: the chase, tape facts as VO
        "persistence_t0_title",      # delayed title sting (A/B: move to top)
        "persistence_b1_horror1",    # reuse: look-back, two hours in
        "persistence_b1b_pov",       # reuse: between the horns
        "persistence_h3_bottle",     # dusk: the water bottle, played straight
        "persistence_h4_settle",     # false safe: score OUT, heartbeats
        "persistence_h5_snap",       # the footsteps reach it; head snaps up
        "persistence_h6_night",      # night approach, score returns
        "persistence_h7_end",        # the shadow falls; hard cut to black
        "persistence_h8_black",      # black; one beat of silence
        "persistence_z_winner2",     # dry winner card
    ],
}
ORDER = [s for ep in EPISODES.values() for s in ep]

STILLS = {
    "persistence_h1_sprint": 8.0, "persistence_t0_title": 2.5,
    "persistence_b1_horror1": 8.0, "persistence_b1b_pov": 8.0,
    "persistence_h3_bottle": 7.0, "persistence_h4_settle": 11.0,
    "persistence_h5_snap": 4.5, "persistence_h6_night": 7.0,
    "persistence_h7_end": 8.0, "persistence_h8_black": 1.4,
    "persistence_z_winner2": 5.0,
}
KB_LOCK = []

LINES = {
    "persistence_h1_sprint": [("ann",
        "The kudu: sixty miles an hour. The man: eleven. But a kudu "
        "cannot sweat — and a man does almost nothing else.")],
    "persistence_t0_title": [("ann",
        "WHO. WOULD. WIN. The persistence hunt.")],
    "persistence_b1_horror1": [("ann",
        "Two hours in. The kudu has sprinted eleven times. The man has "
        "not sprinted once. He is still coming.")],
    "persistence_b1b_pov": [("ann", "He does not chase. He follows.")],
    "persistence_h3_bottle": [],     # no VO — the picture carries it
    "persistence_h4_settle": [("ann",
        "The kudu's heart: two hundred beats a minute. The man's: one "
        "hundred and ten.")],
    "persistence_h5_snap": [],
    "persistence_h6_night": [],
    "persistence_h7_end": [],
    "persistence_h8_black": [],
    "persistence_z_winner2": [("ann",
        "Nothing on the savanna outruns him. Nothing yet has outlasted "
        "him.")],
}

VO_AT = {"persistence_b1b_pov": 3.2, "persistence_h4_settle": 2.2}
SUBS = {}
MUTE_CLIPS = set()
# h3: the runner breaks silhouette in the last ~2s as he nears camera —
# cut out while he's still a black shape (QC 2026-08-29)
TRIM = {"persistence_h3_bottle": (0.0, 6.0)}

# (name, at_seconds, dB_under_anchor) — the footstep motif mixes CLOSER
# (fewer dB under) as the film runs; that's the monster approaching.
SFX = {
    "persistence_h1_sprint": [("kudu_gallop", 0.3, 10)],
    "persistence_b1b_pov": [("footsteps_jog", 0.0, 18)],
    "persistence_h4_settle": [
        ("night_crickets", 0.0, 12),
        ("heart_fast", 0.3, 14),
        ("heart_slow", 5.5, 14),
        ("footsteps_jog", 8.0, 17),
    ],
    "persistence_h5_snap": [
        ("night_crickets", 0.0, 12),
        ("footsteps_jog", 0.0, 11),
        ("kudu_snort", 0.4, 8),
    ],
    "persistence_h6_night": [
        ("night_crickets", 0.0, 12),
        ("footsteps_jog", 0.0, 6),
    ],
    "persistence_h7_end": [
        ("night_crickets", 0.0, 12),
    ],
}

AUDITION_LINE = _s.AUDITION_LINE
