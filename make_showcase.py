#!/usr/bin/env python3
"""The master index of every film / music video / animatic.

    python3 make_showcase.py        # regenerates showcase.html

To add or update a video, edit the VIDEOS entry (one dict per card) and
rerun. Fields:
    id      stable anchor slug — use it when giving feedback ("re: lucky")
    title   card title
    blurb   one-liner
    src     repo-relative path to the playable file (the review copy)
    dur     duration string shown on the card
    yt      YouTube URL (omit if not uploaded)
    yt_note override the YouTube pill label (e.g. upload is an older cut)
    tag     small badge, e.g. "film v3" / "animatic v2" / "not yet on YouTube"
    board   repo-relative storyboard.html (omit if the project has none)

The script errors loudly on missing src files and warns on missing boards,
so a stale entry can't silently ship.
"""
from pathlib import Path

ROOT = Path(__file__).parent

PLAYLIST = "https://www.youtube.com/playlist?list=PLHQe2PTI1AqU"

SECTIONS = [
    ("Music Videos", [
        dict(id="i-am-peace", title="I Am Peace",
             blurb="“The Conqueror Tamed” — dark epic oil, 21:9.",
             src="i_am_peace2/outputs/previews/movie_v4.mp4", dur="3:37",
             yt="https://youtu.be/fysNPfQjFXU", yt_note="v3 on YouTube",
             tag="movie v4 — notes round 8/05, awaiting review",
             board="i_am_peace2/storyboard.html"),
        dict(id="mother-we-share", title="The Mother We Share",
             blurb="CHVRCHES — soft luminous style.",
             src="mother_we_share/outputs/previews/movie_v6.mp4", dur="3:12",
             yt="https://youtu.be/LSsHpa28fOc", yt_note="v5 on YouTube",
             tag="movie v6 — notes round 8/05, awaiting review",
             board="mother_we_share/storyboard.html"),
        dict(id="lucky", title="Lucky",
             blurb="A chain of affectionate idioms, literalized.",
             src="lucky/outputs/previews/movie_v2.mp4", dur="3:13",
             yt="https://youtu.be/slklOt_JZ38", board="lucky/storyboard.html"),
        dict(id="take-the-reins", title="Take the Reins",
             blurb="Vinny Marchi.",
             src="take_the_reins/outputs/previews/movie_v6.mp4", dur="2:41",
             yt="https://youtu.be/gxWv9ZDaMDQ", board="take_the_reins/storyboard.html"),
        dict(id="marble", title="Marble — The Hunted",
             blurb="Moonlit forest chase, painted style.",
             src="marble2/outputs/previews/movie_v2.mp4", dur="2:25",
             tag="not yet on YouTube", board="marble2/storyboard.html"),
        dict(id="marble-live", title="Marble — The Hunted (Live Action)",
             blurb="Same hunt, live-action look.",
             src="marble2_live/outputs/previews/movie_v3.mp4", dur="2:25",
             yt="https://youtu.be/KFhvFOGQVVk", board="marble2_live/storyboard.html"),
        dict(id="barcelona", title="Barcelona",
             blurb="“Walking Out of the Flashbacks” — live-action look.",
             src="barcelona2/outputs/previews/movie_v1.mp4", dur="3:30",
             tag="not yet on YouTube", board="barcelona2/storyboard.html"),
        dict(id="friends-live", title="We're Going to Be Friends (Live Action)",
             blurb="Live-action restyle of the Egg music video — full movie cut.",
             src="friends_live/outputs/previews/movie_v2.mp4", dur="2:29",
             tag="movie v2 — awaiting review",
             yt="https://youtu.be/I1ITFt88nPM", yt_note="YouTube (animatic) ↗",
             board="friends_live/storyboard.html"),
        dict(id="friends", title="We're Going to Be Friends",
             blurb="Egg's take on the White Stripes school-friendship song.",
             src="friends_spin/outputs/previews/movie_v3.mp4", dur="2:29",
             yt="https://youtu.be/jM9KHL0WKo4", board="friends_spin/storyboard.html"),
        dict(id="honey-and-glass", title="Honey and Glass",
             blurb="Envy, confidence, and arriving at self-worth.",
             src="honey_and_glass/outputs/previews/movie_v4.mp4", dur="1:57",
             yt="https://youtu.be/C-l_X5oKUMU", board="honey_and_glass/storyboard.html"),
        dict(id="me-you-steve", title="You, Me and Steve",
             blurb="Garfunkel and Oates.",
             src="me_you_steve/outputs/previews/movie_v4.mp4", dur="1:57",
             yt="https://youtu.be/sLkD2B8bSFQ", yt_note="v3 on YouTube",
             tag="movie v4 — notes round 8/05, awaiting review",
             board="me_you_steve/storyboard.html"),
        dict(id="softer", title="Softer, Worse, Slower, Weaker",
             blurb="Sam Strake.",
             src="softer/outputs/previews/movie_v2_live.mp4", dur="1:54",
             yt="https://youtu.be/mgz1uyvDlck", board="softer/storyboard.html"),
        dict(id="homo-sapien", title="Homo Sapien",
             blurb="Lenka.",
             src="other_movies/homo_sapien/outputs/previews/v3_full.mp4",
             dur="3:59", yt="https://youtu.be/QlP-dhZTQUE",
             yt_note="v2 master on YouTube",
             tag="v3 — flower fix, master rebuild after approval",
             board="other_movies/homo_sapien/storyboard.html"),
    ]),
    ("Short Films", [
        dict(id="long-game", title="The Long Game",
             blurb="Smartass Cass lives a whole life inside an immersive VR game.",
             src="long_game/outputs/previews/youtube_v18_1080p.mp4", dur="11:06",
             yt="https://youtu.be/q40M08SOhGs", board="long_game/storyboard.html"),
        dict(id="walters-deal", title="Walter's Deal — the Movie",
             blurb="A “traveling” machine that looks a lot like teleportation. "
                   "Based on the book by Philipp Lehner.",
             src="other_movies/walters_deal/outputs/preview_v1.mp4", dur="5:18",
             yt="https://youtu.be/pHtF_ApUjRo",
             board="other_movies/walters_deal/storyboard.html"),
        dict(id="rabbit-hole", title="And I Show You How Deep the Rabbit Hole Goes",
             blurb="Adaptation of Scott Alexander's short story.",
             src="rabbit_hole/outputs/movie_v9.mp4", dur="18:06",
             tag="movie v9 — friends-screening notes round, awaiting review",
             yt="https://youtu.be/RHPe8eyK5ls", yt_note="YouTube (v1) ↗",
             board="rabbit_hole/storyboard.html"),
        dict(id="tk", title="TK & The Great Work",
             blurb="Adapted from Robert Drain's “The Great Work in the "
                   "United States”.",
             src="tk/outputs/film_v3.mp4", dur="22:57", tag="film v3",
             board="tk/storyboard.html"),
        dict(id="planet-spaniel", title="Planet Spaniel",
             blurb="Cavalier nature-doc, cinematic cut.",
             src="planet_spaniel/outputs/film_v6.mp4", dur="6:34", tag="film v6",
             yt="https://youtu.be/RZx9-W7Na98", yt_note="YouTube (v1) ↗", board="planet_spaniel/storyboard.html"),
        dict(id="eye-of-argon", title="The Eye of Argon",
             blurb="Jim Theis's legendarily bad sword-and-sorcery novella, "
                   "played dead straight — every word taken literally.",
             src="eye_of_argon/outputs/movie_film_v2.mp4", dur="15:19",
             tag="film v2 — not yet on YouTube",
             board="eye_of_argon/storyboard.html"),
        dict(id="www-acacia", title="Who Would Win? — Elephant vs. the Ants",
             blurb="Six tonnes of elephant. Five milligrams of ant, times "
                   "one hundred thousand.",
             src="who_would_win/outputs/acacia_film_v4.mp4", dur="0:56",
             tag="film v4 — reframed ELEPHANT vs. THE ANTS: stomp beat, ants into the trunk, WINNER: THE ANTS",
             board="who_would_win/boards.html"),
        dict(id="www-graywhales", title="Who Would Win? — Orcas vs. Gray Whales",
             blurb="The pod was not even hunting. It did not matter.",
             src="who_would_win/outputs/gray_whales_film_v3.mp4", dur="0:45",
             tag="film v3 — surface circling beat; 'this again' moved "
                 "to orca-vs-seals",
             board="who_would_win/boards.html"),
        dict(id="www-duckhorses", title="Who Would Win? — 100 Duck-Sized Horses",
             blurb="A hundred horses the size of ducks. One duck the size "
                   "of a horse. He agreed to fight both.",
             src="who_would_win/outputs/duck_horses_film_v5.mp4", dur="1:18",
             tag="film v5 — horror chase pass: loaf-man recast, duck-scale "
                 "horsenado, drake POV, Bread. subs",
             board="who_would_win/boards.html"),
        dict(id="www-persistence", title="Who Would Win? — The Persistence Hunt",
             blurb="The kudu: sixty miles an hour. The man: eleven. But a "
                   "kudu cannot sweat.",
             src="who_would_win/outputs/persistence_film_v3.mp4", dur="0:44",
             tag="film v3 — kudu-POV shot, full slasher score",
             board="who_would_win/boards.html"),
        dict(id="www-persistence-horror",
             title="Who Would Win? — The Persistence Hunt (HORROR REBUILD)",
             blurb="Full horror restructure: cold open, delayed title, "
                   "dusk-to-night arc, false-safe score-out, footstep "
                   "metronome, the shadow falls. Drink-sharing gag CUT.",
             src="who_would_win/outputs/persistence_film_v4.mp4",
             dur="1:18",
             tag="film v4 — all 6 new clips first-roll; awaiting notes "
                 "(A/B pending: title placement, water-bottle beat)",
             board="who_would_win/boards.html"),
        dict(id="www-emu", title="Who Would Win? — The Great Emu War",
             blurb="November, 1932. The Australian Army marches on the "
                   "emus. This is a true story.",
             src="who_would_win/outputs/emu_film_v4.mp4", dur="1:47",
             tag="film v4 — KEN BURNS cut: sepia stills, letters read aloud, tactical map, the Wikipedia card",
             board="who_would_win/boards.html"),
        dict(id="www-gorilla", title="Who Would Win? — 5 Humans vs. 1 Silverback",
             blurb="First of the Who Would Win matchup shorts. There is only Gary.",
             src="who_would_win/outputs/gorilla_film_v6.mp4", dur="0:50",
             tag="film v6 — one-at-a-time entrances, grounded swarm reshoot, realism verdict",
             board="who_would_win/storyboard.html"),
        dict(id="www-dash", title="Who Would Win? — The 100-Yard Dash",
             blurb="Grizzly vs. a sprint champion vs. Dave.",
             src="who_would_win/outputs/dash_film_v7.mp4", dur="0:42",
             tag="film v5 — Onion register: 20-yd handicap, aerial, bear stops at Dave",
             board="who_would_win/storyboard.html"),
        dict(id="www-polar", title="Who Would Win? — Polar Bear vs. Men, One at a Time",
             blurb="One challenger at a time, by agreement among the men. "
                   "The bear has agreed to nothing.",
             src="who_would_win/outputs/polar_queue_film_v3.mp4", dur="0:54",
             tag="film v3 — watch-check clip cut; straight from challenger one to the tired bear",
             board="who_would_win/boards.html"),
        dict(id="www-puppies", title="Who Would Win? — Puppies vs. One Human",
             blurb="He is down in four seconds. The licking is systematic.",
             src="who_would_win/outputs/puppies_film_v2.mp4", dur="0:20",
             tag="film v2 — trim pass",
             board="who_would_win/boards.html"),
        dict(id="www-snail", title="Who Would Win? — Man vs. the Immortal Snail",
             blurb="One metre an hour, forever. Shot as a thriller.",
             src="who_would_win/outputs/snail_film_v1.mp4", dur="0:24",
             tag="film v1 — batch 2, awaiting review",
             board="who_would_win/boards.html"),
        dict(id="www-walmart", title="Who Would Win? — $100 at Walmart vs. a Legionary",
             blurb="A gameshow now. $100, one store, 3 PM: a Roman "
                   "legionary. The audience loves the lava lamp.",
             src="who_would_win/outputs/walmart_film_v4.mp4", dur="1:33",
             tag="film v4 — notes pass: cold open, 100-second clock + cart sprint, legionary hype package, hard cut on PROP!",
             board="who_would_win/boards.html"),
        dict(id="www-football", title="Who Would Win? — Gary, Running Back",
             blurb="Every trope in the book. Then the snap.",
             src="who_would_win/outputs/gary_football_film_v3.mp4", dur="1:04",
             tag="film v3 — announcer out, Homecoming restage; new: film-room "
                 "scout, ref huddle, dangling slow clap",
             board="who_would_win/boards.html"),
        dict(id="www-car", title="Who Would Win? — Man vs. Car",
             blurb="The sedan weighs one point four tonnes and cannot be "
                   "intimidated.",
             src="who_would_win/outputs/car_film_v2.mp4", dur="0:26",
             tag="film v2 — caught-on-camera phone footage, no narrator; boxer's-fracture verdict",
             board="who_would_win/boards.html"),
        dict(id="www-kangaroo", title="Who Would Win? — Man vs. Kangaroo, Boxing Rules",
             blurb="A kangaroo's feet cannot step backward.",
             src="who_would_win/outputs/kangaroo_film_v2.mp4", dur="0:47",
             tag="film v2 — PPV fight night: tape card, bell, the kick that CONNECTS",
             board="who_would_win/boards.html"),
        dict(id="www-romans", title="Who Would Win? — One Tank vs. the Roman Legion",
             blurb="Rome knows a siege when it sees one.",
             src="who_would_win/outputs/romans_film_v2.mp4", dur="1:05",
             tag="film v2 — DEADLIEST WARRIOR: expert talking heads, ballista weapons test, 1,000-battle sim",
             board="who_would_win/boards.html"),
        dict(id="www-triangle", title="Who Would Win? — Snake vs. Mongoose vs. Steve",
             blurb="Both parties have noticed him.",
             src="who_would_win/outputs/triangle_film_v2.mp4", dur="0:23",
             tag="film v2 — trim pass, realism verdict line",
             board="who_would_win/boards.html"),
        dict(id="www-sixpct", title="Who Would Win? — The 6%: One Man's Ladder",
             blurb="Todd wins the goose fight for real. The rest is "
                   "theoretical.",
             src="who_would_win/outputs/six_pct_film_v2.mp4", dur="1:00",
             tag="film v2 — fantasy-first elephant beat: Todd wins in his head, Marcus objects, reality lifts him",
             board="who_would_win/boards.html"),
        dict(id="dognapped", title="DOGNAPPED",
             blurb="Cuddlepup heist comedy — full performed-dialogue film.",
             src="dognapped/outputs/film_v4.mp4", dur="6:07", tag="film v4",
             yt="https://youtu.be/e1tpSBnuCZg", yt_note="YouTube (animatic) ↗",
             board="dognapped/storyboard.html"),
    ]),
    ("Animatics & Works in Progress", [
        dict(id="egil", title="EGIL — a film of Egil's Saga",
             blurb="Icelandic saga adaptation.",
             src="other_movies/egils_saga/animatic_v1.mp4", dur="~10 min",
             tag="animatic v1", board="other_movies/egils_saga/storyboard.html"),
        dict(id="ars-longa", title="Ars Longa, Vita Brevis",
             blurb="Cold ending, parchment cutaway style.",
             src="ars_longa/outputs/animatic_v2.mp4", dur="~13 min",
             tag="animatic v2", board="ars_longa/storyboard.html"),
        dict(id="goddess", title="The Goddess of Everything Else",
             blurb="Narrated animatic.",
             src="goddess/outputs/animatic_v5_speed12.mp4", dur="13:05",
             tag="animatic v5", yt="https://youtu.be/CI1c-PRKkp8",
             board="goddess/storyboard.html"),
        dict(id="goddess-film", title="The Goddess of Everything Else — film pass",
             blurb="First three minutes animated (prologue through Cancer's entrance).",
             src="goddess/outputs/film3min_v1.mp4", dur="3:10",
             tag="film pass v1 — awaiting review", board="goddess/storyboard.html"),
        dict(id="amigara", title="The Enigma of Amigara Fault",
             blurb="Junji Ito's horror manga — the first horror film. "
                   "Director's restructure; frames and voices only, no "
                   "video shot yet.",
             src="amigara/outputs/animatic_v5.mp4", dur="6:58",
             tag="animatic v5", board="amigara/storyboard.html"),
        dict(id="skylight", title="Skylight",
             blurb="Sci-fi exploration of bipolar, from Dawn's scriptment.",
             src="skylight/outputs/animatic_v6.mp4", dur="11:54",
             tag="animatic v6", board="skylight/storyboard.html"),
        dict(id="whispering-earring", title="The Whispering Earring",
             blurb="Scott Alexander parable, painterly.",
             src="whispering_earring/outputs/animatic_v4.mp4", dur="3:03",
             tag="animatic v4 — awaiting review", yt="https://youtu.be/pDsfK6vZxyY",
             yt_note="YouTube (v3) ↗",
             board="whispering_earring/storyboard.html"),
        dict(id="white-company", title="The White Company",
             blurb="Storyboard first pass.",
             src="other_movies/white_company/outputs/animatic_v1.mp4", dur="~8 min",
             tag="animatic v1", board="other_movies/white_company/storyboard.html"),
        dict(id="carl", title="Dungeon Crawler Carl",
             blurb="Book One animatic.",
             src="other_movies/carl/outputs/animatic_v2.mp4", dur="~9 min",
             tag="animatic v2", board="other_movies/carl/storyboard.html"),
        dict(id="hork-bajir", title="The Hork-Bajir Chronicles",
             blurb="Animorphs film treatment.",
             src="other_movies/animorphs/outputs/preview_hb3.mp4", dur="~7 min",
             tag="preview hb3", board="other_movies/animorphs/storyboard.html"),
        dict(id="animorphs-david", title="Animorphs: The David Trilogy",
             blurb="Film treatment first pass.",
             src="other_movies/animorphs_david/outputs/preview_dv1.mp4", dur="6:14",
             tag="preview dv1", yt="https://youtu.be/LOBG3N7pgVA",
             board="other_movies/animorphs_david/storyboard.html"),
        dict(id="vaulted-sky", title="The Vaulted Sky",
             blurb="Mewtwo film treatment.",
             src="other_movies/mewtwo/outputs/preview_v3.mp4", dur="~10 min",
             tag="preview v3", board="other_movies/mewtwo/storyboard.html"),
        dict(id="variance", title="The Variance",
             blurb="Overwhelming-beauty storyboard, first pass.",
             src="other_movies/overwhelming_beauty/outputs/preview_tv1.mp4",
             dur="~4 min", tag="preview tv1",
             board="other_movies/overwhelming_beauty/storyboard.html"),
        dict(id="lady-like", title="Lady Like",
             blurb="Music-video animatic.",
             src="lady_like/outputs/previews/animatic_v1.mp4", dur="~3 min",
             tag="animatic v1"),
        dict(id="someone-you-loved", title="Someone You Loved",
             blurb="Music-video animatic.",
             src="someone_you_loved/outputs/previews/animatic_v1.mp4", dur="~3 min",
             tag="animatic v1"),
    ]),
]

HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Dawn's Films &amp; Music Videos</title>
<style>
  :root {
    --bg: #0f1115; --card: #1a1e26; --text: #e8eaf0; --muted: #9aa3b2;
    --accent: #7fb4ff; --badge: #2a3140;
  }
  * { box-sizing: border-box; }
  body {
    margin: 0; padding: 2rem 1.5rem 4rem;
    background: var(--bg); color: var(--text);
    font: 16px/1.5 -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  }
  .wrap { max-width: 1240px; margin: 0 auto; }
  h1 { font-size: 1.9rem; margin: 0 0 .25rem; }
  .sub { color: var(--muted); margin-bottom: 1rem; }
  .playlist-link {
    display: inline-block; margin-bottom: 1rem; padding: .5rem 1rem;
    background: var(--card); border: 1px solid var(--badge); border-radius: 8px;
    color: var(--accent); text-decoration: none; font-weight: 600;
  }
  .playlist-link:hover { border-color: var(--accent); }
  .note { color: var(--muted); font-size: .85rem; margin-bottom: 1.5rem; }
  h2 {
    font-size: 1.25rem; margin: 2.5rem 0 1rem;
    border-bottom: 1px solid var(--badge); padding-bottom: .4rem;
  }
  .grid {
    display: grid; gap: 1.5rem;
    grid-template-columns: repeat(auto-fill, minmax(340px, 1fr));
  }
  .card {
    background: var(--card); border-radius: 12px; overflow: hidden;
    border: 1px solid #232936;
  }
  .card:target { border-color: var(--accent); }
  .card video { display: block; width: 100%; aspect-ratio: 16/9; background: #000; }
  .card .info { padding: .8rem 1rem 1rem; }
  .card h3 { margin: 0 0 .2rem; font-size: 1.05rem; }
  .card h3 a { color: var(--text); text-decoration: none; }
  .card p { margin: 0; color: var(--muted); font-size: .88rem; }
  .meta { display: flex; gap: .6rem; align-items: center; margin-top: .45rem; flex-wrap: wrap; }
  .dur { color: var(--accent); font-size: .82rem; }
  .yt, .board {
    font-size: .8rem; color: var(--text); text-decoration: none;
    background: var(--badge); padding: .15rem .55rem; border-radius: 999px;
  }
  .yt:hover, .board:hover { background: #354056; }
  .tag {
    font-size: .75rem; color: var(--muted);
    border: 1px solid var(--badge); padding: .12rem .5rem; border-radius: 999px;
  }
</style>
</head>
<body>
<div class="wrap">
  <h1>Dawn's Films &amp; Music Videos</h1>
  <div class="sub">AI-generated films and music videos, made with the videogen pipeline (Claude + Seedance).</div>
  <a class="playlist-link" href="__PLAYLIST__">▶ Watch the finished stuff as a YouTube playlist (great on TV)</a>
  <div class="note">Videos below play the local files straight from this repo, so this page works offline.
  <b>YouTube ↗</b> jumps to the uploaded copy; <b>Storyboard</b> opens the project's shot-by-shot board.
  (YouTube embeds can't run on a <code>file://</code> page — the player needs an HTTP referrer and errors
  with code 153 — so this page plays local files instead.)<br>
  Generated by <code>make_showcase.py</code> — edit the VIDEOS list there, not this file.
  Card titles are anchor links (e.g. <code>#dognapped</code>) — handy names for giving notes.</div>
"""


def card(v):
    meta = [f'<span class="dur">{v["dur"]}</span>']
    if v.get("tag"):
        meta.append(f'<span class="tag">{v["tag"]}</span>')
    if v.get("yt"):
        meta.append(f'<a class="yt" href="{v["yt"]}">{v.get("yt_note", "YouTube ↗")}</a>')
    if v.get("board"):
        meta.append(f'<a class="board" href="{v["board"]}">Storyboard</a>')
    return (f'    <div class="card" id="{v["id"]}">\n'
            f'      <video controls preload="metadata" src="{v["src"]}"></video>\n'
            f'      <div class="info"><h3><a href="#{v["id"]}">{v["title"]}</a></h3>'
            f'<p>{v["blurb"]}</p>\n'
            f'      <div class="meta">{"".join(meta)}</div></div>\n'
            f'    </div>\n')


def main():
    missing = []
    for _, vids in SECTIONS:
        for v in vids:
            if not (ROOT / v["src"]).exists():
                missing.append(v["src"])
            if v.get("board") and not (ROOT / v["board"]).exists():
                print(f"warning: storyboard missing for {v['id']}: {v['board']}")
    if missing:
        raise SystemExit("missing video files:\n  " + "\n  ".join(missing))

    parts = [HEAD.replace("__PLAYLIST__", PLAYLIST)]
    for title, vids in SECTIONS:
        parts.append(f'\n  <h2>{title}</h2>\n  <div class="grid">\n')
        parts.extend(card(v) for v in vids)
        parts.append('  </div>\n')
    parts.append('</div>\n</body>\n</html>\n')
    out = ROOT / "showcase.html"
    out.write_text("".join(parts))
    n = sum(len(v) for _, v in SECTIONS)
    print(f"wrote {out} — {n} videos in {len(SECTIONS)} sections")


if __name__ == "__main__":
    main()
