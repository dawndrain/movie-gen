#!/usr/bin/env python3
"""Install 2026-08-09 reshoot winners: archive old takes -> rejects/,
copy picked candidates -> video1/, drop stale film segments, then
`python3 make_film.py v3`. Also writes candidates_aug9.html for review.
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

# Dawn's picks 2026-08-09 review: "old" = revert to the v2 take (rejects/*_take1)
WINNERS = {
    "a07_feeding": "c2",
    "b02_first_leap": "c2",
    "b03_tumble": "old",
    "b07_zoomies": "old",
    "c03_stopover": "c1",
    "c07_sofa_peril": "c1",  # 2026-08-12: Dawn switched to c1 (look lingers on the sofa pup)
    "c08_storm": "old",
    "d05_spring_bliss": "c2",  # Dawn flip-flopped on the nose snowflake and settled here; v5 (d05=c1) is superseded
    "e04_sunset": "old",
}
NOTES = {
    "a07_feeding": "mother stays on the rim to the last frame (vanish fixed); c3 = she mouth-feeds the pups",
    "b02_first_leap": "spot moved high/back; c2 = long wobble-flap flight",
    "b03_tumble": "spot cleaned off blaze; rock, roll, shake, ends sitting",
    "b07_zoomies": "restaged; c1 = sprint into the distance and back, c2 = all five pups chase",
    "c03_stopover": "ears ARE the parachutes now — no chutes, no strings",
    "c07_sofa_peril": "spot moved high/back; steps in from the garden door",
    "c08_storm": "line recoloured: Blenheim lead, tricolour, ruby, black-and-tan",
    "d05_spring_bliss": "spot moved high/back; eyes drift shut, chin settles",
    "e04_sunset": "spot smaller + at the very back of the crown (spot-removed frame also exists)",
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
    page = ["<!doctype html><meta charset=utf-8><title>Planet Spaniel — Aug 9 reshoots</title>",
            "<style>body{font-family:system-ui;background:#111;color:#eee;margin:2em}"
            "h2{margin-top:1.6em}video{width:31%;margin:.5%;background:#000}"
            ".w{outline:3px solid #6c6}small{color:#aaa}</style>",
            "<h1>Planet Spaniel — reshoot round 2026-08-09</h1>",
            "<p>Green outline = installed in film_v3. Old take shown first.</p>"]
    for shot, win in WINNERS.items():
        archived = archive(shot)
        src = (REJ / f"{shot}_take1.mp4") if win == "old" \
            else (CAND / f"{shot}__{win}.mp4")
        if not src.exists():
            raise SystemExit(f"missing winner {src}")
        shutil.copy(src, V1 / f"{shot}.mp4")
        for seg in SEGS.glob(f"*_{shot}.mp4"):
            seg.unlink()
        page.append(f"<h2>{shot}</h2><small>{NOTES.get(shot, '')}</small><br>")
        ocls = " class=w" if win == "old" else ""
        page.append(f"<video controls preload=none{ocls} "
                    f"src='outputs/rejects/{shot}_take1.mp4'></video>")
        for c in sorted(CAND.glob(f"{shot}__c*.mp4")):
            cls = " class=w" if c.name == src.name else ""
            page.append(f"<video controls preload=none{cls} src='outputs/candidates/{c.name}'></video>")
        print(f"installed {shot} <- {win}" + (f" (was -> rejects/{archived.name})" if archived else ""))
    (HERE / "candidates_aug9.html").write_text("\n".join(page))
    print("wrote candidates_aug9.html")
    subprocess.run([sys.executable, "make_film.py", sys.argv[1] if len(sys.argv) > 1 else "v3"],
                   cwd=HERE, check=True)


if __name__ == "__main__":
    main()
