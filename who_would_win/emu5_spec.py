# Emu v5 — the RETRO WAR EPIC rebuild (director's notes 2026-08-28).
# Dawn: the Ken Burns cut was still-heavy and narration-heavy, and never
# SHOWED how the emus win. New genre: the lavish 1960s widescreen
# Technicolor war epic nobody ever made about the Emu War (Gallipoli /
# Longest Day grammar), with the emus shot like raptors (the JP thread
# lives on in the kitchen finale). Clips now carry the argument — four
# mechanism set pieces (sentry/split, failed dam ambush, truck chase into
# the fence, "invulnerability of tanks") — and narration drops to a
# handful of lines; the letters play OVER footage, Private Ryan style.
# Structure approved in chat 2026-08-28; animatic + Aussie voice casting
# first, clips only after Dawn's animatic pass.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import spec as _s
import round4_spec as _r4

MOTION, NEG = _s.MOTION, _s.NEG
PHYSICS = _r4.PHYSICS

VO_DIR = "vo5"
CAST = {
    "ann": _s.CAST["ann"],
    # Dawn's community-library picks 2026-08-29 (casting_finals.html):
    # letters = Baxter (finalist vs Richmond A5ZB2U0hi4Q69aAf1CMf),
    # vet = Tanksinker (finalist vs John yOtXGaFD9UGZJ6jddWda),
    # meredith = Simon (sole pick, pending her ear-confirm)
    "letters": "jSuBIjxMKhqIfb0wCK1F",
    "meredith": "zcIk2xc7SGwlywr4TzZu",
    "vet": "YrAYvOVjAFiqVwBgB4qI",
}

# 1960s roadshow epic look. Playbook watch-outs applied: no painterly
# words (live-action default law), no slowness tokens, people-words kept
# out of empty shots, letterbox debar pass after generation.
EPIC = (
    "Photorealistic live-action film still from a lavish 1960s widescreen "
    "Technicolor war epic, shot on 65mm film, rich saturated color, "
    "sweeping cinematic scale, fine film grain, warm golden natural "
    "light, period-accurate 1932 rural Western Australia in every "
    "detail; NOT modern digital, NOT sepia, NOT black-and-white, NOT "
    "animation, NOT a painting.")

EP_BED = {"emu": "wheat"}
MUSIC = {"emu": "emu_epic_score"}

# ---------------------------------------------------------------- frames ----
# (name, aspect, prompt, refs) — refs relative to who_would_win/
NEW_FRAMES = [
 ("emu5_t0_title", "16:9",
  "Vintage 1960s painted war-epic roadshow movie poster, dramatic "
  "hand-painted poster illustration: below, a tiny convoy of khaki "
  "soldiers and a flatbed truck with a mounted machine gun crosses a "
  "golden wheat plain; towering above them against a blazing orange sky, "
  "a massed dark army of giant emu silhouettes crests a ridgeline. Giant "
  "distressed yellow block letters across the center read: WHO WOULD "
  "WIN? Smaller clean white letters below read: THE GREAT EMU WAR. No "
  "other text anywhere.",
  ["frames/emu_t0_title2.png"]),
 ("emu5_ridge", "16:9",
  f"{EPIC} First light: a long low ridgeline above a vast golden wheat "
  "plain, and along its whole crest stand dozens of tall emu silhouettes "
  "against the blazing orange dawn sky, more long necks rising into view "
  "behind them, massed like an army on the heights. The plain below is "
  "completely empty. No people anywhere in frame. No text anywhere.",
  []),
 ("emu5_deploy", "16:9",
  f"{EPIC} A 1930s Australian army column advances through waist-high "
  "golden wheat straight toward the camera in glorious widescreen: a "
  "vintage flatbed truck with a Lewis machine gun mounted on the back "
  "leads the way, soldiers in khaki uniforms and slouch hats walking "
  "confidently alongside with rifles shouldered, golden dust rising "
  "behind the column, the wheat plain stretching to the horizon. "
  "Confident faces. The mounted gun is unmanned and NOT firing — no "
  "muzzle flash, no smoke, no tracer. No emus anywhere in frame; this "
  "is the eve of the war, before any contact. No text anywhere.",
  ["frames/emu5_ambush.png", "frames/emu_b2_rout.png"]),
 ("emu5_ambush", "16:9",
  f"{EPIC} Dusk at a remote farm dam: in the near foreground two "
  "Australian soldiers in khaki and slouch hats lie prone and concealed "
  "behind a low earthen bank, a Lewis machine gun on its bipod aimed "
  "out across the still water; beyond the dam, filling the plain wall "
  "to wall to the horizon, an enormous flock of hundreds of emus "
  "advances toward the water in the fading light. The soldiers hold "
  "their fire. No text anywhere.",
  ["frames/emu_b2_rout.png"]),
 ("emu5_split", "16:9",
  f"{EPIC} Shot from the flatbed truck's gun position, directly over "
  "the gunner's shoulder and along the mounted Lewis machine gun's "
  "barrel, which points into the frame toward a loose mob of about "
  "forty emus standing in the golden wheat ahead; at the near edge of "
  "the mob one tall sentry emu stands fully erect, head raised high, "
  "staring straight back down the gun barrel toward the camera. The "
  "gun is a single-barreled Lewis machine gun with one flat round pan "
  "magazine lying on top — one barrel only. The gunner holds his fire: "
  "the gun is NOT firing, no muzzle flash, no smoke, no tracer, "
  "finger waiting on the trigger. No text anywhere.",
  ["frames/emu5_ambush.png", "frames/emu_b2_rout.png"]),
 ("emu5_chase", "16:9",
  f"{EPIC} The vintage army flatbed truck barrels at full speed through "
  "the wheat, tilted hard on a rut, dust flying from its wheels, the "
  "gunner gripping the mounted Lewis gun to stay aboard, the driver "
  "hunched at the wheel; well ahead of the truck a pack of emus sprints "
  "away at full stride, already pulling out of range; directly across "
  "the truck's path in the foreground runs a taut rural wire fence on "
  "weathered wooden posts. Nobody is shooting: the mounted gun is NOT "
  "firing — no muzzle flash, no smoke, no tracer; the gunner just "
  "clings on, knuckles white. No text anywhere.",
  ["frames/emu5_ambush.png", "frames/emu_b2_rout.png"]),
 ("emu5_tank", "16:9",
  f"{EPIC} Low tracking-shot framing, close on a single emu at full "
  "sprint through golden wheat, its body level and neck stretched "
  "forward, powerful legs caught mid-stride, small spurts of dust "
  "kicking up from the ground beside and behind it where shots strike "
  "wide, the bird itself untouched and unbothered, feathers streaming "
  "in the wind. No people anywhere in frame. No text anywhere.",
  []),
 ("emu5_veteran", "16:9",
  "Photorealistic still from a grainy 1970s Australian television "
  "documentary interview, 16mm color film, soft window light: a "
  "weathered Australian ex-soldier in his late sixties sits in a worn "
  "armchair in a modest living room, cardigan over a checked shirt, a "
  "single row of service medals pinned to the cardigan, a cup of tea "
  "untouched on the side table, staring past the camera with a "
  "thousand-yard stare, framed slightly off-center like a "
  "war-documentary talking head. He is completely alone — no other "
  "people anywhere in frame. No text anywhere.",
  []),
 ("emu5_z_winner", "16:9",
  f"{EPIC} A freeze-frame: one emu caught mid-sprint at full stride "
  "through golden wheat, dust frozen mid-kick around its feet, neck "
  "stretched forward, dawn light blazing behind it. Across the bottom "
  "of the image, giant distressed yellow block letters read: WINNER: "
  "EMUS. No other text anywhere. No people anywhere in frame.",
  ["frames/emu_z_winner2.png"]),
]

