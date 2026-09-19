# WALMART GAMESHOW RESTRUCTURE (Dawn 2026-08-28/29): Supermarket-Sweep
# format. Host = new recurring cast (voice 9WM0hmQHJuEA3UCIUj8c,
# PROVISIONAL — Dawn casts by ear; recast = re-TTS vo_gs/ + re-roll the
# two host clips). Audience is an audio layer; muzak is the score cue
# (PA-EQ'd). Build:
#   WWW_SPEC=walmart_gs_spec WWW_CLIPS=walmart_gs \
#     python3 make_film.py build walmart film v3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import round4_spec as r4
import batch2_spec as _b2

MOTION, PHYSICS, NEG, NOSPEAK = r4.MOTION, r4.PHYSICS, r4.NEG, r4.NOSPEAK
LEGIO = r4.LEGIO

SHOPPER_GS = ("the man in the spotless clean plain gray t-shirt and blue "
              "jeans")
SHIRT_LOCK = ("His gray t-shirt stays spotless and clean, no stains, no "
              "dirt, from the first frame to the last.")
HOST_GS = ("the gameshow host in the shiny teal blazer, white dress "
           "shirt and black bow tie, holding a slim silver wireless "
           "microphone")
HOSTVOICE = ("The host's voice matches the audio reference: a warm "
             "smooth medium-deep classic AMERICAN television gameshow "
             "announcer voice — never British, never cartoonish. Only "
             "the host speaks, lips moving; every other person stays "
             "silent; there is no narrator and no other voiceover.")

# (name, dur, prompt, genre); AUDIO_REFS adds --audio (pool_run
# auto-upgrades those to std)
CLIPS = [
 ("walmart_gs_open", 9,
  f"{MOTION} {PHYSICS} Inside the bright superstore entrance, "
  f"{HOST_GS} speaks straight into the camera, announcing warmly: "
  "\"One hundred dollars. Any items in this store. And at three "
  "o'clock — a Roman legionary.\" On the last words he sweeps his free "
  f"arm toward the glass doors behind them, where {LEGIO} stands "
  f"motionless at parade rest between the parked cars; {SHOPPER_GS} "
  "beside the host grips his empty shopping cart and gives one slow "
  f"determined nod at the camera. {HOSTVOICE} {SHIRT_LOCK} The camera "
  f"does not move. {NEG}", "comedy"),

 ("walmart_gs_audience", 8,
  f"{MOTION} {PHYSICS} The rows of ordinary shoppers packed onto the "
  "portable studio bleachers inside the superstore leap to their feet "
  "cheering, clapping and pumping their fists, genuine excitement "
  "rippling through all three rows; the glowing red APPLAUSE sign "
  "above them stays lit. The crowd cheers and applauds loudly with no "
  "distinct words; nobody speaks dialogue, there is no narrator and "
  f"no voiceover. The camera does not move. {NEG}", "comedy"),

 ("walmart_sneer3", 8,
  f"{MOTION} {PHYSICS} In the toy aisle, the heavyset older man in "
  "the black baseball cap and faded denim jacket rolls his cart — "
  "holding only a wooden baseball bat, a black pepper spray canister "
  "and a roll of silver duct tape — past the younger man's cart "
  "holding the sheathed garden machete and the boxed lava lamp with "
  "the yellow 40% OFF sticker; he looks down into the cart, looks up "
  f"at {SHOPPER_GS}, gives one slow contemptuous shake of the head, "
  "and rolls on; the younger man watches him go, then strides up the "
  "aisle and grabs a canister of pepper spray of his own from the "
  f"shelf. {SHIRT_LOCK} {NOSPEAK} {NEG}", "comedy"),

 ("walmart_gs_checkout", 8,
  f"{MOTION} {PHYSICS} At the superstore checkout lane, the young "
  "cashier in the blue vest passes the sheathed garden machete, then "
  "the boxed lava lamp, then the pepper spray canister briskly across "
  f"the scanner one after another; {SHOPPER_GS} watches the glowing "
  "green total on the register pole display without blinking; the "
  "gameshow host in the teal blazer leans in from the right and "
  "points at the display with delight. The digits on the display stay "
  f"exactly as in the start image. {SHIRT_LOCK} {NOSPEAK} {NEG}",
  "comedy"),

 ("walmart_gs_ringside", 8,
  f"{MOTION} {PHYSICS} Crouched low behind the sedan's trunk in the "
  f"golden-hour parking lot, {HOST_GS} cups a hand beside his mouth "
  "and whispers into the microphone with wide excited eyes, a hushed "
  "golf-commentator whisper: \"He's gone with the spray. The machete "
  "stays in the cart.\" Across the lot behind him, the man in the "
  "silver bicycle helmet and clean gray t-shirt braces behind the "
  "tipped shopping carts as the Roman legionary advances behind his "
  f"raised red shield, step by step. {HOSTVOICE} The whisper stays a "
  f"whisper from first frame to last. The camera does not move. {NEG}",
  "comedy"),

 ("walmart_clash2", 8,
  f"{MOTION} {PHYSICS} In the golden-hour parking lot, {LEGIO} "
  "advances step by step in perfect textbook form behind his raised "
  "shield; behind the barricade of tipped shopping carts, the man in "
  "the silver bicycle helmet and spotless clean gray t-shirt blasts "
  "the red air horn — the legionary flinches mid-step but keeps "
  "coming — then the man raises the black pepper spray canister and "
  "fires one burst over the top of the shield; the legionary stops "
  "dead, drops his shield and claps both hands to his face. "
  f"{SHIRT_LOCK} {NOSPEAK} {NEG}", "epic"),

 # v4 (Dawn 2026-08-31): time pressure + hyped legionary
 ("walmart_gs_dash", 8,
  f"{MOTION} {PHYSICS} In the superstore aisle, {SHOPPER_GS} sprints "
  "flat-out pushing his empty shopping cart, takes the corner at the "
  "end of the aisle on squealing cart wheels leaning hard into the "
  "turn, and races on down the next aisle, shelves streaking past. "
  f"{SHIRT_LOCK} {NOSPEAK} {NEG}", "comedy"),

 ("walmart_gs_legio_hype", 8,
  f"{MOTION} {PHYSICS} In the golden-hour parking lot, the Roman "
  "legionary drives through a sequence of sharp warm-up drills "
  "between the parked cars: a deep lunge behind his raised red "
  "shield, two crisp practice thrusts with the gladius, a fast "
  "shield-up recovery step, then he rolls his neck once and settles "
  "into a ready stance, dead serious throughout. He is completely "
  f"alone — no other people anywhere in frame. {NEG}", "epic"),

 ("walmart_mace2", 8,
  f"{MOTION} {PHYSICS} In the sunlit parking lot, the Roman legionary "
  "sits on the asphalt clutching his eyes with one hand, helmet off "
  "on the ground beside his dropped shield, pointing an accusing "
  "finger up as he shouts: \"Dude! You used REAL mace?! You were "
  "supposed to bring a PROP!\" The man in the bicycle helmet and "
  "spotless clean gray t-shirt stands over him holding the spray "
  "canister at arm's length like it might go off again, stammering: "
  "\"I didn't realize! I'm so dumb — are you okay?\" Only these two "
  "men speak, modern casual American voices — never British; there is "
  f"no narrator and no voiceover. {SHIRT_LOCK} {NEG}", "comedy"),
]

