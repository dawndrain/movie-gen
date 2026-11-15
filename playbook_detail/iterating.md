# 2. Iterating: detail

The tools, files and evidence behind section 2 of [MOVIE_LESSONS.md](../MOVIE_LESSONS.md). Written 2026-10-29 from the antimemetics
notes rounds (2026-10-22 to 10-28). The war stories are in PROJECT_LOG.md; the earlier review text (regressions on polished cuts,
blooper-chasing, the sweep) is in [making.md](making.md).

## The evidence

- **Most improvements were reverts and deletes** (2026-10-25/26 notes pass). The director: "80% of our improvements ... have just been
  reverting clips and deletions". Re-rolls lost to the originals because of a selection effect: the original was the pick of its
  batch, and each picture fix also re-rolled the performance.
- **Regressions cost trust.** "I find the regressions very frustrating normally, since it feels so much like two steps forward and one
  step back, and sometimes the regressions are cartoonishly bad, like when Marion's chair magically scoots forward in realtime." After
  the guards below: "I am happy that we've converged on a workflow to make things monotonically better now without all these
  constant regressions" (2026-10-24).
- **Continuity churn crowded out delivery.** "It's so obnoxious being stuck on continuity errors when I don't actually care about
  continuity errors at all. Literally the whole point is that I don't want them to be distracting." (2026-10-22)
- **Screenings focus the notes.** After the friends screening: "It really forces me to just focus on the important things, instead of
  all the minutiae." (2026-10-22; notes in antimemetics/NOTES_SCREENING_2026-10-22.md)
- **Editing tools invite fiddling.** The trailer timing editor (antimemetics/trailer/outputs/page/editor/): "It's cool, but I think it
  invites too much perfectionist fiddling which isn't a good use of time." (2026-10-25)
- **The loop time.** A note round took about 30 minutes, of which rendering was 3–5. The rest was writing and checking, full chapter
  rebuilds, page rebuilds, and queue slots held by background agents. Showing each take at once as a stack, and rebuilding only after
  the pick, fixed most of it.

## The pages and the files behind them (antimemetics)

- **Storyboard:** `ep_page.py <sub> vN --base vN-1` builds review/<sub>/ (a symlink to sub_X/outputs/page/), keeps the version
  switcher and older versions' pages, and rebuilds the front index. Run it after every new cut, or she sees a stale page.
- **Checkpoints:** sub_X/outputs/page/checkpoints.json ({youtube, screening}). ep_page.py rebuilds vN_vs_<tag>.html against each one.
  By hand: `ep_page.py <sub> vN --base <ckpt> --compare <tag>`. Side-by-side pages (make_sbs.py) were dropped; she didn't like them.
- **Notes:** her per-shot notes save to sub_X/outputs/page/notes_<label>.json (and notes_all.json). When she says she left notes,
  read those files.
- **Approvals:** approvals.json (the approve button, or a "good"/"great" note), plus approvals_manual.json for approvals given in chat.
- **Candidate stacks:** `take_preview.py` puts a new clip on the storyboard as a pink-bordered stack in about 5 s (cand/ +
  candidates.json); `cand.py still` does the same for start frames. Her "use this" pick saves to picks.json through the make_browser.py
  server, and play-all plays her picks. `cand.py list` reads picks; `cand.py retire <sub> <shot>` clears a stack once its pick is built in.
- **Changes reel:** review/changes/make_changes.py, against the version she last watched (watched.json); reverts with
  review/changes/apply_reverts.py.
- **Releases:** `release.py <sub>` keeps each shot whose take is in a checkpoint cut or approved, reverts changed unapproved shots to
  the screening take, drops new unapproved shots, and writes review/release/<sub>.html. release_overrides.json holds her explicit
  picks. `release_check.py` builds review/release/check.html with an excerpt of every changed shot from the built cuts.
- **Frame lab:** review/framelab/ with the API `python3 framelab.py` (port 8810). It preloads a shot's frame prompt, inputs, the
  previous shot's last frame and the detected cast anchors; she edits, rolls several seeds, marks the winner, and sends it to the
  storyboard stack. Runs land in _work/framelab/<sub>/<shot>/<run>/run.json, each one a frame-pick eval item.
- **Finder library:** `refs_export.py <chapter>` copies shots, references, creatures, her frames and candidates into
  ~/Pictures/antimemetics refs/<chapter>/, because Higgsfield's web app shows images unordered.
- **Contact sheets:** four candidates per beat, each its own prompt over the same input set (holdout/_work/design/run2.py +
  make_page.py). On Holdout's first design round (2026-11-01), four seeds of one Dale prompt gave the same man four times; the
  director: "It shouldn't just be different seeds -- it should be different prompts, to get some variety." Write one shared core
  (the identity the script fixes) plus four variant lines that change the face, build, hair, wardrobe or light.
  On round 3 she noticed "the first attempt is typically pretty good": v1 was the variant written closest to the script, so the
  order was a tell, not luck. The first storyboard then used every design's v1 as a stand-in until her picks.

## Habits that came out of it

