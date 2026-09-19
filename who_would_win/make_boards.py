#!/usr/bin/env python3
"""Generate storyboard frames for every un-shot scenario + boards.html.

Usage: python3 make_boards.py gen     # NBP frames (skips existing)
       python3 make_boards.py page    # boards.html
Frames land in boards/<ep>/<slug>.png at 2k so approved episodes can
reuse them as production start frames.
"""
import html
import subprocess
import sys
import shutil
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import boards_spec as bs

HERE = Path(__file__).parent
GEN = HERE.parent / "gen.py"
BOARDS = HERE / "boards"


def frames_of(ep: str, e: dict):
    """(slug, vo, prompt) triples for one episode, cards included."""
    out = [("t0_title", "WHO. WOULD. WIN.",
            f"{bs.TITLE_STYLE} On the left half: {e['left']}. On the "
            f"right half: {e['right']}. Giant distressed yellow block "
            "letters across the center read: WHO WOULD WIN? Smaller "
            f"clean white letters below read: {e['title_sub']}. No "
            "other text anywhere.")]
    for i, (slug, vo, desc) in enumerate(e["beats"], 1):
        out.append((f"b{i}_{slug}", vo, f"{bs.STYLE} {desc}"))
    wvo, wtext, wdesc = e["winner"]
    out.append(("z_winner", wvo, f"{bs.STYLE} {wdesc}"))
    return out


CAST_LOCK = (" Same performers as the reference image: every recurring "
             "person keeps exactly the face, hair, build and clothes they "
             "have in the reference image.")


def gen_one(ep: str, slug: str, prompt: str, ref: Path | None = None) -> str:
    out = BOARDS / ep / f"{slug}.png"
    if out.exists():
        return f"skip {ep}/{slug}"
    out.parent.mkdir(parents=True, exist_ok=True)
    cmd = [sys.executable, str(GEN), "image",
           prompt + (CAST_LOCK if ref else ""),
           "--resolution", "2k", "--aspect_ratio", "16:9"]
    if ref is not None and ref.exists():
        cmd += ["--image", str(ref)]
    err = ""
    for attempt in (1, 2, 3):
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode == 0 and r.stdout.strip():
            shutil.copy(Path(r.stdout.strip().splitlines()[-1]), out)
            return f"OK   {ep}/{slug}"
        err = (r.stdout + r.stderr).strip()[-160:]
        print(f"retry {ep}/{slug} ({attempt}): {err}", flush=True)
    return f"FAIL {ep}/{slug}"


def gen_episode(ep: str, e: dict) -> list:
    """b1 casts the episode; later beats + winner chain it as a ref so
    recurring humans keep one face (director note 2026-08-26)."""
    frames = frames_of(ep, e)
    res = [gen_one(ep, frames[0][0], frames[0][2])]          # title, no ref
    b1_slug = frames[1][0]
    res.append(gen_one(ep, b1_slug, frames[1][2]))           # b1 standalone
    ref = BOARDS / ep / f"{b1_slug}.png"
    for slug, _, prompt in frames[2:]:
        res.append(gen_one(ep, slug, prompt, ref=ref))
    return res


def gen_all():
    n = sum(len(frames_of(ep, e)) for ep, e in bs.EPISODES.items())
    print(f"{n} frames across {len(bs.EPISODES)} episodes")
    with ThreadPoolExecutor(max_workers=5) as pool:
        futs = [pool.submit(gen_episode, ep, e)
                for ep, e in bs.EPISODES.items()]
        for f in futs:
            for line in f.result():
                print(line, flush=True)


def page():
    secs = []
    for ep, e in bs.EPISODES.items():
        cells = []
        for slug, vo, _ in frames_of(ep, e):
            p = BOARDS / ep / f"{slug}.png"
            img = (f"<img loading=lazy src='boards/{ep}/{slug}.png'>"
                   if p.exists() else "<div class=missing>frame failed</div>")
            # dialogue / no-narrator beats carry their own speaker tags
            pre = "" if (vo.startswith("[") or vo.startswith("ANN:")
                         or ": \"" in vo[:24] or ", " in vo[:12]) else "ANN: "
            cells.append(f"<div class=cell>{img}"
                         f"<p class=vo>{pre}{html.escape(vo)}</p></div>")
        secs.append(f"<h2 id='{ep}'>{html.escape(e['title_sub'])} "
                    f"<span class=slug>({ep})</span></h2>"
                    f"<div class=row>{''.join(cells)}</div>")
    toc = " · ".join(f"<a href='#{ep}'>{ep}</a>" for ep in bs.EPISODES)
    (HERE / "boards.html").write_text(
        "<meta charset=utf-8><title>WHO WOULD WIN — all boards</title>"
        "<style>body{background:#111;color:#eee;font-family:sans-serif;"
        "max-width:1500px;margin:2em auto;padding:0 1em}"
        ".row{display:flex;gap:8px;overflow-x:auto}"
        ".cell{flex:0 0 340px}img{width:100%;border-radius:6px}"
        ".vo{color:#ffd75e;font-size:13px;margin:4px 0 0}"
        ".slug{color:#777;font-size:14px}a{color:#8cf}"
        ".missing{background:#622;padding:2em;border-radius:6px}"
        "h2{margin-top:2em}</style>"
        "<h1>WHO WOULD WIN? — storyboards for the whole slate</h1>"
        f"<p>{toc}</p>" + "".join(secs))
    print("boards.html written")


if __name__ == "__main__":
    if sys.argv[1] == "gen":
        gen_all()
    else:
        page()