# --------------------------------------------------------------- episode ----
EPISODES = {
 "emu": ["emu5_t0_title", "emu5_ridge", "emu5_deploy", "emu5_ambush",
         "emu5_split", "emu5_chase", "emu5_tank", "emu_kb_map",
         "emu5_veteran", "emu_b4_kitchen", "emu_kb_wiki",
         "emu5_z_winner"],
}

# minimum holds; VO extends a still automatically. Clip-shot values here
# approximate the intended clip lengths so the animatic paces like the film.
STILLS = {
 "emu5_t0_title": 3.0, "emu5_ridge": 11.0, "emu5_deploy": 13.0,
 "emu5_ambush": 8.0, "emu5_split": 8.5, "emu5_chase": 7.0,
 "emu5_tank": 8.0, "emu_kb_map": 6.5, "emu5_veteran": 8.0,
 "emu_b4_kitchen": 8.0, "emu_kb_wiki": 4.5, "emu5_z_winner": 6.0,
}

LINES = {
 # reused mp3s are copied into vo5/ by make_emu5_assets.py; texts must
 # stay byte-identical to the vo4 originals or delete the copy to re-TTS
 "emu5_t0_title": [("ann", "WHO. WOULD. WIN. The Great Emu War.")],
 "emu5_ridge": [("ann", "November, 1932. Western Australia. Twenty "
                        "thousand emus come down on the wheat district "
                        "— and the farmers, many of them Great War "
                        "veterans, request machine guns.")],
 "emu5_deploy": [("letters", "Dearest Margaret. Tomorrow we deploy "
                             "against the emu. Two Lewis guns, ten "
                             "thousand rounds of ammunition. The Major "
                             "expects the business settled inside the "
                             "week.")],
 "emu5_ambush": [],     # the burst, the jam, the vanishing — SFX only
 "emu5_split": [("ann", "Each mob posts sentries. At the first burst "
                        "it splits — into a dozen packs, each too "
                        "small to be worth the ammunition.")],
 "emu5_chase": [],      # score + crash; the picture does the talking
 "emu5_tank": [("meredith", "Major Meredith, in his report: they face "
                           "machine guns with the invulnerability of "
                           "tanks.")],
 "emu_kb_map": [("ann", "The Lewis gun was designed for armies. Armies "
                        "bunch. Six weeks. Nine thousand eight hundred "
                        "rounds — for one emu in ten. The Army "
                        "withdraws. Twice.")],
 "emu5_veteran": [("vet", "You weren't there. The dust. The drumming. "
                          "You'd line one up — and it'd be three. They "
                          "knew exactly what they were doing.")],
 "emu_b4_kitchen": [],  # the children and the emu have this one
 "emu_kb_wiki": [("ann", "This is a true story. Skeptics are referred "
                         "to the historical record.")],
 "emu5_z_winner": [("meredith", "If we had a division of emus... it "
                                "would face any army in the world."),
                   ("ann", "The guns went home in December. The emus "
                           "remain, to this day, undefeated on home "
                           "soil.")],
}

SUBS = {
 "emu_b4_kitchen": [("The scones. All of them.", 5.4, 7.8)],
}

SFX = {
 "emu5_ridge": [("emu_drum", 2.5)],
 "emu5_deploy": [("bugle_call", 0.4)],
 "emu5_ambush": [("lewis_burst", 3.0)],
 "emu5_chase": [("truck_crash", 4.5)],
}

TRIM = {}
MUTE_CLIPS = set()

AUDITION_LINE = _s.AUDITION_LINE
