# 8. Sharing: detail

The measurements, recipes and examples behind section 8 of [MOVIE_LESSONS.md](../MOVIE_LESSONS.md). Most of it is the playbook's full text from before the 2026-10-29 rewrite, kept word for word. When a rule is promoted into the playbook, its detail goes here.

## YouTube

- **Uploads stay manual.** `videos.insert` from an unaudited Google Cloud project locks the video PRIVATE for good. Drag the files into
  Studio. Studio turns the file name's hyphens into spaces ("01 SCP 055"), so match uploads on a normalised title.
- **Everything after the upload goes through the Data API** (`videos.update`, `playlistItems.insert`), which has no such lock.
  `~/Movies/antimemetics_masters/yt.py` (`auth`, `list`, `apply [--public] [--dry] N...`) reads UPLOAD_SHEET.md beside it and sets
  title, description, category 1, not-made-for-kids, licence and playlist position, and privacy on request. The OAuth desktop-client
  JSON stays in ~/Downloads and is never copied; the token lives at ~/.config/antimemetics_yt_token.json (chmod 600).
- `containsSyntheticMedia` can be set but not read back through the API, so tick "Altered content" in Studio to be sure.
- YouTube's Creative Commons option is CC BY, which can't relicense a CC BY-SA source. Keep the standard licence and put the
  attribution (author, source link, CC BY-SA 3.0) in every description.
- Music videos built on real songs collect Content ID claims. That's expected and fine for unlisted family playlists.
- Masters: `MASTER_DIR=<dir> NOLABELS=1 STANDINS=1` on the antimemetics builder gives 2560x1440 CRF 16 at about -18 LUFS. The approved
  cut comes from `release.py` (approved-only) and `build_label.py <sub> release`.

## r/aivideo

From a top-25 audit of the subreddit (2026-08-10) and the Planet Spaniel post:
- Winners ran under 2:30, with five-word-joke or cost-flex titles. Process and behind-the-scenes posts count as content.
- Put the "$30 / 2 hours / open repo" hook in the TITLE; nobody reads the first comment.
- Planet Spaniel went up on a Sunday afternoon as "Planet Spaniel, a nature documentary" and sat at 3 points after two hours. The plan
  was to repost on a US evening with a cost-hook title.
- Reddit takes frame 0 as the thumbnail. Prepend the film's best image as a single 1/24 s frame before the title card
  (planet_spaniel `film_master1440_v6_soarframe.mp4`: the soaring puppy, the director's pick as "the most emotional frame").

## Festivals

The AI-festival world is small (~30–40 active fests) and curation beats
search: FilmFreeway has no AI category, so keyword search both misses and
over-matches. Vet each fest on its own page; the tells that separate real
festivals from laurel mills are a physical venue, named humans, and
selective curation on one side — versus dozens of paid categories, monthly
"editions," pay-for-trophy ($100+) and paid-feedback upsells on the other.
Read the review pages: real fests have winners describing screenings; mills
have winners describing laurels. The inverted-economics fests (free entry,
grants paid TO selected filmmakers — e.g. Busan's Cinema Center fest) are
the strongest legitimacy signal there is. Most *general* festivals are a
trap: many now carry explicit no-AI clauses, and fees are non-refundable —
read the AI policy before paying anyone.

The deliverables kit, once per film: a sub-10:00 festival cut (10 minutes is
the commonest ceiling; cut it with the director row-by-row — see the v20
postmortem for the trim workflow), the 1440p master (same resolution trick
as the YouTube section), a trailer that is not just the first two minutes of
the film, stills ≥1920×1080 (one per era/act), a landscape cover and a 2:3
poster, a ~90-word and ~150-word synopsis, a third-person director bio (fests
paste it into programs verbatim), a first-person director's statement (the
WHY, not a synopsis rehash — the director writes these two personally), and
a one-page **production journal PDF** naming every AI tool honestly — several
fests hard-require it, and it's the natural home for repo/press/reception
links that FilmFreeway has no fields for (its only slots: one Website field,
News & Reviews for arbitrary article links — put the Reddit reception there —
and Files & Attachments for the PDF).

Mechanics: one FilmFreeway project, one live screener — updating the file
propagates to pending submissions, so alternate cuts need separate projects
(or separate portals: Runway runs its own). Don't buy the CineSend DCP
upsell at submission time — nobody needs a DCP until *selection*, and
DCP-o-matic builds one free overnight (2K flat, 24fps native — which our
films already are). Check premiere clauses before paying: prior online
posting killed nothing on the AI circuit we vetted, but each fest decides.
Some fests require an on-screen "made with AI" notice in the film itself —
check before mastering, it's a credits card. Awards are mostly laurels;
attend in person only when the room is worth more than the trophy (the fest
where your own toolchain's makers are on panels; the one announcing a
Cannes-pipeline advancement). And during revision loops, only re-encode the
480p preview — the master gets built once, after the director signs off.
