#!/usr/bin/env python3
"""Walmart ep gameshow restructure (Dawn 2026-08-28): Supermarket-Sweep
framing — host anchor + open/rules/audience/checkout/ringside frames —
plus the three fixes: clean-shirt regens (clash2/mace2), stranger recast
(sneer3), and two replacement muzak candidates (the old cue read as
kids-show; "cheerful" retired). Skips existing; re-run = retry."""
import re
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import spec as _s

HERE = Path(__file__).parent
GEN = HERE.parent / "gen.py"
FRAMES = HERE / "frames"
ANCHORS = HERE / "anchors"
MUS = HERE / "music"

STYLE_IMG = _s.STYLE_IMG

# Clean-shirt lock rides every shopper frame (the grimy tan shirt in the
# old clash/mace frames was frame-rooted and drifted from gray).
SHOPPER_GS = (
    "a determined average man in his thirties with short brown hair, "
    "wearing a spotless plain gray t-shirt in perfect condition — "
    "clean, no stains, no dirt anywhere — and blue jeans")

# Distinguishing features up front (anti celebrity-drift law).
HOST = (
    "a beaming television gameshow host in his early fifties with a "
    "square jaw, deep cheek dimples, thick dark eyebrows and short "
    "chestnut-brown hair in a neat side part, wearing a shiny teal "
    "blazer over a white dress shirt with a black bow tie")

# Stranger recast: old frame cast the shopper's twin in Roman costume
# under a windbreaker. Contrast casting on every axis.
STRANGER2 = (
    "a heavyset man in his late fifties with a bushy gray walrus "
    "mustache and heavy jowls, wearing a worn black baseball cap and "
    "a faded denim jacket over a dark flannel shirt")

LEGIO = (
    "a Roman legionary in full segmented armor with a large "
    "rectangular red scutum shield")

HOST_ANCHOR = (
    "anchors/host_gs.png", "16:9",
    f"{STYLE_IMG} Waist-up portrait of {HOST}, holding a slim silver "
    "wireless microphone and grinning warmly straight into the camera, "
    "against a softly blurred teal television-studio backdrop with warm "
    "glowing studio lights. He is completely alone — no other people "
    "anywhere in frame.",
    [])

