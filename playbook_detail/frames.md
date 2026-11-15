# 3. Frames and references: detail

The measurements, recipes and examples behind section 3 of [MOVIE_LESSONS.md](../MOVIE_LESSONS.md). Most of it is the playbook's full text from before the 2026-10-29 rewrite, kept word for word. When a rule is promoted into the playbook, its detail goes here.

**A shape reference beats every adjective.** Nano Banana will not stretch,
deform or emaciate a body from words — "impossibly long", "pulled taffy",
Giacometti, funhouse mirror all came back human-proportioned, and a
character ref dragged the creature back into her sweater. Passing an image
of the SHAPE as a reference (the film's own deformed silhouette frame) with
"its body has EXACTLY the proportions of the black outline in the reference
image" got it first roll (Amigara f05, 2026-09-05). The same principle
runs the other way for consistency: when one object must be the same
shape in many frames (her hole appeared as three different silhouettes),
make the approved frame an anchor and reference it everywhere, with a
sentence saying "exactly as in the reference image". Text on frames: ffmpeg
drawtext mis-measures CJK text width from macOS .ttc fonts and lands
titles off-centre — render CJK (and burned subtitles generally) through
libass (`ass=` filter, explicit PlayRes, `\pos`).

**Edits name WHICH people, never HOW MANY.** "Keep only four of them" left
seven to ten people on eight of nine canteen frames; "remove everyone at the
table except her and the two directly across from her" worked first time
(antimemetics ch 3, 2026-10-18). Removing a whole class ("remove the two
older people eating alone") is reliable; counting is not. And when a crowd
is wrong, go back to an emptier plate rather than editing a busy one down.
An edit whose reference is a near-copy of the wanted frame tends to return
the reference unchanged: drop that reference and describe the frame.

**A character sheet is an instruction to every shot.** Anything in a
recurring description gets PERFORMED in every clip that carries it: Adam's
sheet said his injured hand "shakes, and he mostly keeps it held against his
chest", so every shot clutched a hand to his chest, often the wrong one, and
the director counted "literally never a single instance where it's correct"
(Blood/Brain, 2026-10-18). Keep injuries, props and habits OUT of the sheet;
put them only in the shots that are about them. The same goes for a holster
on the reference image: it's there before he finds the gun.

**Nano Banana bakes letterbox bars into "cinematic" frames, and they
cluster.** Expect a thin (~20-25px on a 1536-tall frame) black border on
some fraction of any batch — on Amigara, 7 of 44, including all four
shots of one act. Under a locked-off hold that reads as a defect, not a
look. CROP, never regen: the bars are a border, not a composition
problem, and a retake re-rolls the whole image to fix an edge. Copy
`amigara/debar.py` and, importantly, its discriminator — only a black run
on BOTH opposite edges, each under 5% of the dimension, is letterboxing;
a ONE-SIDED dark edge is image content (a tent wall, a shoulder in
shadow) and must be left alone. And screen for it by measuring border-row
luma directly (PIL/numpy), not with `cropdetect`: cropdetect needs
several frames to emit anything on a still, and it logs at INFO level, so
the usual `-v error` silently suppresses the line you're grepping for and
the scan reports a clean sweep having tested nothing. That failure shape
generalizes — **a QC pass that finds nothing on its first run has not
been tested**; feed it one deliberately broken input before believing a
clean report (2026-08-23).

**After a frame regen, verify the generator's actual INPUT, not the file
you edited.** Projects differ in start-image convention (frames_sub/,
frames720/, raw frames/) — check the gen line's `--start-image` path and
stat-compare its mtime against your regen before rolling. Rabbit Hole
2026-08-04: 15 frame restagings silently no-opped because the batch
pulled stale frames720/ derivatives; the frame-gen script should write
its own derivatives so the two can never diverge.

A shared character descriptor (the GIRL/HER/SLATE constant every frame
reuses) must NEVER contain a facial expression, energy state, or
COSTUME STATE — "tired kind face" kept the girl exhausted in all 28 shots
including the rested finale; "warm amused smile" gave the queen one
identical smile for a whole film (both 2026-07-25); "black-and-steel
plate armor" in the Conqueror's constant meant he could never undress,
flattening a whole taming arc (2026-07-26 — fixed by moving armor to a
per-shot state that progresses: full plate → gauntlets off → shirt
sleeves → doublet → plain shirt). Constants carry permanent identity
(age, face, hair, build); each shot sets its own expression, and any
wardrobe that ARCS is per-shot state, not constant.

Face distortion is driven by the FOCAL character's face being small in
frame — crowds only matter because they tend to shrink the focal face
and split the detail budget (director's rule, refined 2026-08-10; the
I Am Peace pilots 2026-07-27 and Take the Reins small-face shots are
the evidence): a small protagonist face distorts with or without
extras around it, while the same face large in frame stays clean even
against a huge background crowd. Risk ≈ 1 ÷ protagonist-face-pixels,
worsened by face count. Fixes, in order: frame tighter (attacks the
actual cause, free); 720p for the shot (more pixels on the focal face —
a targeted rescue only, NOT a default: the 2026-08-10 480p-vs-720p
blind found no systematic content advantage for 720p, including on
crowd prompts); or make the extras faceless (helmets, visors,
backlighting) — which often serves the staging anyway.

**Every face that gets a close-up needs its own reference image in the job (2026-10-24).** We Need To Talk o64 was a multi-cut Seedance
2.0 take whose only picture input was a wide master, where O5-8's face was about 20 px. Its cut to his close-up invented a generic ginger
man. The director: "extremely bad, since the o5 looks nothing like himself."
- Pass each character's anchor (anchors/*.png) as an image ref and name it in the prompt ("the seated man is the man in image 2").
  Seedance 2.0 takes up to 9 images (counting the start image), 2.5 up to 50.
- Before review, check a face strip of each new take against the anchors.
- Why it happened: hand-typed `higgsfield` jobs skip the spec system's automatic anchors. So every hand-written job now goes through
  `gen.py --cast` (antimemetics: `hfgen.py`), which refuses a job when the cast's anchors aren't attached.

**The ROOM goes in as pictures too, and it is what keeps people in place (2026-10-25).** Ojai's takes since v12 broke continuity "90%+"
of the time. The director only cares about the PEOPLE breaks: "when they randomly teleport, or change direction, or don't face each other,
or disappear". Colour and light breaks don't bother her. Every hand-written job passed character sheets plus one start frame, usually a
frame of an older cut, and described the room in prose. Meanwhile the chapter's spec pipeline had built every frame as an edit of checked
photographs of the empty room (sub_ojai/frames/pl_*.png). Her verdict: "We shouldn't be *describing* the room. We need to pass in picture
references of the room."
- Every job names its location and attaches that location's picture set: the empty room from several angles, plus the scene's populated
  master showing where everyone is. Costume states come in as pictures too (Barsin's torn-shirt portrait), not words.
- H3 takes no references beside the start frame, so its start frame must be built from those pictures, never from an old cut's frame.
- **Continuity is the director's call, not a Claude check (2026-10-25).** Scored against her own marks (review/continuity/), my
  frame-pair checks caught about 4 of her 14 people breaks in Ojai v17, near chance. The Gemini prescreens on Where Have You Been were
  "basically all false positives". She sees a break "in like two seconds", while a text report hides it. So no continuity gating,
  and no dropping or rerolling a take on my own judgement. Put the effort into the INPUTS instead: "the fix is obviously to have better
  reference frames that we pass in to nano banana", where most breaks are born. Make every step visible on the storyboard ("how this
  was made": the input images, the prompt, the output) so she can see where a frame went wrong.
- **Every reference brings its whole state along: who is in it, where they stand, what they hold, how dirty or bloody (2026-10-28).**
  The prompt does not override it. A summit ref with Marion at the roof edge made her float; a dirty-not-bloody Red ref lost his wounds;
  vault refs with Adam in them put Adam into a shot of the empty vault; a ref holding the notebook put it back in her hands after she
  had put it away. Before attaching a ref, check that everything visible in it is true of the new shot; crop or swap out what isn't.
- **Nano Banana makes MINIMAL edits, so an edit can't reach a pose the reference frame rules out (the director's diagnosis, 2026-10-25).**
  Some examples:
  - If the bed sits two thirds of the way up the reference and the prompt asks for Red sitting on it with his face in view, the frame
    would have to extend upwards. It doesn't, so he lands "inside" or "under" the bed.
  - If the chair faces into the desk on the right and Barsin must face left, the chair has to turn. It doesn't, so he ends up sitting
    on the desk.

  So when a shot needs a different framing or arrangement from its reference, change the SET first, as its own step: reframe or extend
  the plate, or turn the chair, in an empty frame, and check it. Or ask for a NEW photograph "of the same room as image 1" instead of
  "EDIT the first image". Only then add the people.
- **For a new angle of the same moment, give Nano Banana 2.1 the PREVIOUS FRAME and one sentence (2026-10-25).** The director: "the input
  should literally just be 'the previous frame, but now from Barsin's pov, and his hands are staticky'". With s38's frame plus "The same
  moment as this image, now from the big bald man's own point of view ... Keep everyone and everything where they are. His hands are
  crawling grey static.", `nano_banana_2_1` (thinking high, about 55 s) made a real POV with everyone in place. My long room descriptions
  ("EMPTY of people, taken from LOW on the floor...") had produced floor-level views and missing people.
  - 3D Jutsu Angles, given the same input, didn't move the camera at all.
  - `nano_banana_2_shots` takes ONE image and no prompt, and returns a 3x3 sheet of nine consistent new angles of that moment: a coverage
    generator, about 3.5 min.
  - Default image model since then: `nano_banana_2_1`. gen.py uses it, and upgrades `nano_banana_2` jobs to it.
- **One master isn't enough when people move.** Keep a STATE frame per blocking state: a new populated frame each time someone moves,
  derived from the previous state plus that move. Every angle within a state derives from its state frame, and every new take starts
  from the previous shot's actual last frame.
- **Two shots of the same person back to back is a cut to remove**: make it one clip with a push-in. The director: "We *really* shouldn't
  have hard cuts like this when a single-clip zoom is more natural ... an annoying thing that keeps happening where we have two clips in a
  row of the same person and have an awkward cut for no reason" (Ojai s33/s34e/s35/s35b/s36/s36b).

## From the former laws section

**Fix heights in pixels, not in prompts.** On the Immemorial board (2026-10-22) no prompt edit ever fixed a height ratio. What worked
first time: measure both people's heights in pixels, warp the wrong one about their feet to the canon ratio, then do one clean-up edit
to repair the seams, and measure again. The same goes for chained image edits drifting in colour: re-edit from the master plate, or
colour-match back to it after each edit.