- Straight notes (literal swaps, deletes, mirrors, trims, small music tweaks she asked for) go into the next vN and get listed as
  done, with the version link. No A/B page.
- Review pages are for new takes likely to regress, and for option sets she asked for (say 5–10 versions).
- In a live session, do each note directly; use background agents only for tooling and analysis.
- Before re-shooting a line she hasn't complained about, ask. Check clips_v*.json history when she says an earlier take was better.
- A series-wide look or sound change gets built once, applied to one episode, shown as a before/after, and rolled out after her pick.
- Weigh screening notes above any metric or sweep, and keep a blooper the room laughed at unless she says otherwise.

## From the former laws section

**A re-roll for the picture is also a new PERFORMANCE: A/B its delivery
against the take it replaces before it goes in.** The kept takes have
already passed her review, so a fresh roll is, on average, worse; it regresses to
the mean. Where Have You Been (2026-10-24): 27 of 77 shots had drifted from
the YouTube cut through continuity, camera-flow and staging fixes, about 17 of
them speaking shots, and she sent back take after take ("all these rerolls that
are all worse than the originals"; i24 "sounds angry with him in a bitchy way").
Each re-roll was checked for its picture fix and its words, and never for
how the line was played. When only the picture is wrong, keep the old voice:
lift its audio onto the new picture, use `video_edit`, or mirror or crop the
old take (WHY i31 was mirrored to fix the screen direction). If a new
performance can't be avoided, show old against new on the takes page and let
her pick.

**Keep the motion she liked by extending, not re-rolling.** When a take has
the one moment the director loved but lacks the beat after it, continue that
take rather than re-roll the action, which loses the moment as often as it
adds the beat (Grey's rise through the table: two re-rolls stood up beside
it). Use Seedance 2.5's NATIVE extension: `higgsfield generate create
seedance_2_5 --mode video_extension --extension_mode forward --video
<take.mp4>` (plus `--audio` for a line). It reads the clip itself, so motion,
light and grain carry through the join, and it returns only the new seconds.
Joining a new shot to the take's LAST FRAME, used as a start image, always
shows a join: the model re-renders that frame, so colour, grain and the speed
of the motion jump. Kim's turn to the lens (trailer i01, 2026-10-24) had a
visible jump even spliced on the exact frame, and the native extension had
none. To change ONE thing in a liked take, use `--mode video_edit --video
<take>` ("keep everything, change only..."): it closed Adam's moving mouth in
the s04 walk-away and kept his walk frame for frame. It came back about 0.3 s
shorter than the input, so cut the input a little long. Both run at 720p, so
send the take at 720p.
Edit mode keeps the shot's GEOMETRY, though: asked to make 055's table match
the master (a thin strip of table made deeper, a huge one made smaller, with
the master as an image reference), it returned the original framing almost
unchanged. To change where things are in a shot, make a new angle from the
populated master and regenerate the shot.

**Retakes regress randomly.** A retake reliably fixes the flaw you noted and
then breaks something you didn't — a voice, a face, the camera, extras
wandering in. If a take is 95% there, dub it, trim it, or live with it; a
slightly awkward dub of a good take usually beats a native retake. Keep every
old take on disk in versioned output folders, so any revert is a one-line edit.

**The sweep: three kinds of note, three passes.** The director's taxonomy
(2026-10-19): (1) recurring goofs anyone can spot without context — lips,
voices, off-model faces, gaze into the lens, things moving backwards, levels;
(2) continuity, which needs the shots around it — injuries and props switching
sides, people jumping position, rooms changing; (3) staging — beats that do not
LAND (an underpowered strike, a weak "Help", a reveal that is not frightening).
Types 1–2 are crew work: review, verify, fix, cheapest fix first. Type 3 is the
director's: a separate pass whose proposals she approves before anything is
made. Briefs and pages: `antimemetics/review/sweep/` (BRIEF_T12, BRIEF_T3,
BRIEF_FIX; `build_sweep.py`). A character-sheet fix is a type-1 note against
EVERY old clip still in the cut, not just the new ones (Blood/Brain's hand
clutch survived a round in three untouched clips).

**After two failed rewordings, change what happens.** Persistent failures —
content flags, stagings the model can't hold — are almost never fixed by a
third phrasing. Restage the event, or move it off-screen.

Every fix has a price — an assembler trim is free, a dub is a third of a
credit, a regenerated frame a few credits, a retake 24–36 — but they aren't
interchangeable: the problem dictates the fix. The discipline is just to check,
before reaching for a retake, whether the note is really a trim, dub, or mix
problem in disguise, and never to promise yourself "just one more retake
round".

**When a shot fails the same way twice, inspect the START FRAME before
rewording the prompt again.** The start frame overrides the prompt, so a
defect baked into the frame (wrong prop orientation, a character missing
who has a performed line, staging that makes the scripted action
geometrically impossible, set drift like graffiti) will survive every
re-roll; the fix is a frame regen, not a third rewording (DOGNAPPED
2026-08-03: three stubborn shots, all frame-rooted). Corollary for props
models chronically fumble (phones face-out, always): restage the action so
the prop can't be wrong — speakerphone flat on the table beats any amount
of "held the natural way" prose.