FRAME_JOBS = [
 ("frames/walmart_gs_open.png", "16:9",
  f"{STYLE_IMG} Inside the bright glass entrance of a big-box "
  f"superstore: {HOST} stands front and center speaking into his "
  "silver wireless microphone straight at the camera, his free arm "
  f"presenting {SHOPPER_GS}, who stands beside him gripping an empty "
  "blue shopping cart with game-face determination. Behind them, "
  "through the glass doors, a Roman legionary in full segmented armor "
  "with a large rectangular red shield waits at parade rest between "
  "the parked cars. A television studio light on a stand and the edge "
  "of a TV camera are just visible at the frame edge. Exactly three "
  "men.",
  ["anchors/host_gs.png", "frames/walmart_consider.png"]),

 ("frames/walmart_gs_rules.png", "16:9",
  "Bold retro television gameshow rules graphic in glittering teal "
  "and gold, gritty photorealistic broadcast composite, clean legible "
  "broadcast typography, filling the entire frame edge to edge — no "
  "border, no frame, no mat. Three stacked lines of text read "
  "exactly: THE CHALLENGE / $100 - ONE STORE / 3 PM: A ROMAN "
  "LEGIONARY. Every letter fully visible, no other text anywhere. "
  "Beneath the text sit a small gold silhouette of a Roman helmet and "
  "a small gold silhouette of a shopping cart.",
  []),

 ("frames/walmart_gs_audience.png", "16:9",
  f"{STYLE_IMG} Inside a bright big-box superstore: portable "
  "television studio bleachers set up across the front promenade "
  "before the checkout lanes, packed with three rows of ordinary "
  "American shoppers of all ages mid-applause, several on their feet "
  "cheering. Above the bleachers hangs a glowing red sign that reads "
  "exactly: APPLAUSE. Every letter fully visible, no other readable "
  "text anywhere. A TV camera operator stands silhouetted in the near "
  "foreground corner filming them.",
  []),

 ("frames/walmart_gs_checkout.png", "16:9",
  f"{STYLE_IMG} A superstore checkout lane: on the black conveyor "
  "belt sit, in a neat row, a sheathed garden machete, a boxed lava "
  "lamp with a bright yellow 40% OFF sticker, a black pepper spray "
  "canister, a red air horn, a silver bicycle helmet and a bag of "
  f"potato chips. {SHOPPER_GS} stands at the lane staring up at the "
  "register's pole display, which reads exactly: $97.40 — glowing "
  "green digits, every digit fully visible. A bored young cashier in "
  f"a blue vest scans the machete. {HOST} leans into frame from the "
  "right, silver microphone in one hand, pointing at the glowing "
  "total with delight. Exactly three people.",
  ["anchors/host_gs.png", "frames/walmart_consider.png"]),

 # Ringside: the host ANCHOR as solo ref fails Nano Banana screening
 # (3x bare "failed"; identical prompt passed with no ref — the babies
 # benign-ref law). Working recipe: ref the PASSING gs_open frame for
 # the cast instead of the anchor.
 ("frames/walmart_gs_ringside.png", "16:9",
  f"{STYLE_IMG} Golden-hour superstore parking lot: the television "
  "gameshow host from the reference image — early fifties, square "
  "jaw, deep cheek dimples, short chestnut-brown hair in a neat side "
  "part, shiny teal blazer, white dress shirt, black bow tie — "
  "crouches low behind the trunk of a parked sedan in the near "
  "foreground, whispering into his silver wireless microphone like a "
  "hushed golf commentator, eyes wide with excitement. In the "
  "background across the lot, the man in the gray t-shirt from the "
  "reference image, now wearing a silver bicycle helmet, stands "
  "behind a barricade of tipped-over shopping carts facing the Roman "
  "legionary from the reference image, who advances behind his "
  "raised large rectangular red shield. Exactly three men.",
  ["frames/walmart_gs_open.png"]),

 ("frames/walmart_clash2.png", "16:9",
  f"{STYLE_IMG} Golden-hour superstore parking lot: {LEGIO} advances "
  "in perfect textbook form behind his raised shield toward a "
  f"barricade of three shopping carts. Behind the barricade "
  f"{SHOPPER_GS} stands his ground wearing a silver bicycle helmet "
  "buckled over his hair, one hand raising a red air horn high, the "
  "other gripping a black pepper spray canister low at his side. His "
  "gray t-shirt stays spotless and in perfect condition. Exactly two "
  "men.",
  ["frames/walmart_consider.png"]),

 ("frames/walmart_mace2.png", "16:9",
  f"{STYLE_IMG} Sunlit superstore parking lot near the store "
  "entrance: the Roman legionary sits on the asphalt, helmet on the "
  "ground beside his dropped red shield, one hand clutching his eyes, "
  f"the other pointing an accusing finger up at {SHOPPER_GS}, who "
  "wears a silver bicycle helmet and stands over him holding a black "
  "pepper spray canister at arm's length like it might go off again, "
  "his free hand raised in mortified apology. His gray t-shirt stays "
  "spotless and in perfect condition. Exactly two men.",
  ["frames/walmart_consider.png"]),

 # v4 (Dawn 2026-08-31): time pressure + hyped legionary
 ("frames/walmart_gs_dash.png", "16:9",
  f"{STYLE_IMG} A superstore main aisle: {SHOPPER_GS} sprints at a "
  "full run pushing his empty blue shopping cart, leaning hard into "
  "his stride, both hands on the handle, shelves streaking past on "
  "either side, his face locked in game-day determination. No other "
  "people in the aisle.",
  ["frames/walmart_consider.png"]),

 ("frames/walmart_gs_legio_hype.png", "16:9",
  f"{STYLE_IMG} Golden-hour superstore parking lot: the Roman "
  "legionary from the reference image performs a deep warm-up lunge "
  "between two parked cars, his large rectangular red shield raised "
  "in front of him, his other arm extending his gladius in a "
  "practice thrust, sandaled feet planted wide, expression dead "
  "serious under his crested helmet. He is completely alone — no "
  "other people anywhere in frame.",
  ["frames/walmart_clash2.png"]),

 ("frames/walmart_sneer3.png", "16:9",
  f"{STYLE_IMG} A superstore toy aisle: {STRANGER2} rolls his "
  "shopping cart — holding only a wooden baseball bat, a black pepper "
  "spray canister and a roll of silver duct tape — past the cart of "
  f"{SHOPPER_GS}. The older man looks down into the younger man's "
  "cart, which holds exactly two items, a sheathed garden machete and "
  "a boxed lava lamp with a bright yellow 40% OFF sticker, his lip "
  "curled in open contempt. Exactly two men, no other people in the "
  "aisle.",
  ["frames/walmart_consider.png"]),
]