AUDIO_REFS = {
 "walmart_gs_open": ["vo_gs/host_open.mp3"],
 "walmart_gs_ringside": ["vo_gs/host_ringside.mp3"],
}

EPISODES = {
 "walmart": ["walmart_t0_title", "walmart_gs_open", "walmart_gs_rules",
             "walmart_gs_dash", "walmart_consider", "walmart_sale",
             "walmart_machete", "walmart_gs_audience", "walmart_sneer3",
             "walmart_gs_checkout", "walmart_gs_legio_hype",
             "walmart_gs_ringside", "walmart_clash2", "walmart_mace2",
             "walmart_z_winner"],
}
ORDER = EPISODES["walmart"]

STILLS = {
 "walmart_t0_title": 3.0, "walmart_gs_rules": 4.5, "walmart_sale": 4.0,
 "walmart_z_winner": 4.5,
}

TRIM = {
 "walmart_consider": (0.0, 6.5),
 "walmart_machete": (0.0, 6.0),
 "walmart_gs_audience": (0.0, 4.0),
 "walmart_gs_dash": (0.0, 5.5),
 # v4: end on the legionary's "...bring a PROP!" and smash-cut to the
 # FORFEIT card — the apology exchange is cut (Dawn 2026-08-31)
 # "prop." ends 4.68, the reply's "I" starts 5.30 (whisper word times);
 # cut at 5.28 keeps the shout's full tail and beheads the apology
 "walmart_mace2": (0.0, 5.28),
}

# assembler host VO: cold-open over the title, the clock over the rules
# card (stills extend to fit VO), time calls over the shopping, and the
# hype package over the legionary warm-up. All broadcast commentary —
# the parodied format's own convention.
LINES = {
 "walmart_t0_title": [("host", "On this episode of Who Would Win!")],
 "walmart_gs_rules": [("host", "One hundred seconds on the clock. "
                               "Go!")],
 "walmart_sale": [("host", "Forty seconds.")],
 "walmart_machete": [("host", "Twenty seconds!")],
 "walmart_gs_legio_hype": [("host", "His opponent. Nine years of "
                                    "historical reenactment. "
                                    "Three-time regional champion. "
                                    "The armor is real.")],
}
CAST = {"host": "9WM0hmQHJuEA3UCIUj8c"}
VO_DIR = "vo_gs"
VO_AT = {"walmart_sale": 1.6, "walmart_machete": 0.3}
SUBS = {}
MUTE_CLIPS = {s for s in _b2.MUTE_CLIPS if s in ORDER}

# audience reactions & one-shots (timings provisional; tuned post-QC)
SFX = {
 "walmart_gs_rules": [("gs_sting", 0.05, 6)],
 "walmart_gs_dash": [("crowd_cheer_big", 0.3), ("clock_tick", 0.0, 14)],
 "walmart_consider": [("crowd_oooh", 0.8), ("crowd_awww", 4.6),
                      ("clock_tick", 0.0, 14)],
 "walmart_sale": [("crowd_cheer_big", 0.3), ("clock_tick", 0.0, 14)],
 "walmart_machete": [("crowd_cheer_big", 2.8), ("clock_tick", 0.0, 14)],
 "walmart_gs_audience": [("crowd_cheer_big", 0.0)],
 "walmart_sneer3": [("crowd_boo", 3.0)],
 "walmart_gs_checkout": [("register_beep", 0.8), ("register_beep", 2.0),
                         ("register_beep", 3.2),
                         ("crowd_cheer_big", 5.2)],
 "walmart_clash2": [("airhorn_blast", 1.2)],
 "walmart_z_winner": [("crowd_groan", 0.3), ("applause_polite", 2.4)],
}

MUSIC = {"walmart": "walmart_muzak3a_pa"}
EP_BED = {}

# dialogue-forward clips get less foley attenuation (dB under anchor;
# default 8): the whisper especially sits too close to the muzak at -8
FOLEY_DB = {"walmart_gs_ringside": 3, "walmart_gs_open": 5,
            "walmart_mace2": 5}
