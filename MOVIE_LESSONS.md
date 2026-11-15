# Making movies with Higgsfield

What we've learned from making about ten films with Seedance 2.0, Nano Banana
Pro, Sonilo, and ElevenLabs. This is the playbook — deliberately the only one.
The dated per-project postmortems it was distilled from (war stories,
measurements, corrections) live in PROJECT_LOG.md; new lessons start there as
a dated entry and get promoted into a section here once they generalize.

## How a film gets made

Work in this order, and go to video last.

Start with **anchors**: Nano Banana pictures on a plain grey backdrop, passed as image references to every frame and clip.
- **Several per recurring character:** a face, a three-quarter view, and a full body that shows the whole outfit down to the
  trousers and shoes. Clothes the anchors don't show get invented anew in every clip (Paul Kim's trousers changed from clip to clip).
- **A set per outfit, age, or state:** different clothes for different days, one set per era, and one per injury. Red gets a
  bloodied set for every shot after he's shot.
- **Several per main location:** the wide plate plus other angles. `nano_banana_2_shots` turns one picture into a 3x3 sheet of nine
  consistent angles of the same place.

Describe characters who appear in a single scene in their one frame.

Then build **keyframes** from the anchors: at least one per scene, and a new one each time the staging changes. A keyframe usually
starts a clip; it can also be the picture a clip arrives at. The keyframe matters more than the prompt: wardrobe, set dressing, and
any on-screen text mostly come from it, so a problem in the frame shows up in every clip shot from it.

