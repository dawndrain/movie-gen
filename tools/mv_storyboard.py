#!/usr/bin/env python3
"""Generate storyboard.html for a music-video project.

    python3 ../tools/mv_storyboard.py [--clips outputs/video1]

Reads spec_animatic.py (SHOTS, LYRICS, AR, AUDIO, END) and frames_spec.py
(FRAMES prompts) from the CWD. Every shot gets a card: frame (or playable
clip if --clips has <name>.mp4), cut window, the lyric lines inside the
window, and the frame prompt — so notes can name shots precisely.
"""
import argparse
import html
import importlib.util
from pathlib import Path

PROJ = Path.cwd()


def load(name):
    s = importlib.util.spec_from_file_location(name, PROJ / f"{name}.py")
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--clips", default=None)
    args = ap.parse_args()

    spec = load("spec_animatic")
    fr = load("frames_spec")
    try:
        mo = load("motion")
    except FileNotFoundError:
        mo = None
    NEG = ("Everything moves at NORMAL REAL-TIME SPEED ... [global negative "
           "block, identical on every clip; see tools/mv_clips.py]")
    title = PROJ.name.replace("_", " ")
    clips = Path(args.clips) if args.clips else None

    # Optional cast header: frames_spec.CAST = [(name, img, blurb), ...]
    cast_block = ""
    if getattr(fr, "CAST", None):
        cast_cards = "".join(
            f'<div class="castcard"><img src="{html.escape(img)}">'
            f'<div><b>{html.escape(cname)}</b><br>'
            f'<span class="blurb">{html.escape(blurb)}</span></div></div>'
            for cname, img, blurb in fr.CAST)
        cast_block = f'<div class="cast">{cast_cards}</div>'

    cards = []
    for i, (name, tin, frame, kb) in enumerate(spec.SHOTS):
        tout = spec.SHOTS[i + 1][1] if i + 1 < len(spec.SHOTS) else spec.END
        img = frame if frame else f"frames/{name}.png"
        lyr = " / ".join(t for a, b, t in getattr(spec, "LYRICS", [])
                         if a < tout and b > tin and t)
        prompt = fr.FRAMES.get(name, "(reused frame — see its own shot)")
        clip_prompt = ""
        if mo is not None:
            default_motion = {
                "in": "The camera slowly pushes in while the scene itself "
                      "moves at normal full speed.",
                "out": "The camera slowly pulls back while the scene itself "
                       "moves at normal full speed.",
            }.get(kb, "Locked-off static camera; the scene itself moves at "
                      "normal full speed.")
            motion = mo.MOTION.get(name, default_motion)
            refs = mo.REFS.get(name, getattr(mo, "DEFAULT_REFS", []))
            clip_prompt = (f"{motion} || {mo.VIDEO_STYLE} || refs: "
                           f"{', '.join(refs) if refs else 'none'} || {NEG}")
        clip = clips / f"{name}.mp4" if clips else None
        media = (f'<video controls preload="none" poster="{img}" '
                 f'src="{clip}"></video>' if clip and (PROJ / clip).exists()
                 else f'<img src="{img}" loading="lazy">')
        kbs = {"in": "push in", "out": "push out", None: "LOCKED OFF"}.get(kb, kb)
        cards.append(f"""
<div class="shot" id="{name}">
  <h3>{i+1:02d} — {name} <span class="t">{tin:.1f}s → {tout:.1f}s
  ({tout-tin:.1f}s) &middot; {kbs}</span></h3>
  {media}
  <button class="aud" onclick="playWin({tin:.2f},{tout:.2f})">♪ play this window</button>
  {f'<p class="lyr">♪ {html.escape(lyr)}</p>' if lyr else ''}
  <details><summary>frame prompt</summary>
  <p class="prompt">{html.escape(prompt)}</p></details>
  {f'<details><summary>clip prompt</summary><p class="prompt">{html.escape(clip_prompt)}</p></details>' if clip_prompt else ''}
</div>""")

    out = PROJ / "storyboard.html"
    out.write_text(f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>{title} — storyboard</title>
<style>
 body {{ background:#111; color:#ddd; font-family:Georgia,serif;
        max-width:1050px; margin:2em auto; padding:0 1em; }}
 h1 {{ font-weight:normal; }} .t {{ color:#888; font-size:0.75em; }}
 .cast {{ display:flex; gap:1.2em; flex-wrap:wrap; margin:0.8em 0 0.4em; }}
 .castcard {{ display:flex; gap:0.6em; align-items:center; }}
 .castcard img {{ width:72px; height:72px; object-fit:cover;
        border-radius:50%; border:1px solid #444; }}
 .castcard .blurb {{ color:#999; font-size:0.8em; max-width:220px;
        display:inline-block; }}
 h3 {{ font-weight:normal; margin:1.6em 0 0.4em; color:#fff; }}
 img, video {{ width:100%; background:#000; display:block; }}
 .lyr {{ color:#cb9; margin:0.4em 0 0; }}
 details {{ margin-top:0.3em; color:#999; }} .prompt {{ font-size:0.85em;
   color:#8a8a8a; line-height:1.45; }}
 a {{ color:#9bc; }}
 .aud {{ background:#222; color:#cb9; border:1px solid #444; padding:2px 10px;
        margin-top:4px; cursor:pointer; font-family:inherit; }}
</style></head><body>
<audio id="master" src="{spec.AUDIO}" preload="auto"></audio>
<script>
let stopT = null;
function playWin(a, b) {{
  const m = document.getElementById('master');
  m.currentTime = a; m.play();
  if (stopT) clearTimeout(stopT);
  stopT = setTimeout(() => m.pause(), (b - a) * 1000);
}}
</script>
<h1>{title} — storyboard</h1>
{cast_block}
<p><a href="outputs/previews/animatic_v1.mp4">animatic</a>
{f' &middot; <a href="outputs/previews/movie_v1.mp4">movie</a>' if (PROJ/'outputs/previews/movie_v1.mp4').exists() else ''}
&middot; {len(spec.SHOTS)} shots &middot; {spec.END:.0f}s &middot; {spec.AR}</p>
{''.join(cards)}
</body></html>""")
    print(out)


if __name__ == "__main__":
    main()
