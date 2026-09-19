#!/usr/bin/env python3
"""Install 2026-08-12 reshoot winners (tree-nest restages, yip, breeze).
Archives current takes -> rejects/, installs picks, drops stale segments,
rebuilds. Writes candidates_aug12.html.
Usage: python3 install_round_aug12.py [label]
"""
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
V1 = HERE / "outputs" / "video1"
REJ = HERE / "outputs" / "rejects"
CAND = HERE / "outputs" / "candidates"
SEGS = HERE / "outputs" / "film_segs"

WINNERS = {
    "a07_feeding": "d2",
    "b02_first_leap": "d2",
    "b03_tumble": "d1",
    "e04_sunset": "d2",
}
NOTES = {
    "a07_feeding": "nest now in the tree fork; d2 = pup takes the biscuit straight from her mouth",
    "b02_first_leap": "leaps from the tree nest and tumbles down out of frame (ends on empty nest); d2 = mid-air backflip",
    "b03_tumble": "clean blaze; rolls up, looks at camera, tiny yip at the end",
    "e04_sunset": "no spot; steady breeze streams ears + tail all the way through",
}


def archive(shot):
    cur = V1 / f"{shot}.mp4"
    if not cur.exists():
        return None
    REJ.mkdir(parents=True, exist_ok=True)
    k = 1
    while (REJ / f"{shot}_take{k}.mp4").exists():
        k += 1
    dst = REJ / f"{shot}_take{k}.mp4"
    shutil.move(str(cur), dst)
    return dst


def main():
    page = ["<!doctype html><meta charset=utf-8><title>Planet Spaniel — Aug 12 reshoots</title>",
            "<style>body{font-family:system-ui;background:#111;color:#eee;margin:2em}"
            "h2{margin-top:1.6em}video{width:31%;margin:.5%;background:#000}"
            ".w{outline:3px solid #6c6}small{color:#aaa}</style>",
            "<h1>Planet Spaniel — reshoot round 2026-08-12</h1>",
            "<p>Green outline = installed. First video in each row = the take it replaced.</p>"]
    for shot, win in WINNERS.items():
        old = archive(shot)
        src = CAND / f"{shot}__{win}.mp4"
        if not src.exists():
            raise SystemExit(f"missing winner {src}")
        shutil.copy(src, V1 / f"{shot}.mp4")
        for seg in SEGS.glob(f"*_{shot}.mp4"):
            seg.unlink()
        page.append(f"<h2>{shot}</h2><small>{NOTES.get(shot, '')}</small><br>")
        if old:
            page.append(f"<video controls preload=none src='outputs/rejects/{old.name}'></video>")
        for c in sorted(CAND.glob(f"{shot}__d*.mp4")):
            cls = " class=w" if c.name == src.name else ""
            page.append(f"<video controls preload=none{cls} src='outputs/candidates/{c.name}'></video>")
        print(f"installed {shot} <- {win}" + (f" (was -> rejects/{old.name})" if old else ""))
    (HERE / "candidates_aug12.html").write_text("\n".join(page))
    print("wrote candidates_aug12.html")
    subprocess.run([sys.executable, "make_film.py", sys.argv[1] if len(sys.argv) > 1 else "v6"],
                   cwd=HERE, check=True)


if __name__ == "__main__":
    main()