**Establish a place with a wide shot of the location and with inserts.** Open a room the way TV does: a wide plus one to four close
details (the coat left on a chair, a monitor's trace, the lamp going red as the door seals), before or between the wide and the
dialogue. Each detail can quietly set up something that pays off later. An insert is one cheap 4 s Seedance clip from a Nano Banana
close-up made with the location plate as reference. Keep text out of inserts, or render it.

**Write each clip as a whole exchange.** A good clip runs 8–15 s and holds:
- ordered beats;
- three or four lines from two or three speakers;
- someone moving through the space;
- everyone present in the frame;
- usually no camera line at all.

Seedance does the coverage itself. It pans to whoever speaks, follows someone into a chair, pushes in, and even cuts inside the clip
with continuity intact (The Long Game: `long_game/archive/videos_v3.sh`, `a7_dibs`). One generated performance keeps everyone where
they are across its own cuts. Each separately generated single re-invents the room (who is present, where they stand, how tall they
are), and the joins between singles are where people disappear and face the wrong way.

So write a scene as a few clips:
- **Length:** 8–15 s each. 15 s is Seedance 2.0's cap. 2.5 goes to 30 s, but costs about 1.5x and lost our blind tests.
- **Content:** a whole exchange per clip, with everyone who is there in the frame, and one `--audio` reference per speaker (the
  multi-speaker recipe under Voices).
- **Joins:** cut between clips on a natural beat, such as a walk or a turn, with screen positions identical across the cut.
- **Singles and close-ups:** use them deliberately, for emotion or a point of view.

The director's formula "one start frame, one action, one line" means one ACTION per clip, so the model has something to animate.
A clip can hold several lines.

**Restage into exchange clips when a scene's geography is broken, and keep scenes that already work.** In the 2026-10-21 pilots
(details in PROJECT_LOG), two Seedance clips beat Immemorial's four singles, while three clips lost to Tombstone's working barbecue
singles. To make a pilot work:
- **Character refs on a plain grey backdrop.** A set in a ref comes into the shot: a Marion ref at a brick grill put a second grill,
  and a second Marion, into the barbecue. Audio refs alone held the start frame exactly; refs with a set, or extra refs, can make
  Seedance re-compose it (one example each way, so keep watching it).
- **A silent person** needs "she does not speak; her mouth stays closed" in the prompt, and a face big enough in frame to hold.
- **Start each clip from its own frame.** Two consecutive clips from the same frame make a jump cut. Name the scene's one move in
  each clip so Seedance has something to animate.
- **Transcribe every take both ways and check WHO says each line.** Seedance drops one-word lines and adds extra words in the wrong
  voice.
- **Budget about twice the clip length,** so there's room for a retake.
- **Frame-strip a pilot before reporting it.** The coordinator looks at every agent's pilot before it reaches the director.

**Make the audience live the effect.** If a story has a perception effect, such as forgetting at a line or not seeing something,
stage it so the viewer has only the information the character has. Skip what happened past the line, the way
the forgetter does, and let the evidence (her own handwriting, the light changing, someone else's face) tell them later. The
director's model is Severance: Helly walks out of the exit and straight back in through it, "extremely disorienting and trippy",
and the viewer works it out only an episode later. Let the evidence do the explaining ("the force field thing only works if we
perceive the same thing!!", antimemetics Immemorial, 2026-10-21).

**Cast the voices before you shoot anything.** Cast from the ElevenLabs
**Voice Library** (professional clones of real people, `GET
/v1/shared-voices`), not from voice design: prompting for a new voice draws
from about six attractor speakers whatever the brief says (Voices section
below), so a designed cast is the same rep company in every film. The ~20
premades are the podcaster-generic ones; the library is hundreds deep per
gender/age/accent. `antimemetics/make_library_auditions.py` is the machinery
(search → screen previews by register → four candidates spread across the
band → add/TTS/remove so no slots are held → level to -18 LUFS);
`unsong/make_library_voices.py` reuses it and adds no-actor-twice plus
exclusion of voices already cast in other films. Keep design for the voices
the library doesn't stock — creatures, acoustically extreme registers.
Audition on an HTML page that shows the character's face next to the audio
players, and let the director pick; one "base" read per candidate is enough —
calm/drama delivery variants never changed a casting decision. Then TTS the
entire script. Retrofitting voices with dubs after the clips existed was the
single biggest time sink of the first film.

With frames and voices in hand, cut an **animatic**: every start frame held for
its exact cut window, the TTS dialogue laid over the top, scratch music and
ambience underneath. It costs essentially nothing — a TTS line is ~0.3 credits
against ~24 for the clip it previews — and builds in about two minutes, which
means script, pacing, and casting problems — the things directors actually
give notes on, round after round — get fixed while every shot is still free to
change. Build it from the same shot table the assembler uses, so the animatic
and the final cut can never drift apart. Two technical notes: hold each still
from its own in-point to the *next* shot's in-point, because a concat list has
no timeline and any gap silently collapses; and if you want a Ken Burns
push-in, use the `perspective` filter rather than `zoompan` — zoompan rounds
its crop origin to whole pixels and visibly quivers at slow speeds, while
perspective takes fractional corners and moves smoothly. Getting this right
was fiddly; copy `kenburns_vf()` from `tools/templates/make_animatic.py`
instead of rederiving it. Shots that are about stillness should just be locked
off. TTS narration reads slow to directors who like sped-up audiobooks: a
global `atempo` of 1.10–1.15 on the VO at assembly tightens the whole cut for
free — but divide the shot-hold arithmetic by the same tempo, or every shot
keeps its old length and the speedup becomes per-shot dead air (2026-07-27).
Above ~1.3x, `atempo` WARBLES; `rubberband=tempo=` (in our ffmpeg) is clean
to 1.5x, and past 1.5x re-TTS with a faster read instead — even rubberband
shows sibilant phasing at 1.75x. Speed the narrator only (per-speaker
atempo at TTS time), not the characters' deliberate reads. And budget script
length BEFORE recording: narration runs ~13 characters/second at our
voices' pace including line padding, so a 10-minute film wants roughly an
8k-character script — flag overruns to the director with cut candidates
rather than silently pre-trimming.

Only then generate **clips** with Seedance, giving each shot its start frame,
its anchors, and its voice references. **Pilot before you batch: generate
about five representative clips and have the DIRECTOR review them before
launching the rest of the film.** Endemic problems — weirdly slow "dreamy"
motion, a character who is never actually the character, spontaneous
narrator/TTS voices, style lapses — infect every clip identically, so five
clips catch them for a few dozen credits while a full batch bakes them into
2,000. Pick pilots that exercise the risks: one action shot, one dialogue
or multi-character shot, one effects shot. (Evidence: the Mewtwo film
shipped a whole batch where Mewtwo was always some other monster pasted
into shots, everything was near-still, and default TTS narrated over it;
the 2026-07 overnight batch baked gentle-motion prompt language into eight
films at once.) An objective backstop for the stillness failure:
`tools/motion_score.py` scores clips by inter-frame difference — anything
under ~1.5 is a still with encoder noise; check pilots before and spot-check
batches after. Interpret the threshold per shot INTENT, not per film: on a
narration-driven film a median of 0.5 is healthy (locked-off compositions
under VO are supposed to sit still) — score the ACTION subset against
expectations instead of panicking at the median (2026-07-28). Use **fast mode at 720p and below** — a
20-pair blind test settled this (Dawn picked fast in 13 of 18 decisive pairs,
including close-up faces, where the worst identity glitches were actually std
takes; the earlier "fast is unusable" verdict traced back to bad prompting,
not the mode). One roll per shot by default — per-take seed luck matters more
than mode, so re-roll individual shots that fail QC rather than paying double
up front. Std is still required for any shot with an `--audio` reference (fast+audio
jobs fail server-side with a bare "failed" status — even a single ref) and
for output above 720p. Either mode takes about three to five minutes per clip;
if clips are taking half an hour, you're not slow, you're contended — another
project is eating the workspace's eight-job cap.

Music and ambience are **assembler layers, never baked into clips**. The
assembler itself is a small Python script that builds one ffmpeg filtergraph
from a list of cuts — each entry names a clip, its trim, and optional mute and
music marks — and a full re-encode takes about ten minutes. Trims are creative
tools, not just cleanup: mid-clip splices for cutaways, tightening stilted
dialogue by cutting middle sentences, even repeating an identical two-second
beat as a running gag (repetition reads as deliberate comedy and costs
nothing). Find safe cut points with silencedetect
(`-af silencedetect=n=-32dB:d=0.35`) and cut in silences, never mid-word; bake
act transitions into the outgoing clip and hard-cut to the next act's opener.

Review happens against two artifacts: the preview mp4 and a generated
storyboard.html showing every shot in order with its playable clip, dialogue,
and prompt. Interpret the director's notes against the *clip*, not memory —
ffmpeg xstack contact sheets are the fastest way to spot-check gags and
continuity before the director sees them. (Any ffmpeg inside a shell
`while read` loop needs `-nostdin`, or it silently eats the next stdin
line's leading digits and extracts the wrong times — 249.3 becomes 49.3
with no error.) The recurring note categories to
pre-empt: wardrobe anachronisms, duplicate background characters, inconsistent
voices, spontaneous camera moves, on-screen text garble, and sets that read
the wrong decade. Each note gets the cheapest fix that addresses it, and the
version number gets bumped — never overwrite a preview the director might
still be watching. On tone: in dialogue comedy, play it dry — no score under
jokes — and earn sincerity by concentrating it in one stretch of the film
rather than sprinkling it throughout. In narrated, dialogue-free comedy the
rule inverts: the narrator must be the straight man — sincere documentary
register, complete sentences, no quips, every line transplantable into a real
documentary — over a continuous sincere score, with the joke living in the
picture (~one per clip). The comedy is the gap between the narrator's
commitment and what's on screen; a quipping narrator over silence kills it
(Planet Spaniel vs. the WWW slate v1, 2026-08-26). Where the format is a
contest, the outcome must stay genuinely uncertain until the final beat —
never telegraph the twist in a setup line; the audience's own prediction is
half the entertainment.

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

## The laws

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

**No AI pre-screen of cuts (rewritten 2026-10-25).** This used to say every cut gets a Gemini watch-through (`gemini_watch.py`), plus a
blind Claude reviewer, before the director sees it. In practice:
- The Gemini prescreens on Where Have You Been were "basically all false positives". Only 17 of 75 findings were about people at all.
- Several of the findings drove rerolls that she later reverted.
- My own people-continuity check caught about 4 of her 14 breaks in Ojai v17.

Her verdicts: "it's very unclear to me that we've ever gotten value from gemini" and "I haven't seen any evidence that you're better than
chance at catching these errors".

So: no prescreen gate, no Gemini sweeps, and no changes driven by a model's review. She watches. Ears are another matter: whether a
line is audible, or levels are right, can still be measured (loudness, Whisper transcripts).

**Check positions as a sequence, against a floor plan.** Reviewing one frame at a time misses the errors the director minds most:
people swapping seats, facing or aiming the wrong way, vanishing between cuts, changing height, and one set piece in two designs
(an antimemetics board had two different obelisks).

*The cause.* Frames edited one by one from an empty plate, each adding only its own speaker. Each edit places that person afresh.
Checking frames in order catches the damage but never stopped it. The fix is in how coverage is made.

**Stage every dialogue scene from one populated master (2026-10-23).** The director: "1. An establishing shot showing where the
frick everyone is. 2. then having different angles that respect the master shot."
1. **Draw the plan, then make the establishing master.** The plan is one top-down drawing per set, naming each person's spot and the
   line. The master is one wide still with EVERYONE on their marks, facing whom they face. Dress anything between the speakers out
   of the sightline (a monitor and a lamp blocked every over-the-shoulder shot of the Grey debrief): "cheating" props between setups
   is normal film practice.
2. **Derive every angle from that master, in one generation.**
   - **The coverage take (best).** One Seedance 2.0 generation from the master, 720p, 15 s, prompted as explicit cuts: the wide; over
     HIS shoulder onto HER; over HER shoulder onto HIM; her close-up; his close-up. Both stay where they are and look at each other.
     In both test scenes every cut held its side, the gaze and the faces, at a sharp native 720p (review/spatial_study/orbit_scenes/).
     It is what The Long Game got by accident.
   - **The orbit (fallback).** A camera arc around the master. It holds the people, but crosses the line and invents unseen walls
     more often. Seedance 2.5 crossed less than 2.0 in these tests.
3. **Use the frames as they are.** Pull stills from that one take as the start frames for each setup's dialogue clips. A plain
   upscale is fine. A sharpen pass with an identity reference is acceptable. Never put a written room plan into a re-render (it
   rebuilds the room and moves people), and never build an angle by "adding" a person to another shot's plate.
4. **Give every listener a reaction.** In the prompt, the one not speaking keeps their mouth closed, has one small reaction or idle
   action, and keeps their eyes on the speaker. Never write "nobody moves". This comes from the open-source seedance-2.0 skills repo
   (antimemetics/review/skills_repo/PROPOSALS.md, P5); the director: "fantastic to give the listeners a reaction!" It is a different
   failure from a speaker with NO ONE there (the barbecue Marion laughing at the grill with nobody present), which the populated
   master prevents.

What failed, in brief:
- empty-plate "add one person" edits;
- composites onto kept close-ups (nobody looked at anybody);
- gaze-only edits (unreliable);
- the Atlabs recipe on nano_banana_2: the master as the only reference, a fresh generation per angle. Sides held, but the camera
  barely moved and people shrank or duplicated, 4 of 12 usable;
- Higgsfield's nano_banana_2_shots: 9 angles for 4 credits, correct geometry, but faces drift and it invents action.

**Then check the frames, the same way as before:**
1. **Before any frame,** draw one top-down plan per set. It names each person's spot and shows which way each camera setup looks,
   and it comes from the source text where the source gives one. It goes in the scene's bible.
2. **Check a scene's frames IN ORDER on one sheet,** with the cast portraits and the set master beside them. Check:
   - who is present;
   - which side of frame each person must fall on for that camera axis;
   - whom each person faces or aims at;
   - heights against canon;
   - each object's size and design against its first appearance;
   - screen direction across cuts.
3. **Run the same check on the finished cut,** with the first and last frame of every shot.

Tools: `antimemetics/continuity_strips.py` and `continuity_check.py` for cuts, and `antimemetics/review/sweep/BRIEF_BOARDCHECK.md`
for storyboards.

How well it works (2026-10-21):
- **Coverage:** checked blind against the director's own notes, it caught about half to two thirds of them.
- **Strong on:** who is present, which side people are on, characters on-model, reused footage.
- **Weak on:** gaze and aim, creature and hair design, how a body lies.

So it filters out the bloopers before she looks. It does not replace her eye.

**Fix heights in pixels, not in prompts.** On the Immemorial board (2026-10-22) no prompt edit ever fixed a height ratio. What worked
first time: measure both people's heights in pixels, warp the wrong one about their feet to the canon ratio, then do one clean-up edit
to repair the seams, and measure again. The same goes for chained image edits drifting in colour: re-edit from the master plate, or
colour-match back to it after each edit.

**On a polished cut, restaging people is where regressions live (2026-10-22).** The first changes-only review (review/changes/: NEW against
BEFORE, keep/revert per change) came out 52 keeps to 23 reverts across 11 chapters.

Almost every revert was a REGENERATED SHOT OF TWO OR MORE PEOPLE SHARING SPACE:
- a face-off restaged;
- people composited into kept takes;
- a reveal "on the wrong side";
- an exit with "the height differential, the floating axe, how they go in *opposite* directions";
- a man who "teleport[ed] and start[ed] talking to the camera".

Each regeneration re-decides every position, height and facing. Pasting a person into a kept take was worst.

The keeps were low-risk edits: deletions, trims, re-read lines, grade and sound fixes, single-person close-ups, and shots chained from the
previous shot's last frame. Colourless Green, mostly one character alone, briefed as a polish pass with a protected list, was a straight
upgrade.

So: do low-risk edits directly. Treat any note that needs people restaged as a storyboard question first, and settle the stills before
spending video. Ship every round as a diff she can keep or revert.

**Know when polishing has turned into blooper-chasing (2026-10-22).** The director: "Often there's an iteration stage where something is quite
polished, and then most of what's left to nitpick is these ai bloopers or whatever, and then there end up being regressions as often as
not." At that stage, stop regenerating. Fix bloopers only with edits that can't regress: a trim, a crop, a cut-away, a re-read line. Spend
the rest of the effort on emotional beats and delivery.

Some continuity is table stakes and must be designed in up front. A landmark that changes size (Immemorial's obelisk, sometimes "like two
feet wide") breaks the scene. Design such sets so continuity is easy:
- one locked plate for the landmark, reused behind every setup;
- few camera axes;
- for a crowd, a geometry that needs no reverse angles.

Wild Light's big oval table with a dozen people forced reverse after reverse, and every one re-rolled the seating. A one-sided table
facing camera (the Last Supper layout), a single axis, or singles against a plain wall would have held.

**After two failed rewordings, change what happens.** Persistent failures —
content flags, stagings the model can't hold — are almost never fixed by a
third phrasing. Restage the event, or move it off-screen.

Every fix has a price — an assembler trim is free, a dub is a third of a
credit, a regenerated frame a few credits, a retake 24–36 — but they aren't
interchangeable: the problem dictates the fix. The discipline is just to check,
before reaching for a retake, whether the note is really a trim, dub, or mix
problem in disguise, and never to promise yourself "just one more retake
round".

## Writing clip prompts

A good clip prompt is the action in ordered beats, dialogue written verbatim in
quotes, and three lock blocks that ride along on every prompt in the scene:

The **wardrobe lock** describes everyone in the shot head to toe, plus the set,
restated word for word in every prompt of the scene — not just the first. Keep
a face-only variant too, because a lock ending in "wearing an orange cardigan"
quietly wins the argument against "in a wedding dress" later in the sentence.

The **voice lock** pins accent and delivery in words ("measured, dry British —
never American, never theatrical") on top of the `--audio` reference, and
always includes "there is no narrator and no voiceover; only characters visible
on screen speak, lips moving" — otherwise clips occasionally grow spontaneous
narration. (Narration can still exist in the film — sparse, and mixed in at
assembly on the global timeline so lines bridge cuts — it just must never be
requested from Seedance.)

The **negative block** covers the usual suspects: photorealistic, natural
motion, no slow motion, no text or captions, characters keep exactly the
reference faces and clothes, each character appears exactly once. For dialogue
scenes, add that the location is otherwise completely empty — crowd creep is
real, extra onlookers materialize in regenerated scenes, and cleaning them out
of the start frame isn't enough; the ban has to be in the video prompt.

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

**Never write "slow", "slowly", "gently" or "subtle" ANYWHERE in a clip
prompt — not negated ("no slow motion"), not camera-scoped ("only the
camera moves slowly").** The model reads tokens, not grammar; any slowness
word drags the whole scene into dreamy slow motion. Measured A/B/C on one
shot (2026-07-23): current-language control 4.7 → slow-tokens-stripped 7.5
→ active fast verbs 14.0 on the inter-frame motion meter. Speed comes from
active verbs ("sprints", "bursts", "actions complete quickly"), never from
prohibitions. Camera speed is best left unnamed. Relatedly, don't paint an
action's climax into the START FRAME (frozen splinters stay frozen) —
frames show the moment before; the clip performs the event. And give any
on-screen transformation an explicit DIRECTION and irreversibility clause:
"turning to glass" alone can play backwards (the amber drained OFF the
fingertips, 2026-07-25); "begins at the fingertips, advances in one
direction only toward the wrist; once turned it STAYS glass" played
forward first try. A style line's ambient palette also bleeds into
wardrobe ("muted grey world" → tattered grey dresses on the glowing
characters) — lock important costumes explicitly, in the frame prompt
("in perfect condition, nothing torn or tattered") and the clip prompt
("her dress stays clean and intact"). The same law covers FACES: restate
each recurring character's full description in every frame prompt that
shows them — a frame that says only "the two boys" hands the image model
a free casting call, and it will paint same-age twins where the script
has a nine-year-old and his teenage brother (TK b02: the off-model
brother survived the frame, the clip, and assembly, because the clip
faithfully follows the frame it's given).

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

Accidental lip-sync, the free kind: clips are prompted "no lips move" and
run mute under the track — but when a shot's staging IS speech (a rant, a
shout), the model animates the mouth anyway, and an angry-cadence mouth
can land startlingly close to the lyric (Steve's parking-lot rant,
2026-07-26). For sung lines that are diegetic speech, stage the mouth's
emotional tempo instead of fighting it; true lip-sync via --audio refs
still isn't worth it on visible mouths (dubbing law above).

A line over a WIDE (no readable mouth) never matches the lip-synced lines
around it: TTS there reads "too perky", and viewers blame the mouths not
moving. Keep the wide and dub a performance into it: shoot a throwaway
close lip-synced take of the same line, convert it like any speech clip,
and lay its speech over the wide (antimemetics ep_animatic: clips.json
"speech_src"); slow the wide a few percent if the line runs long
(2026-10-15). The same goes for a line over an INSERT (hands, a cutaway)
or a character off-screen: the director hears it as "his voice changes"
(2026-10-17). A dubbed shot runs its picture clip's length, so if the dub
is longer, join the insert and the cutaway into one picture clip first. A lip-synced
line that will be voice-CONVERTED must be voiced, never a true whisper:
conversion turns breath into gibberish ("What have we done?" came back as
"or give rest to it"; "is Marion supposed to be speaking in tongues?",
2026-10-17). Voicing it isn't always enough: the re-shot, fully voiced
take still came back "Why are you free, Don?" (very short lines seem to
fail too). ALWAYS transcribe the converted file, not just the raw take;
when it mangles, play the clip muted and lay the character's TTS over it,
timed to the lips (four words hold sync). antimemetics/audit_whispers.py
checks a film's converted whispers. MiniMax H3 notes: shoot 5 s minimum (4 s jobs fail), and a
scripted pause gets filled with invented lines in the speaker's voice, so
always cut the take to the scripted words. Text on screens: never let a
video model corrupt or animate legible text (it comes back non-English);
shoot or generate the screen BLANK and composite the real page on to it.

Beyond the locks: describe behavior rather than emotion ("both are laughing",
not "cheerfully") because mood words lose to the model's default stern face —
and a stated expression sets only the START state: faces decay to neutral
over ~4 seconds ("her face falls"). To hold one, add a DURATION clause
("keeps the grin from first frame to last, never fades, never goes blank") —
fixed two chronic face-fall shots first try (2026-08-05);
give any directional composition an explicit axis ("oldest on the left").
**Camera language: a moving camera is the default, and stillness is a choice.**

*How we got here (2026-10-21).* From the repo's first commit, this playbook said to write "locked-off static camera" unless you
wanted the model's drifty push-in. Later projects turned that into boilerplate on nearly every prompt: 86 of Rabbit Hole's 116
prompts carry it, and antimemetics' `shoot.shoot()` adds "The camera does not move." by default. The director's verdict was that
the films stopped flowing ("I do kind of feel like I've been screwing myself here"). Share of running time with a still camera:

| Film | Still |
|---|---|
| The Long Game | 14% |
| DOGNAPPED | 34% |
| Eye of Argon | 44% |
| Planet Spaniel | 50% |
| Rabbit Hole | 63% |
| antimemetics | 68% |

*What a real crew does.* It moves the camera for a reason:
- follows a walker, or leads a runner;
- pans to whoever starts speaking or enters;
- pans along a pointing arm or a look to what it lands on. The Long Game's best-remembered move was prompted as "the camera pans
  IN THE SAME DIRECTION as his pointing arm, following his point until ... comes into view";
- pushes in on a face as its owner realises something;
- cranes or pulls back to reveal a place.

The director on DOGNAPPED's pushes toward whoever speaks: they "give a good combo of 'I can see what's going on/where people are
in relation to each other' and 'I can see people's faces and emotions'".

*Rules for moves:*
- **A push-in must track a character.** It either closes on a face or follows a mover. A generic zoom is never enough: a pilot
  that bolted "push in to his face" onto single-person shots read as "too many zooms" and lost to the still version (antimemetics
  Fresh Hell, 2026-10-21). Movement comes from STAGING several people in a shared space. A move can't be added to a shot list built
  of singles. **The push builds INTO the line and lands on the face as the line lands.** Never start one after the line. Digital
  pushes added to liked takes on 10-21 played the line and then zoomed ("the zoom happens for no reason"; "the reverse of what we
  want"), and the director caught several at the 10-22 screening.
- **Name at most the one move a scene needs.** Most of The Long Game's movement was unprompted: a multi-beat exchange with no
  camera line lets Seedance choose.
- **Hold still deliberately:** for a held joke beat, a shock, or a text insert. To do it, write "the camera does not move". NEVER
  write "locked-off static camera": "static" is a stillness token like "slow" and drags the whole SCENE static. Measured A/B
  2026-07-31: the same prompt with the phrase scored 0.88 on the motion meter, and 4.02 without it. The meter under-reads small
  movers, so check "frozen" clips by eye.

To
repeat a signature gesture exactly, pass a previous clip with `--video` as a
motion reference. On-screen text always comes from the frame ("the text stays
exactly as in the start image") — asking Seedance to invent legible text gets
garble. Text an audience must READ is rendered, full-frame, as the screen
itself (antimemetics `sub_colourlessgreen/render_entry.py`,
`sub_055/render_file_v6.py`) — never pasted over a photographed monitor,
where the block overruns the bezel and the set dates the film. Never use a real song's lyrics — copyright aside, the model can't
render them; invent a title and hook instead. If a shot comes back off-model,
check whether that character's anchor was actually passed before blaming the
model; and don't include a character's lock text in shots they aren't in, or
the model will summon them.

Summoning generalizes beyond locks — any people-word or genre-word anywhere
in the prompt can cast: "real child actors" in a STYLE line summoned a
boy+girl pair into five must-be-empty shots, "wildlife documentary" style
words rendered a fake broadcaster watermark, and "seated at the head of a
long table" grew four henchmen into a character PORTRAIT (2026-07-25/27/29).
Empty locations and solo portraits need "completely alone — no other people
anywhere in frame" explicitly, and style lines for empty shots need their
people-words stripped. Related failure families, each with a proven fix:
**celebrity drift** — a "distinguished villain" brief cast a literal
recognizable actor, which rides the anchor into every frame and courts the
likeness filter; describe constant DISTINGUISHING features instead of vibes
("crooked once-broken nose, sandy-ginger hair"). **Prop-ification** — nouns
describing the artifact become physical props: "painting" renders as a
framed gallery painting on a wall, "a plain black closing card" as a card
lying on a table, "unsigned" as a painted signature reading "Unsigned"; the
fix is full-bleed wording ("filling the entire frame edge to edge, no
frame, no mat, no table"). British English is a prop hazard of its own:
"torch" rendered a BURNING BRAND in three night frames of a modern film
(a planted flaming stake, a hand-held firebrand) — write "flashlight",
and for stubborn cases add "electric, no fire, no flame anywhere"
(2026-08-24; it happened AGAIN in antimemetics Blood/Brain 2026-10-20, so
grep every prompt for "torch" before a batch). The same goes for
right-hand-drive cars: say "American car, steering wheel on the left". **Tiny faces** — anchor refs SCRAMBLE faces
below roughly portrait scale (a ~100px figure came back face-painted twice);
for small figures drop the ref and describe the face in words. And geometry
needs stating inversion-proof: the model flipped "bursting inward" to
outward until the prompt gave the camera's room, the subject's side, and
the travel direction three different ways; "two tiny riders" became
hobbit-sized people until "ADULT women, small only because they are far
away"; pursuit shots want depth staging (pursuers twenty paces back,
charging TOWARD camera), not adjacency. **A face ref carries its AGE
along with its identity**: "the same woman as the reference image but
aged 30", reffed from her age-49 anchor, came back ~40, and the man's
came back still ~50 (Antimemetics 2026-09-18). Era variants need the
youth written physically and low-balled — "as she looked TWENTY YEARS
EARLIER, 28: smooth unlined skin, fuller cheeks, no crow's feet, no grey
at all" — and era-wrong props negated by name (the young husband-to-be
inherited the wedding ring until "bare hands, no rings").

## Voices, dubbing, and QC

Voice samples live in `anchors/voice/`, one per character *per register* — a
character who sounds different inside the game, or at another age, needs a
sample per context, because a reference sliced from the wrong context shifts
the whole scene's accent. Screen every sample with pitch_check.py before
trusting it; a bad reference faithfully reproduces the bad voice.

Designing voices, every adjective in the prompt is taken **literally** —
"slightly breathless" produced an airy sing-song lilt, and "teenage boy +
playful" skewed childlike. Affect words set the voice's **permanent resting
state**, not a mode it can visit: "shouts key words with bravado" was shouty
in every line including the quiet ones, and "compassion worn down to weary
calm" was rundown everywhere (both 2026-07-27). Brief the RESTING state
("laid-back, casual") and let emphasis come from the script's own
capitalization and punctuation. Differentiate same-demographic characters by pitch
and tempo ("light quick tenor, faster than his friends"), not by adjectives,
or they converge. Always append "clean close-mic studio recording" or previews
come back lo-fi, and audition all three previews a prompt returns, not just
the first. Age words plus pitch words can trip the safety filter (it reads as
child-voice creation); age-neutral wording ("young man with a light tenor")
passes. Write the audition line naturally — a scripted ellipsis gets heard as
the *voice* hesitating and costs a good candidate the part. Pre-screen with
pitch stats but expect surprises: fictional-age logic beats timbre logic (a
147 Hz "villain" voice won a ten-year-old character over every deep
candidate).

**Voice design draws from a tiny attractor pool, and the PREVIEW SLOT —
not the brief — largely decides the speaker.** Measured 2026-08-24 with
speaker embeddings over 198 previews / 66 briefs / 14 projects: same-slot
previews across *different* briefs average 0.75 cosine similarity vs 0.64
for different slots, and six attractor voices (one per slot per sex)
account for ~120 of 198 previews — slot-1 male is the same "retro
newscaster" in every project (the director heard it before the embeddings
confirmed it), and rewriting the brief against the archetype did not
dislodge him from slot 1. Consequences: (a) casting two roles from the
same slot of different briefs — even across FILMS — casts the same actor;
check adopted voices against the dupes report
(`amigara/accent_study/voice_dupes_report.txt`) before assuming variety.
(b) Re-rolling briefs for a fresh voice and always auditioning the same
slot is a treadmill; the genuinely distinct voices are the previews that
fall OUTSIDE the attractor clusters (~36 of 198 — the report lists them),
so screen for escapes rather than better briefs. (c) Accent wording
changes the accent but not the speaker (a "strong Japanese accent"
re-brief returned the same voice at 0.98 similarity, accented). For a
voice that must not sound like the rep company: start from a rare-cluster
preview, or leave design altogether (Higgsfield carries Inworld — real
native-language presets — plus Qwen TTS with a per-snippet instruction
field, and seed_audio voice cloning). **What decides attractor vs
escape is REGISTER, not adjectives**: the attractors occupy the modal
pitch bands (males ~100-140 Hz: 23% escape; females ~200-260 Hz: 16%),
while previews under 100 Hz escape at 48% and the 140-200 Hz
no-man's-land at 42%. All 23 briefs whose whole trio landed in
attractors were ordinary young-adult leads; the 3 briefs whose whole
trio ESCAPED asked for register-timbre combinations the pool doesn't
stock (a true bass "velvet" narrator, a gravelly HIGH creature voice, a
dry aged voice). So: protagonist-shaped briefs will be the rep company
almost regardless of wording — cast leads from rare-cluster previews or
non-design sources if that matters — and character voices escape by
briefing an acoustically extreme or contradictory combination (very
deep, tenor/contralto middle, gravelly-high, reedy-nasal, booming),
not by adding more personality adjectives.

Multi-speaker shots: pass one `--audio` ref per speaker (Seedance accepts up
to 3) and assign them in the prompt by order — "his voice matching the FIRST
audio reference … the SECOND audio reference". Verified 2026-07-29 on a
three-speaker shot: distinct voices, correct assignment, accurate lip sync,
first take (see PROJECT_LOG). With a single ref, that one voice gets applied
to every speaker, so either use the per-speaker form or concatenate the TTS
lines into one mp3 and say "the first line is spoken by X, the second by Y".
Going reference-less to "fix it in the dub" is the worst option — dub-era
clips read visibly worse and directors flag them instantly.

**Seedance or MiniMax H3 for dialogue: route by staging, not by habit.**

| | MiniMax H3 | Seedance |
|---|---|---|
| Cost | about 2 credits/s | about 4.5 credits/s (std, which audio refs need) |
| Resolution | 2K | 720p |
| Cast voices | can't take one beside a start frame: it invents a voice, converted afterwards by speech-to-speech | yes, one `--audio` ref per speaker |
| Several speakers in a moving shared shot | no | yes |

H3's single-person acting is more lifelike: that was the director's call on a September 2026 talking-head test ("much better and
more lifelike"). antimemetics `clip_speech.py` does H3's voice conversion.

The test that chose H3 for "dialogue" compared one person talking per shot. Using H3 for ALL dialogue then made every line a
single, and that is half of how antimemetics became choppy and static.

So:
- Seedance, with per-speaker refs, for exchanges where people share the space.
- H3 for close single-person performance, and for shots Seedance's filter refuses (and the reverse: H3 refuses some faces and
  words).

**The blinded rematch** (2026-10-21, `antimemetics/review/blind_models/`, the September takes with sides shuffled) confirmed this
routing.
- **Single takes: H3 won 9 to 3, with 1 tie,** even though H3 spoke in its own invented voices while Seedance had the cast voices.
- **Seedance won exactly the ensemble material:**
  - the 15 s continuous take with three questions in a row;
  - the multi-person wide;
  - the beat with a physical action (she "actually turns the lighter on");
  - the restaged Immemorial scene.
- **Seedance's typical misses:** a cast voice that came out "really weird", a missing prop (the gun), and a mangled word ("o5").
- **H3's typical miss:** the wrong character speaking for the first two seconds.

So keep H3 for close performance, and use Seedance where people share the frame or the take runs continuously.

**The coverage-take restaging is the endorsed dialogue method (2026-10-24).** Lake v16 a15–a19r was built in four steps:
1. a populated master (Nano Banana);
2. ONE Seedance 2.0 std coverage take from it, 15 s, five prompted cuts, silent, so every angle comes from one generation and respects one
   set;
3. its frames upscaled as the start stills;
4. an H3 take per line from those stills, converted to the cast voices.

The director, rewatching: "sooooooooooooo good, oh my god." Seedance supplies the geography; H3 supplies the acting and, through
conversion, the cast voices she is attached to (see the blind test above). The recipe is in sub_lake/spec.py # V16 and shoot_v16.py.

**Two speech-to-speech and edit-mode traps (2026-10-24, Lake v18).**
- ElevenLabs voice conversion can turn the breaths and water noise BETWEEN words into a steady ~600 Hz moan. The director heard it as
  "the weird dog crying in the background" (a37). It wasn't in the raw take or the effects. Fix: convert only the words and keep the take's
  own breaths between them. The same thing can make converted dialogue sound hissy (LFD v01m).
- A Seedance 2.5 video_edit can DRIFT rather than lag by a fixed amount: a12 came back 321 frames for 328, up to 7 frames ahead. Re-time
  it frame by frame against the original (sub_lake/_work/v18/resync_a12.py), not with one head pad.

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

**Don't voice-convert Seedance takes by default (2026-10-24).** In the cuts, 518 of 564 lip-synced lines went through speech-to-speech,
and about 25 of them were Seedance takes that didn't need it. Grey c08, a Seedance 2.5 take with cast-voice refs, played in its own voice,
was "waaay better without the dubbing. It's very intense!!" A labelled A/B of 13 Seedance lines, dubbed against own voice
(review/dub_ab/), gave her verdict: "native is dramatically better for emotional takes, and actually worse on average for more neutral
takes." The native misses were pitch: Marion and Clay came out too low.
- Shouting, grief and panic: Seedance's own voice.
- Neutral exposition: either keep the conversion or check the native pitch against the cast voice.
- Check for our own processing first: the "pitched very low" Colourless Green e12 had been pitched down 3 semitones by us (render_v13).
- **The fresh blind test (2026-10-24, review/h2h_seedance_h3/).** 17 random single-speaker lines plus one fixed extra, regenerated
  fresh, one unpicked take per side. H3 + conversion against Seedance 2.0 with a cast-voice audio ref. The director: "looks like h3 is
  better." Her caveat, which matters: "Some of the wins for h3 were just that I'm attached to the voices now." "What? Describe the
  rider." and "Where is it? Is it in you?" were "arguably better for seedance, but the voices are a different gentler voice."
  Seedance's audio ref does NOT reproduce the cast timbre closely enough for a cast the audience already knows.
  - The open question is Seedance's performance converted to the cast voice, for lines that aren't emotional peaks.
  - A happy accident: H3 asked for Eli's breakdown with no delivery note made sob-gibberish, and its crash-zoom to her eyes, converted
    to her voice, "works if she's being like mind infested by 3125."

An audio ref pins timbre and identity but NOT accent. Seedance's house prior
for cocky or dramatic delivery is British, and it will happily drift there
over an American reference; two re-rolls of one three-speaker shot each came
back with a *different* speaker gone British. Every dialogue prompt needs
explicit accent language per speaker ("relaxed dry modern AMERICAN accent —
never British"), on top of the refs. Splicing across takes is tempting when
one voice keeps failing, but know its real boundary: cutting WITHIN a take
(excising a mid-take pause, interleaving a flash-cut) works great, and
splicing works when the clip has natural internal cuts to hide the seams —
but Frankensteining different GENERATIONS of one continuous scene mostly
reads as broken, because takes drift in set, light, and blocking (one
attempt cut to a reaction addressed to an empty chair; the chained-frame
retry locked the characters but invented a whole different arcade behind
them). When a continuous multi-speaker shot fails on one voice, the better
odds are another full roll with the accent locks tightened — per-take seed
luck is real, and roll three of ours came back clean.

Dubbing a DIFFERENT performance only works when the lips aren't visible:
off-screen lines, telepathy, recordings, mouthless creatures. On a visible
mouth, a dub read as off-sync even with timing preserved (The Long Game),
so on-camera dialogue is better re-rendered with the right voice reference.
The exception is converting the clip's OWN speech to the cast timbre
(antimemetics H3 + `clip_speech.py`), where the mouth was animated to that
exact audio: the director accepted it ("worked much better than I was
expecting"), but QC sync by eye and transcribe the converted file. For surgical fixes there's a reliable recipe: TTS the whole sentence
(for natural prosody), crop out just the phrase you need using Whisper word
timestamps, tempo-fit and volume-match it, and lay it over the demucs
instrumental stem. Dub candidates are cheap — generate several and A/B by ear:
a seed_audio clone (~0.3 credits) plus two or three ElevenLabs takes. Don't
assume the fancier tool wins; the cheap clone has beaten ElevenLabs
head-to-head. seed_audio is also the working fallback when the ElevenLabs
character quota runs dry mid-project (TTS 401s that look like auth errors
are quota): slice a ~20s reference from already-TTS'd lines and seed_audio
speaks NEW lines in that voice. But QC every seed_audio line individually —
observed failure modes include a hallucinated extra sentence appended after
the script, 6s of leading silence, and a take reading 50% slower than its
sibling (2026-07-29); silencedetect each output and script-match it. And know what speech-to-speech preserves: the original
performance's *prosody* — ideal when the read was good but the voice was
wrong, useless when the read itself was the problem (a squeaky take stays
squeaky in a deeper voice; a scream keeps its screech — use TTS mode or
transplant a better take instead).

Whisper-transcribe every dialogue clip against the script as QC — screams and
short trailing commands are what drop most often, and they're better fixed by
overlaying the TTS line than by re-rolling the clip. The match must be
TWO-WAY: coverage of scripted words AND a count of heard-but-unscripted
words. Seedance's characteristic dialogue failure is ADDITION — invented
openers, doubled sentences, ad-libbed endearments — and a one-way "are the
scripted words present" match scores an invented gibberish line 100% (TK
shipped "I am Jrail Time of Qusmans" in a finished film that way). Gate the
transcript by energy before counting additions: whisper invents words over
silence, so drop segments whose actual audio RMS is below ~−45 dBFS, and set
condition_on_previous_text=False (both in the template hook). Two things no
transcript matcher can catch: WRONG SPEAKER (word-perfect line, wrong mouth)
and mangled rare words/names. The director catches those when she watches.
(There used to be a mandatory Gemini ear-pass here. It was dropped
2026-10-25 for lack of evidence that it ever helped.) And phoneticize hard names in every channel that reaches a
voice model — the clip-prompt path, not just TTS: a "Tk" that TTS was taught
to read as "Tee-Kay" came out of Seedance as "tea cake", and names leak from
action text into speech, so substitute across the whole prompt.

For song-lyric captions, trust Whisper's word times only in verses. In
repetitive sections (refrains, ooh-runs, repeated hooks) whisper-small
HALLUCINATES: it invents whole repeated verses that aren't sung, stretches
words across 20-second gaps, and stamps entire phrases at one zero-duration
timestamp (Lucky, 2026-07-25 — it conjured a second "cream of the crop"
verse and heard words in wordless vocal runs). Symptoms: identical from/to
times on consecutive words, or one word spanning 5+ seconds. Fix: re-run
Whisper on just those 20-50 s windows (a larger model,
condition_on_previous_text=False) and take word times only where the two runs
agree. Don't use a Gemini ear for this (dropped 2026-10-25).

**Foreign-language cuts (Amigara, Japanese, 2026-09-05).** Seedance
performs Japanese dialogue first try: quote the Japanese lines in the
prompt, cut the `--audio` refs from Japanese TTS by real Japanese-speaker
library voices, and lock "speaks his lines in natural fluent native
JAPANESE — every word in the Japanese language, never English"; whisper
auto-detects the result (ja 0.97-0.99). Kanji are the Japanese form of the
phoneticize law: eleven_multilingual_v2 fumbles readings that a native
never would (吉田, 岩, sentence-initial 夢, 今朝, 隣, 三十, single-kanji
words like 刑), the same words across voices and takes — write those in
kana (よしだ, いわ, ゆめ…) and re-roll; whisper then hears the kanji back.
The em-dash "——" is voiced as a stray syllable; swap it for "、" in the TTS
text and keep it in the subtitle. Whisper-ja on synthetic speech is noisy
even when the read is right (homophone kanji swaps, kana-vs-kanji names),
so QC with a loose threshold and READ the flags; for pitch-shifted lines
whisper the unshifted take. Subtitles: keep the translation as aligned
(source, target) sentence chunks and time each subtitle by its chunk's
share of the measured line — no word timestamps needed for TTS; for
Seedance-performed lines, whisper WORD timestamps on the clip and place
chunks by cumulative character share. Delivery direction: eleven_v3 takes
audio tags ("[shaken, breathless, close to tears] …") silently and it
changes the read; v2 has no such channel. But a bracket is not free: v3
is audibly a DIFFERENT rendition of the same cast voice than the v2 / STS
reads on the lip-synced clips (antimemetics sweep, 2026-10-19: brackets
turned a woman into "another woman", Marness and Sanchez into narrators).
Accent words in a bracket ("faint New York accent", "English accent") are
acted as caricature. So a laid-in line that has to match a character's
on-camera voice gets NO bracket (v2); keep brackets for lines nobody will
compare (a scream, a possessed voice, a narrator). Even unbracketed, plain
TTS in the cast voice reads 3–4 semitones HIGHER than the character's
on-camera lines, because those are an H3 (or Seedance) performance converted
into the cast voice and keep the performer's low register. The director
heard the difference as "chipper", "lilting", "too happy" on every laid-in
Marion line (2026-10-22). Fix that matched (similarity 0.64–0.80 → 0.92–0.95):
make an instant clone of the character's ON-CAMERA voice from their converted
lines, have the clone read the laid-in line, then convert that read into the
cast voice like the on-camera lines (sub_lastfirstday/render_v7.py `voice`).
And spell numbers out
in video-model speech prompts: H3 read "SCP-3125" as "three-two-one". And inserting a line into a
shot SHIFTS the later indices — delete that shot's stale TTS files in
every vo dir, or skip-existing keeps the wrong take under the new index.

<details>
<summary>ElevenLabs &amp; voice-reference recipes</summary>

- Slice a voice reference from an approved take:
  `ffmpeg -i take.mp4 -vn -ss <start> -t <len> -c:a aac anchors/voice/name.m4a`
  — confirm only the target character speaks in the window (silencedetect),
  then pitch_check it. Seedance accepts up to 3 `--audio` refs.
- Key at `~/.elevenlabs_key` (chmod 600) or `$ELEVENLABS_API_KEY`; create keys
  at elevenlabs.io → API Keys. A paid tier is needed for voice cloning and the
  commercial license.
- List voices (premade ids included):
  `curl -s https://api.elevenlabs.io/v1/voices -H "xi-api-key: $(cat ~/.elevenlabs_key)"`
- Clone a character from an approved sample:
  `curl -X POST https://api.elevenlabs.io/v1/voices/add -H "xi-api-key: $(cat ~/.elevenlabs_key)" -F "name=..." -F "files=@sample.m4a"`
- The community library is addable by API (`GET /v1/shared-voices` search,
  then `POST /v1/voices/add/{owner}/{voice_id}`) — a far deeper casting pool
  than the ~20 premades. Note: shared voices resolve only for the account
  that added them, and they do NOT consume custom-voice slots (11 added,
  count unchanged, 2026-09-19) — no need to add-then-delete. **Screen the
  recording before auditioning**: "professional" is the clone type, not a
  mic check. A clone reproduces its source — room noise and muffled
  band-limited mics come through in every line — and ~40% of candidates
  fail. The actor's FREE preview predicts the read (HF and SNR matched
  within a few dB), so gate on the preview: 6-12 kHz vs 300-3k Hz energy
  >= -30 dB and speech-vs-gaps SNR >= 38 dB (`quality()` in
  antimemetics/make_library_auditions.py). Accent filters worth knowing:
  korean / chinese / singaporean / filipino are English-with-accent pools;
  Asian-AMERICAN voices are tagged plain "american" and surface only via
  search terms and names.
- TTS: `POST /v1/text-to-speech/<voice_id>` (JSON: `text`, `model_id`
  `eleven_multilingual_v2`). STS: `/v1/speech-to-speech/<voice_id>`
  (multipart: audio file, `model_id` `eleven_multilingual_sts_v2`). PCM output
  is gated to higher tiers — take the default mp3 and convert with ffmpeg.
- Quota: `curl -s https://api.elevenlabs.io/v1/user/subscription -H "xi-api-key: $(cat ~/.elevenlabs_key)"`.
- Batch redub of a finished film: `tools/templates/dub_pass.py` (demucs
  two-stem split → silencedetect speech segments → per-segment STS into the
  cast voice → remix over the ambience stem → remux onto the untouched video).
</details>

## Music, ambience, and the mixing rule

**Impacts are set by peak, with a hole cut around them (2026-10-22).** The director: "why are these sound effects always incredibly
weak. Every time." Four causes, all ours:
1. hits were levelled like beds, by integrated loudness, 4–7 LU under the talk;
2. the generated hits were thin clicks whose only weight was sub-bass, which laptops and phones can't play;
3. the limiter capped their peaks, so they got shorter, not louder;
4. nothing around a hit ever dropped out.

Fix: build each hit with body (100–400 Hz) AND crack. Set it by PEAK, just under the limiter, and duck the beds, music and breathing for the
hit's length. The rebuilt hits sit 30–50 dB over their beds, and 30 dB or more through a laptop-speaker filter. The opposite holds for
incidental foley (footsteps, door creaks, breathing): it sits low, and she called it "WAY too loud" when it didn't. Worked examples:
antimemetics/review/sweep/casehatered/build_report_n3.md and araorun/build_report_n5.md.

**Measure every hit in the band a laptop plays (2026-10-24).** The director reviews on laptop speakers, which fall away below about
120 Hz and play almost nothing under 60 Hz. Headphones and cinema subs play all of it. So a boom that's mostly 30–90 Hz is huge on
headphones and silent on her laptop. On the antimemetics sweep (review/subbass_check/, scripts in _scripts/), 70 hits across 18 chapters
were sub-only. The worst was Last First Day's hangar rumble at 297 s: sub −15 dB, 180–5000 Hz −59 dB. Fix each with a body layer, which
works by the missing-fundamental effect: saturate the hit's own sub, keep the 100–500 Hz overtones, add a short crack on the attack. The
brain hears the low note from its overtones (demo: antimemetics/review/bass_demo/). Judge by ear on the laptop AND on headphones. The same
applies to MUSIC DROPS for cutting: score them on 180–5000 Hz, never on raw onset strength or full-band energy. The trailer's "biggest
drop" at 12.03 s was a +42 dB sub jump that she couldn't hear; the drop she heard and cut to was 12.63 s.

**Cut-to-music timing is the director's, in the browser timing editor (2026-10-24).** antimemetics/trailer/outputs/page/editor/
(make_editor.py builds proxies, stems and drops from the cut's timeline and _v<N>work stems). It plays music, dialogue and effects in sync
with 480p proxies and lets her:
- slip in-points, roll cuts, ripple, and set per-shot speed;
- preview at 1×, ½×, ¼× or 0.1×;
- see audible-band drops, with tap-to-mark (M) for her own;
- save trailer_edits.json to ~/Downloads.

A frame-level sync note ("sync the drop to the leg hitting the ground") is minutes there and a rebuild round-trip through me. A montage
that cuts at a constant ~1.45 s drifts off a 150 BPM cue's bar accents; cut on the accents and keep the section's two ends fixed so nothing
else moves.

**Spot tension to the cut (2026-10-17).** A two-minute Sonilo bed laid under a ninety-second scene never lands on a cut, a line or a scare: the
director heard it as "meandering, not dramatic or tense or scary", and intense music for five minutes is no fix either. For horror and tension:
no music under the talk (the room's ambience carries it), then short cues generated to the exact span from the build's `timeline_<label>.json`
with ElevenLabs music (`POST /v1/music {prompt, music_length_ms}`, works on our key), a hit padded with silence so it lands at its offset inside
the shot, a hard cut at the span's end, silence before a jump scare, full music only for chases. Hits need `db` around -6 to read at all.
Worked example: `antimemetics/sub_unforgettable/spot_v9.py`. Give every music request a hard timeout and retries: one hung for twenty minutes.

Score scenes, not eras: short cues on specific moments, silence under comedy
dialogue, and a recurring motif at matching beats reads as intentional
scoring. (Exception: narrated dialogue-free films score wall-to-wall — see
the tone rule in the review section.) Sonilo runs about 3.75 credits a minute
(`higgsfield generate create sonilo_music --prompt "..." --duration N --wait`);
always append "instrumental only, no vocals". "Background ambience music"
prompts — no drums, muffled, across-the-room — sit under scenes far better
than "a song".

Ambience is what glues cuts into scenes: one steady bed per location, living
in the assembler. Generate beds with ElevenLabs sound-generation as 22-second
loops, asking for pure texture ("steady seamless loop, no sudden events") and
naming what you *don't* want — grassland prompts default to crickets. Never
prompt a bed by its quietness: "quiet room tone" / "hushed" prompts come back
near-silent (dead, -45 to -69 LUFS raw) almost every time — six failures
across two projects in one day (2026-07-27). Prompt the one continuous sound
the room DOES make (a crackling hearth, wind at a leaded window, a fridge's
hum) and mix it low instead. It must be STEADY: never a ticking clock,
dripping, lapping water, chirping crickets, a car indicator — repeating
transients are the one thing the director finds "*very* distracting" (2026-10-19:
eleven beds replaced across six antimemetics chapters; `review/sound/quiet_pass.md`,
`review/sound/quiet_bed.py`). Generators add them unasked ("no crickets" came
back with crickets), so check a new bed for periodic onsets before it goes in.
And a Seedance clip's OWN sound (surf, clicks, hum) is levelled 5 dB under
dialogue by the builder and never ducked: where it is repetitive, mute the clip
and lay designed sound (the lake pilot, `sub_lake/mix_v9.py`). Then EQ
them, crossfade-stitch to five minutes, and normalize. The EQ must be STEEP.
ElevenLabs bakes a shrill whine and hiss into its beds, peaking around
8–9 kHz. A gentle 7 kHz low-pass takes only about 4 dB off it, and on
headphones the director called it "this annoying shrill white noise". On
2026-10-24, 15 of 117 beds had 6–12 kHz up to 25 dB LOUDER than 1–3 kHz.
Real room tone does the opposite and falls with frequency.
- **Fixing the spectrum is not enough: beds must also be QUIET.** The morning fix (2026-10-24) swapped the shrill beds for brown-noise
  room tone at the SAME loudness (shrill_fix kept LUFS, and the builder normalises every bed to -30 LUFS). That moved the energy into
  1-3 kHz, where the ear is most sensitive: a whine became a "shhh". The director, the same afternoon: "there's still a lot of white
  noise ... How do we keep having trouble with white noise like this??" The film-wide audit (review/sound/hiss_audit.md) found 399 of
  702 dialogue shots with an audible noise floor, 244 of them from beds.
- **The reference is 055's approved debrief:** its bed plays effectively silent (about -107 dBFS), and the only floor is the takes' own
  room sound (median -88).
- **Targets:** the steady floor under dialogue (music excluded) at -78 dBFS or below; above -72 is audible on headphones. In practice
  that means beds about 15 dB lower than the old -26..-31 db settings.
- **Rank by the steady floor, not just a hiss index.** A 6-12 kHz vs 1-3 kHz index catches a whine and misses a "shhh".
- **With the beds down, each take's own background is exposed and jumps between takes.** Duck the lip-sync track's background between
  words (clip_speech) at the same time.
- Outdoor beds still get the notch-and-roll-off chain (`review/sound/shrill_fix.py`; ep_animatic.py applies it to new beds).
- Listen on headphones: laptop speakers hide all of this.

The mixing rule that prevents every "the music is overpowering" round: **set
all levels in LUFS, never in mean volume**. Spiky sounds like crickets read
quiet on an amplitude meter but loud to the ear; ebur128 hears them the way
you do. One guard on the normalizer: a bed that needs more than ~12dB of gain
to reach target isn't quiet, it's a failed generation (ElevenLabs sometimes
returns near-silence), and boosting it just amplifies the noise floor into a
mechanical drone — regenerate or drop it. A `-inf` loudness measurement is
that failure announcing itself.

The mix itself is three steps. Normalize every stem to a common -30 LUFS.
Also measure each cast member's concatenated lines SEPARATELY, not just the
pooled anchor: TTS voices land at wildly different levels (a one-line
character came in 12dB under the narrator, 2026-07-27 — inaudible in the
mix, invisible in the pooled number), and a character with one line has no
other takes to average against; an in-file gain before mixing is the whole
fix. Measure the **speech anchor** — integrated LUFS of the concatenated
dialogue lines alone, never of the whole film. (Whole-film LUFS is diluted by silent
holds; that dilution actually places beds *quieter*, not louder — we once
blamed it for loud music and had the sign backwards. Speech-only measurement
buys predictability, not a level fix.) Then place music about 15dB under the
anchor and ambience about 16, expecting the mixes that sound right to run
nearer 18–22 under during dialogue. Two more padding/fade traps from the
first full-length dialogue film (2026-07-28): loudnorm on a dialogue CLIP
counts its silent padding, so clip speech normalizes ~2dB under the VO
anchor — target ~-17.5 against a -19.5 anchor to compensate; and a music
span that runs to end-of-film must skip its own span fade-out or it
double-fades with the master fade and dies early.

**A pre-rendered sound stem is frame-locked to the cut it was rendered for (2026-10-26).** Some scenes are mixed as ONE stem laid at one
anchor shot: Case Hate Red's ending, a trailer's strike pass. Deleting, trimming or moving any shot inside its span shifts every later event
in it. When Case Hate Red v16 deleted two ending shots, the screaming, the body drop and the "Help." cut all ran 2.62 s late. Re-anchoring
music cues doesn't touch a stem. Re-render it against the new timeline, then check one known event (an impact) lands on its shot.

What actually makes music drown dialogue, in order of impact: (1) **no
ducking** — the single biggest fix. A statically-placed bed at even a correct
level reads as competing the moment a line starts; sidechain-duck the whole
bed bus under the dialogue track
(`sidechaincompress=threshold=0.02:ratio=8:attack=80:release=900`), worth
~8dB during overlaps. (2) **Static offsets too hot** — hence the 18–22dB
figure above. (3) **Integrated-LUFS normalization under-reads a cue's loud
passages** — a quiet intro dilutes the average, so the normalized chorus
plays several dB hotter than nominal, usually right under a line (the same
averaging-window bug as the crickets, one level up). All of this is already
implemented: copy `speech_anchor()` and the ducked mix graph from
`tools/templates/make_animatic.py` rather than re-deriving it.

**No Gemini ear (2026-10-25).** `listen.py` used to send audio to Gemini to hear faults. Its record:
- Asked whether something was good, it called everything flawless, including an inaudible voice.
- Its fault reports pattern-completed: it found one real whine, then "found" it in beds that measure clean.
- It passed a plainly British line as "General American", twice.

The director: "it's very unclear to me that we've ever gotten value from gemini". So:
- Audibility and level questions are MEASUREMENTS: ebur128, band energy, FFT.
- Words and timing come from Whisper.
- Accents and anything at casting level belong to the director's ear.

**Segment concat and AV sync.** When a film is assembled by stream-copy
concatenation of per-shot segments, every segment's audio stream must be
padded/trimmed to EXACTLY its video duration before the concat (apad +
atrim to the probed video duration; keep intermediate audio as PCM in
.mov so there's no AAC priming fuzz) — and every segment must carry
IDENTICAL audio parameters: same sample rate AND same channel count,
forced explicitly (`aresample=48000,aformat=sample_fmts=s16:
channel_layouts=stereo`) as the last filter before the encode. The
concat demuxer trusts the first segment's header and does not check the
rest: one STEREO segment in a mono run plays at literally HALF SPEED
from that point on — each L/R pair read as two mono samples, voice an
octave down, "slow and distorted" (WWW 2026-08-26: mixing a stereo SFX
into an otherwise mono segment flipped that one segment to stereo and
corrupted the back half of two films through THREE review rounds). The
failure is invisible to level meters and survives transcription QC;
the same goes for the VIDEO TIMEBASE: a title card encoded at ffmpeg's default
1/12288 ahead of chapters at 1/24000 doubled every frame after it, even with
re-encoding (the antimemetics screening came out 206 min for 106; 2026-10-15).
Encode cards with `-video_track_timescale` matching the footage and probe
stream durations of the assembled file;
what catches it is (a) probing channels/sample_rate on every segment
before concat — a one-line uniq check — and (b) pitch-matching a LATE
VO line extracted from the assembled film against its source mp3. When
the director describes an audible artifact ("slow-mo voice"), believe the artifact and localize it
per-segment; do not explain it away with a peak measurement that was
answering a different question. Any segment whose audio runs even
20 ms short leaves a timestamp gap that collapses when the mix stage
decodes the track, and a hundred segments of tiny shortfalls sum to a
full second of everyone's voice arriving early (TK film_v1: −1.2 s by
the finale, reported by the director as "sync feels off by about a
second"). Two diagnostic rules from that hunt: drift that GROWS across
the runtime is per-segment accumulation, never a fixable global offset;
and measure film-audio and film-video positions INDEPENDENTLY
(cross-correlate segment audio inside the film; match a downscaled
segment frame for video) — measuring audio against predicted offsets
alone can't tell a broken film from a broken prediction. Verify every
assembly with that two-sided probe at three points plus a
`freezedetect` count before the director watches it; a static
clone-hold longer than ~1.5 s reads as a glitch, so give held tails and
card stills a slow push-in (a moving hold reads as a beat).

## Batches and money

The workspace allows eight concurrent Seedance jobs, shared across every
session and terminal (the cap is per job type; submissions past it are
rejected instantly, never created, and never billed, so retrying is always
safe). gen.py enforces the cap with a slot-file semaphore — set
`SEEDANCE_SLOTS=4` if you're also submitting outside gen.py. Nano Banana and
Sonilo aren't capped the same way (~5 concurrent images and 3 music jobs run
clean). Run batches through pool_run.py — it skips shots whose output already
exists, so re-running the same command is the retry pass, and in fast mode
it auto-upgrades any `--audio` shot to std (fast+audio jobs always fail). Name shots with
short act-prefixed slugs (`a3_reveal`, `b12_cough`) and land each pass in a
versioned `outputs/videoN/` dir so reverts stay one-line edits. Generate the
batch script from the same shot table the storyboard uses so the two can't
drift, and run `caffeinate -is` during long waits.

**Pipeline the QC into the batch.** If the project folder has a
`qc_hook.py` (template in tools/templates/), pool_run fires it on every
clip the moment it downloads — motion + cut-spike scores plus a
faster-whisper transcription CASCADE (base model ~4s/clip; escalates to
small only when the two-way word-match is weak — coverage OR too many
unscripted additions; ~11x faster than whisper-small CLI, needs
`KMP_DUPLICATE_LIB_OK=TRUE` under conda). On TK's 66-clip audit the
escalation almost never flipped a verdict — base catches what small
catches; the cascade's value is speed, and detection quality lives in
the matcher and the pointed ear-pass. By the time the
batch ends, `outputs/qc/report.txt` already lists every suspect — QC
adds ~zero wall-clock. Verdicts are LEADS (check-dialogue / check-cut /
check-motion), same contract as the motion meter. For single-shot fixes,
`fix.py <shot>` (template alongside) archives the old take to
outputs/rejects/ (never rm a take), rolls N candidates in parallel
(`--takes 3` turns a chancy re-roll into a pick-the-winner), auto-QCs,
installs the best and reassembles IN THE BACKGROUND with a version bump
— assembly never blocks on human review; `--review` is the interactive
exception that builds a candidates page and installs nothing.

A client-side failure is not a job failure: `--wait` can drop while the job
finishes server-side and bills anyway, so check `higgsfield generate list
--json` before resubmitting — completed jobs download free from their
result_url. An HTTP 503 or "no response received" at submission usually means
the job was never created — check the list to be sure, then just retry.
Instant "no response received" across a whole concurrent batch means your
REFERENCE PAYLOADS are too big: multi-megabyte 2k PNGs fail under concurrent
submission while succeeding serially (measured 16/16 fail → 8/8 pass,
2026-07-28). Downscale refs before batching — 1280px start frames and 1024px
anchors (~1.7MB) submit cleanly at full worker count, and 480p/720p output
loses nothing from them. Keep the 2k originals for stills and reshoots. And
when a whole tail of a batch suddenly fails, check
`higgsfield account status` before debugging anything; it's usually just
credits running out mid-batch.

**Give every job in a batch its own prompt text.** The never-resubmit guard
(collect a live job instead of submitting again) matches jobs by model and
PROMPT, not by references. One edit applied to eight plates ("change ONLY the
woman: she is now the woman in the second image...", refs differing) made
eight identical prompts, and three of the frames came back as their siblings'
images (Wild Light, 2026-10-17). Name the shot in the text ("EDIT the first
image (shot hq36): ..."); ep_frames.py now refuses a batch with duplicate prompts.
The same guard means **a deliberate re-roll of a bad take needs changed prompt text** (a "(Take 2.)" suffix is enough): resubmitting the
same prompt collects the old job and hands back the identical file (Wild Light r02, 2026-10-17: the "re-roll" had the same md5 as the reject).

Money, roughly: an 8-second clip is about 12 credits in fast, 24 in std; a
complete 11-minute film is around 2,000 credits of video; a 15-shot retake
round is about 400; frames and music are noise by comparison. Subscription
credits expire at the end of each cycle, so spend leftovers deliberately.
Clips cap at 15 seconds — size dialogue shots from their TTS audio (total
audio + 2.5s + 0.8s per speaker) and split any shot or line that exceeds the
cap before generating. The same sizing discipline applies to assembler
trims: if a VO line must fit inside a trimmed clip window, verify
vo_duration ≤ (window − vo_in − 0.15) BEFORE shooting — auto-tempo-fitting
past ~1.15x is audible and past 1.3x warbles — and put long letter/quote
VO on stills, which extend to fit, never on clips (WWW round 4,
2026-08-28: four lines caught pre-shoot by this check).

**`generate cost` is UNRELIABLE — always confirm with `account status` before
and after ONE real job.** It quoted 0.1 credits for `bytedance_video_upscale`;
the true price was ~37 cr/clip (~5 cr/s — *more* than generating the clip). Ten
clips silently burned 374 credits before the discrepancy showed up in the
balance. For any unfamiliar job type, run one, diff the balance, then decide.

**Don't AI-upscale for a "1080p" upload — it's the wrong tool twice over.** (a)
It's expensive (see above). (b) It can't fix anything: a glitchy patch of a face
just comes back bigger, and using it on only some shots reads as inconsistent
sharpness. What you actually want is the **resolution trick**: YouTube picks its
bitrate ladder from the UPLOAD RESOLUTION, not the real detail. Encode the
finished film at **1440p or higher** (`scale=...:flags=lanczos` + a light
`unsharp`, from the native 480p clips) and YouTube serves it with VP9/AV1 at a
far higher bitrate than a true-480p upload gets on the stingy H.264 ladder — so
the SAME source looks cleaner. Free, uniform, no per-clip jobs. Make the master
FILE itself high-bitrate (CRF ~16 + fat maxrate) or YT sees low-bitrate 1440p and
throttles anyway. Held stills sourced from 2k PNGs are natively sharp at 1440p.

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

## Adapting an existing work

**Pull reference BEFORE writing the treatment, and mark every invented
line and beat as invented.** Writing an adaptation from memory produces
something that reads exactly like an adaptation and isn't one: memory
reconstructs STRUCTURE adequately and TEXTURE terribly, and the director
cannot tell the difference, because invented material reads as
confidently as remembered material. On Amigara (2026-08-23) a whole
49-shot film was written from recall; four searches and two minutes of
reference overturned its spine — the origin is revealed through the
protagonist's DREAMS, not through an invented professor who was eating
54 seconds of a 6.6-minute runtime, and the entire mechanism of act
three (he blocks her hole with rocks; she digs them out) was missing.
Treat the director's "why does this differ from the original?" as a
question you should never need to be asked.

Copyright posture is the repo policy already: adaptations of copyrighted
sources are gitignored and stay local. Using the source's own dialogue in
a local adaptation is ordinary adaptation practice — the derivative work
is the copyright-relevant act, and refusing the dialogue while writing
the plot is a distinction with no substance. What reference genuinely
can't give you is verbatim accuracy: translations differ between official
and fan versions, and web retellings paraphrase. Use attested lines where
sourcing is solid, mark paraphrase as paraphrase, and never let an
invented line pass as the author's.

**Don't restage around a filter you haven't hit.** The same film dressed
its entrants and invented a whole replacement image on the theory that
bare skin would be rejected; the source strips them to underwear, and
rebuilt that way every frame passed, as did a fully nude creature frame.
Non-sexual body horror clears image generation. Speculative
self-censorship cost real fidelity — test the actual boundary with one
cheap generation instead.

## Content filters

**Seen 2026-10-17:** Seedance refused a lone suited man walking at the lens on pure black (`ip_detected`: an isolated figure on black reads
as a celebrity) and a pistol fired at someone (`nsfw`); H3 took both, the shots added afterwards as rendered muzzle flashes and a muffled sound.
For a GIANT creature walking, Seedance only sways it in place: Kling 3.0 (pro, 10 s) strides it, Veo 3.1 adds destruction; both are on the
higgsfield CLI (`kling3_0`, `veo3_1`).
To get a giant's SCALE right in a still, frame an extreme wide with the people tiny (anchors waived as `name:tiny`). A close or medium framing
pulls the giant down toward human size: Immemorial's kaiju hand came back about two metres wide even when the prompt said twenty
(her note: "here they're like two feet"). In the extreme wide the palm came out wider than the whole camp (2026-10-24).
In an over-the-shoulder still with two cast refs, Nano Banana can paste one person's HEAD onto the other: Marion's hair knot went onto
Eli's shoulders. Spell out the hair and glasses of the person seen from behind (Eli: loose wet hair, clear glasses).

An occasional false-positive nsfw flag is normal: reword once or twice, and if
it persists, change the staging — the filter reads prose, and it has objected
to confinement-before-a-crowd staging and to intimacy adjectives applied to
literal planets. Some words ("slave") reject instantly. Flags can also come
from the input image rather than the prompt: front-facing famous IP characters
in a start frame fail instantly, bare-skinned figures from behind read as
nudity — but UNDERWEAR does not: a rear-view start frame of a man in a vest
and boxer shorts stepping into a hole passed Seedance submission first try
(2026-08-23), the matching frames all passed Nano Banana. Nano Banana will
also happily MAKE a fully nude non-sexual creature frame — but Seedance will
not TAKE it as a start image: the same emaciated stretched creature was
rejected nude and accepted in a camisole and shorts (Amigara 2026-09-05).
Name the garments explicitly and add "fully covered" rather than restaging
around a filter you haven't actually hit; speculative self-censorship cost
one film real fidelity to its source. And when you are unsure, ASK THE
FILTER: a draft-mode, mute, 5-second Seedance job on the frame (half
credits, ~3 min) is the cheapest possible answer, and it settles the
question before a whole batch is built on the frame. And
a byte-identical file re-uploaded across many failed submissions
starts getting auto-rejected (re-encode it to change the hash). The output
video itself is not checked, but REFERENCE IMAGES are screened at least
for real-person likeness: an anchor whose face drifted into a
recognizable celebrity (a little person who came out as Peter Dinklage,
WWW 2026-08-26) made every Seedance job carrying it fail with a bare
"failed" status — fast AND std, while the same submission without that
one ref passed, and Nano Banana had happily accepted the same file as a
ref all day. It has now fired twice on the same casting: any PROMINENT
little-person face drifts toward the one famous actor the model knows
(WWW 2026-08-26 anchor, 2026-08-28 start frame) — brief distinguishing
anti-likeness features (face shape, coloring, beard) up front whenever
a little person is large in frame. A bare repeated "failed" (not "nsfw") on an image-to-video
job is a cue to bisect the reference images before rewording anything;
celebrity-drifted anchors need a face regen with distinguishing features
before they poison a whole batch. Nano Banana screens reference images
too, and an entirely BENIGN reference can false-positive: chaining a
"man + twelve babies" board frame as an image ref made every downstream
frame reject "nsfw" while the identical PROMPT passed clean with no ref
(WWW babies 2026-08-26). The one-line diagnostic that saved a third
useless reword: regenerate once with NO reference — if it passes, the
reference was the trigger, and the fix is to drop the ref for that
frame (losing only cast-consistency) rather than mangle the prompt.
Test which input trips the filter before rewording either.

## Setup

Install the CLI with `npm i -g @higgsfield/cli` (Node 18+). Auth is browser
OAuth (`higgsfield auth login`) followed by `higgsfield workspace set <id>` —
without the workspace step nothing works. The npm CLI is the only path to
Seedance 2.0 and Nano Banana Pro (the REST API only has older models);
`higgsfield model list` shows everything available — TTS, 3D, upscalers,
Veo/Kling, worth re-checking for new tools — and
`higgsfield model get <job_type>` shows a job's params. **Don't buy Higgsfield
"Unlimited"** — unlimited generation only works in their web UI; CLI/API jobs
bill normal credits regardless (verified: the CLI has no unlimited flag and
web-toggle params can't be forwarded). Seedance 2.0 also exists *without*
Higgsfield: fal.ai and BytePlus ModelArk sell it by API key (~$0.30/s std) —
pricier per clip, but no OAuth, no workspace, no expiring credits.

API keys live at `~/.elevenlabs_key` and `~/.gemini_key` (plus `~/.fal_key`
if using fal.ai as an alternate Seedance provider). Local prerequisites
beyond the CLI: Python 3.10+, `ffmpeg`/`ffprobe` on PATH, and
`pip install numpy` (pitch_check). Optional per tool: `edge-tts` (free draft
TTS for animatics), `demucs` + Whisper (dub QC).

**Starting from zero with a new director.** The human's share of setup is
accounts: a Higgsfield account with credits, an ElevenLabs account for
voices, optionally a Gemini API key for QC. Everything else — installs,
project scaffolding, the whole pipeline — is yours to drive. Check what
already works (`higgsfield auth status`, the key files above) and walk them
through only what's missing; the browser OAuth login and pasting API keys
are the only steps they must do themselves. Then ask what kind of movie they
want to make — length, genre, tone, any story seed they have — and start the
pipeline in the order in "How a film gets made." Two norms to state OUT LOUD
in that first conversation, because both defaults bite newcomers silently:
(1) if the director hands you prose (a novel, a memoir, narration-shaped
text), do not transcribe it into shots — narration-shaped input begets a
talking-heads-plus-voiceover film. Convert telling to showing at TREATMENT
time: for every scene, pitch a visual staging (what we SEE happen) and
reserve VO for texture, before any frames are generated. And enforce it at
SCRIPT time with a formal rule, because the trap has a second form —
diverse frames under wall-to-wall narrator VO (TK v1, caught by the
director the same day this section was written): **narration may only play
over intertitles/documents and the narrator's own solo shots; anyone
visible on screen speaks for themselves.** The conversions are mechanical:
narrator facts → on-camera dialogue with a diegetic listener (an
interviewer, a confidant); described thoughts → the character says it
small and aloud; described reactions → a bystander's line. (2) Mediagen has an
irreducible blooper floor; director attention is the scarce resource and
should go to story, casting, and pacing, not to iterating background props —
the two-rewordings law applies to frames too, and a newcomer polishing flags
in an office frame for ten rounds is a sign nobody told them this
(2026-08-06).

**Starting a new film.** Each film is its own subfolder. Write the treatment
first, then follow the pipeline order — anchors, frames, voices, **animatic
first**, and only then clips. Copy what you need from `tools/templates/`
(animatic, auditions, ambience, images, storyboard, batch emitter, frame
edits, upscale, dub pass) and adapt its spec imports. Generate clips via a
batch script run through
`python3 ../tools/pool_run.py videos_v1.sh outputs/video1 7` (it skips
finished shots, so re-run = retry), assemble with
`python3 ../tools/assemble.py film_spec.py`, review via the generated
storyboard page, iterate.

`gen.py` (video/image generation) sits at the repo root; the other shared
tools (pool_run, dub_clip, pitch_check, listen) live in `tools/`. The repo
(github.com/dawndrain/movie-gen) excludes media and any project adapting a
copyrighted source — add such projects to .gitignore BEFORE committing. The
war stories and measurements behind everything above are in PROJECT_LOG.md.
