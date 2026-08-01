"""One-sheet poster candidates for The Long Game (festival kit).
python3 ../tools/gen_frames.py poster_spec.py
"""
AR = "2:3"
RESOLUTION = "2k"
OUTDIR = "submission_kit/poster"

STYLE = ("Theatrical one-sheet movie poster, photorealistic cinematic key art, "
         "clean professional composition with generous headroom and margins. "
         "Title text 'THE LONG GAME' in bold amber-orange retro monospace "
         "arcade lettering, and beneath it the smaller tagline "
         "'ONE CREDIT. ONE LIFE.' in the same amber type. "
         "No other text anywhere on the poster.")

FRAMES = {
    "poster_chair": (
        "A dark arcade at night, rows of neon cabinets glowing magenta and "
        "cyan receding into blackness. In the center, bathed in its own cold "
        "white light, a single reclined tooth-white pod chair with a headset "
        "on an articulated arm — and sitting upright in it, lit from the "
        "screen's amber glow, a lean pale 17-year-old boy with short dark "
        "tousled hair (exactly the face of the reference image), eyes open, "
        "looking straight at the viewer with an old man's weary calm. Yellow "
        "OUT OF SERVICE tape across the cabinet base. Title text large in "
        "the lower third. " + STYLE),
    "poster_eras": (
        "A single lean figure seen from behind, walking up an impossible "
        "staircase whose steps are eras of civilization stacked vertically: "
        "muddy bronze-age village at the bottom, then Roman aqueduct arches, "
        "then a candlelit Renaissance print shop, then a 1926 electric city, "
        "and at the very top a tiny glowing arcade cabinet radiating white "
        "light. Painterly-photoreal epic key art, dark edges, each era lit "
        "in its own palette (cold blue, terracotta gold, ink and candle, "
        "warm electric). Title text large across the darker sky at the top. "
        + STYLE),
}

REFS = {
    "poster_chair": ["anchors/cass_17.png", "frames/1_3_approach.png"],
    "poster_eras": ["frames/2_2_water_carry.png", "frames/4_1_aqueduct.png"],
}
