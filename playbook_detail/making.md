# 1. How a film gets made: detail

The measurements, recipes and examples behind section 1 of [MOVIE_LESSONS.md](../MOVIE_LESSONS.md). Most of it is the playbook's full text from before the 2026-10-29 rewrite, kept word for word. When a rule is promoted into the playbook, its detail goes here.

Work in this order, and go to video last.

Start with **anchors**: Nano Banana pictures on a plain grey backdrop, passed as image references to every frame and clip.
- **Several per recurring character:** a face, a three-quarter view, and a full body that shows the whole outfit down to the
  trousers and shoes. Clothes the anchors don't show get invented anew in every clip (Paul Kim's trousers changed from clip to clip).
- **A set per outfit, age, or state:** different clothes for different days, one set per era, and one per injury. Red gets a
  bloodied set for every shot after he's shot.
- **Several per main location:** the wide plate plus other angles. `nano_banana_2_shots` turns one picture into a 3x3 sheet of nine
  consistent angles of the same place.

**The Holdout reference library (2026-11-01).** After pass 1 the director's continuity note was "we should generate more reference
images for everything to get multiple angles, and then actually pass those references in." What was built (holdout/_work/storyboard/):
- `make_refs.py`: one 16:9 sheet per person per era, prompted as "a character reference sheet for a film's costume and continuity
  department: ONE photograph ... the same person shown four times side by side: a head-and-shoulders close-up; full body facing
  camera; full body three-quarter; full body from behind. Exactly the same face, hair, clothes and shoes in all four." The face is
  carried from the earlier portrait as image 1. Dogs get a four-pose version. New people get a portrait first, then a sheet from it.
  A group photo of the eleven-person 2069 family covers the crowd shots (it dropped one of the twins, so the twins also go in alone).
- `make_places.py`: plates in stages, each era derived from the stage before (house_1969 -> house_2031 -> house_2044). A 1969 aerial
  site plan fixes geography the director had asked about ("where does the creek go?"). Then `nano_banana_2_shots` per room; the
  nine panels are cut apart and the ones holding an invented person are dropped (angles.json). A derived plate can over-age the
  set: "the same view in 2044" turned the lived-in house into a collapsed ruin until the prompt said the house stays exactly as
  in image 1.
- gen.py's `--cast` check wants `anchors/<name>.png` to exist even when the reference is `anchors_sets/<name>/sheet.jpg`, so
  each sheet is also copied to anchors/.

**Cast everyone good-looking.** Holdout's first designs were plain, ordinary people (a soft-middled land agent, a gap-toothed
rejuvenated man of 106), and the director's main note was "these characters aren't beautiful enough ... it's very easy to have very
attractive characters with these image gen and videogen models." Her two specifics: future medicine keeps everyone fit, and
"Ray would fix his teeth with future tech." So a script trait like a gap-toothed grin belongs to the years
before the fix; the rejuvenated version has straight teeth. Design prompts carry a casting line ("cast like the lead of a prestige
film: a strikingly good-looking person") on top of the script's identity traits (2026-11-01).

**Design a recurring character in two passes.** First pass: one master age, four different prompts, picked by the director. Second
pass: everything that must match the pick, made from the picked picture (other ages, relatives who resemble them, face/three-quarter
/full-body views, the same location from other angles).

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

## From the former laws section

Some continuity is table stakes and must be designed in up front. A landmark that changes size (Immemorial's obelisk, sometimes "like two
feet wide") breaks the scene. Design such sets so continuity is easy:
- one locked plate for the landmark, reused behind every setup;
- few camera axes;
- for a crowd, a geometry that needs no reverse angles.

Wild Light's big oval table with a dozen people forced reverse after reverse, and every one re-rolled the seating. A one-sided table
facing camera (the Last Supper layout), a single axis, or singles against a plain wall would have held.