# 2a/2b FAILED the adversarial ear-pass (ooh-vocals / voice-like synth,
# kids-TV plinkiness, bouncy, song endings — Sonilo's chipper attractor).
# 3a (smooth-jazz PA, generated with every failure banned by name) passed
# clean and is the adopted candidate; 3b passed but bouncier, kept as
# backup. Mix plan: lowpass ~4kHz + touch of reverb at assembly to read
# as ceiling-speaker PA.
MUZAK = {
 "walmart_muzak2a": (60,
    "Bland unhurried 1970s department-store background muzak: soft "
    "easy-listening strings, gentle electric organ and lightly "
    "brushed drums at a lazy stroll tempo, smooth, beige, pleasantly "
    "forgettable, a seamless loop. Instrumental only, no vocals."),
 "walmart_muzak2b": (60,
    "Sleepy in-store supermarket background music: slow lite bossa "
    "nova with soft nylon-string guitar, muted vibraphone and a quiet "
    "shaker, dull and endlessly pleasant, low-energy elevator music, "
    "a seamless loop. Instrumental only, no vocals."),
}


def gen_img(rel_out: str, aspect: str, prompt: str, refs):
    out = HERE / rel_out
    if out.exists():
        return f"skip {out.stem}"
    cmd = [sys.executable, str(GEN), "image", prompt,
           "--resolution", "2k", "--aspect_ratio", aspect]
    for r in refs:
        cmd += ["--image", str(HERE / r)]
    err = ""
    for attempt in (1, 2, 3):
        res = subprocess.run(cmd, capture_output=True, text=True)
        if res.returncode == 0 and res.stdout.strip():
            src = Path(res.stdout.strip().splitlines()[-1])
            shutil.copy(src, out)
            return f"OK   {out.stem}"
        err = (res.stdout + res.stderr).strip()[-300:]
        print(f"retry {out.stem} ({attempt}): {err}", flush=True)
    return f"FAIL {out.stem}"


def gen_music(name: str, dur: int, prompt: str) -> str:
    out = MUS / f"{name}.m4a"
    if out.exists():
        return f"skip {name}"
    r = subprocess.run(
        ["higgsfield", "generate", "create", "sonilo_music",
         "--prompt", prompt, "--duration", str(dur), "--wait",
         "--wait-timeout", "15m"],
        capture_output=True, text=True)
    urls = re.findall(r"https://\S+", r.stdout + r.stderr)
    if not urls:
        return f"FAIL {name}: {(r.stderr or r.stdout)[-200:]}"
    raw = MUS / f"{name}_raw"
    subprocess.run(["curl", "-sL", "-o", str(raw), urls[-1]], check=True)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(raw),
                    "-vn", "-c:a", "aac", "-b:a", "192k", str(out)],
                   check=True)
    raw.unlink()
    return f"OK   {name}"


if __name__ == "__main__":
    # Host anchor first: the open/checkout/ringside frames reference it.
    print(gen_img(*HOST_ANCHOR), flush=True)
    if not (ANCHORS / "host_gs.png").exists():
        sys.exit("host anchor failed; not generating dependent frames")
    with ThreadPoolExecutor(max_workers=4) as pool:
        music = [pool.submit(gen_music, k, *v) for k, v in MUZAK.items()]
        for r in pool.map(lambda j: gen_img(*j), FRAME_JOBS):
            print(r, flush=True)
        for f in music:
            print(f.result(), flush=True)
