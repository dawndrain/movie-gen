# Making movies with Higgsfield

This is the playbook for making films with Seedance, MiniMax H3, Nano Banana, ElevenLabs and Sonilo. It comes from about twenty
films, and it's meant to be read in one sitting.

- **The rules** are here.
- **The detail** behind each section (measurements, recipes, commands, worked examples) is in `playbook_detail/`, one file per
  section. Each section below ends with a link to its file.
- **The history** (dated postmortems and war stories) is in PROJECT_LOG.md.

New lessons start as a dated entry in the log. Once a lesson applies beyond its film, write the rule here and put its detail in the
matching `playbook_detail/` file.

## 1. How a film gets made

Work in this order, and generate video last:
1. Treatment
2. Anchors and location pictures
3. Voices
4. Keyframes
5. Animatic
6. Pilot clips, reviewed by the director
7. The full batch
8. Assembly

Then comes iteration, which takes most of the time (section 2).

### Anchors

Anchors are Nano Banana pictures on a plain grey backdrop. They go in as image references with every frame and clip. Make:
- **Several per recurring character:** a face, a three-quarter view, and a full body that shows the whole outfit down to the
  trousers and shoes. Anything the anchors leave out gets invented anew in every clip. Paul Kim's trousers changed from clip to clip.
  One 16:9 sheet can hold all of them (face close-up, full body front, three-quarter, back), so each person costs one reference slot.
- **A set per outfit, age or state:** different clothes for different days, one set per era, and one per injury. Red gets a
  bloodied set for every shot after he's shot.
- **Every creature, from every side the story will show, face included.** Design the face even for a thing meant to stay
  mysterious; a "never show its face" rule only means no shot can come closer. The antimemetics gigantes had none, so a sweeping
  reshoot couldn't reach the creature.
- **One group photo for a recurring crowd:** the whole family standing in a line, everyone once. Pass it with every crowd shot.
- **Several pictures per location:** the wide plate plus other angles. `nano_banana_2_shots` turns one picture into a 3x3 sheet of
  nine consistent angles of the same place. Cut it into nine panels and pass only the panels that are empty of people: about half
  invent someone.
- **A plate per era, all derived from one master picture,** so the porch, the doorway view and the yard agree, and only what the
  era changes (the view outside, the furniture) differs. Say what stays: "the house stays exactly as in image 1, kept up".

**Cast everyone good-looking,** the way a film does. The models make attractive people easily, so write it into every design
prompt ("cast like the lead of a prestige film"). In a future setting, show what its medicine fixes: fit bodies, straight teeth.

Characters who appear in a single scene can simply be described in their one frame.

### Keyframes

Build keyframes from the anchors: at least one per scene, and a new one each time the staging changes. A keyframe usually starts a
clip. It can also be the picture a clip arrives at.

The keyframe matters more than the prompt. Wardrobe, set dressing and on-screen text mostly come from it, so a problem in the frame
shows up in every clip shot from it. Section 3 covers how to make good ones.

### Staging a scene

**Establish a place with a wide shot of the location and with inserts.** Open a room the way TV does: a wide, plus one to four
close details like the coat left on a chair or the lamp going red as the door seals. Each detail can quietly set up something that
pays off later. An insert is one cheap 4-second clip from a Nano Banana close-up, made with the location plate as reference.

**Stage every dialogue scene from one populated master.** In the director's words: "An establishing shot showing where the frick
everyone is, then different angles that respect the master shot."
1. Draw a top-down plan of the set, with each person's spot.
2. Make the master: one wide still with everyone on their marks, facing whoever they face. Move props out of the sightlines between
   speakers, the way real crews cheat props between setups.
3. Make every angle from that master in ONE generation: a 15-second Seedance 2.0 coverage take, prompted as explicit cuts (the
   wide, over his shoulder onto her, over her shoulder onto him, her close-up, his close-up). Section 4 has the prompt.
4. Use stills from that take as the start frames for each setup's dialogue clips.

The endorsed version (Lake v16) then shoots each line with H3 from those stills and converts it to the cast voice. The director's
reaction: "sooooooooooooo good, oh my god."

**Write each clip as a whole exchange.** A good clip runs 8–15 seconds and holds ordered beats, three or four lines from two or three
speakers, someone moving through the space, and everyone present in the frame. Seedance does the coverage itself: it pans to
whoever speaks, follows people, pushes in, and even cuts inside the clip with everyone staying put.

- Cut between clips on a natural beat, like a walk or a turn, with screen positions matching across the cut.
- Use singles and close-ups deliberately, for emotion or a point of view.
- "One start frame, one action, one line" means one ACTION per clip. A clip can hold several lines.
- Start each clip from its own frame. Two clips in a row from the same frame make a jump cut.
- Give a person with no lines "she does not speak; her mouth stays closed" in the prompt.
- Restage this way when a scene's geography is broken. Leave scenes that already work as they are.

**Design continuity in from the start.** Lock one plate for any landmark and reuse it behind every setup. Keep few camera axes. Stage
crowds so they need no reverse angles: a one-sided table facing the camera, like the Last Supper, holds where a big oval table
re-seats everyone in every shot.

**When people move, make a new state frame.** Each time someone changes position, make a new populated frame from the previous one
plus that move. Every angle in that stretch comes from it, and every new take starts from the previous shot's actual last frame.

**Make the audience live the effect.** When a story has a perception effect, like forgetting or not seeing something, give the
viewer only what the character knows. Skip what happened past the line, the way the forgetter does, and let the evidence (her own
handwriting, the light changing) explain it later. The director's model is Severance, where Helly walks out of the exit and straight
back in.

### Tone

- Play dialogue comedy dry, with no score under the jokes. Concentrate sincerity in one stretch of the film.
- Play narrated comedy the other way. The narrator is the straight man, sincere and complete, over a continuous sincere score. The
  joke lives in the picture, about one per clip.
- Keep a contest's outcome uncertain until the final beat.

### Voices

**Cast the voices before you shoot anything.** Use the professional voices already recorded in the ElevenLabs Voice Library. You can
also *prompt* ElevenLabs for a new voice, but those almost always come out as one of about six prototype voices, so every film would
sound like the same small company of actors.

- Audition on a page that shows the character's face next to the players, and let the director pick.
- One plain read per candidate is enough.
- Then TTS the entire script. Retrofitting voices after the clips existed was the biggest time sink of the first film.

Section 5 has the details.

### The animatic

Cut an animatic before any video: every keyframe held for its exact cut window, the TTS dialogue on top, scratch music and ambience
underneath. A TTS line costs about 0.3 credits against about 24 for the clip it previews, and the build takes about two minutes. So
script, pacing and casting get fixed while every shot is still free to change.

- Build it from the same shot table the final assembler uses, so the two always match.
- Budget the script before recording. Narration runs about 13 characters per second, so a 10-minute film wants about 8,000
  characters. Show the director cut candidates when it runs over.
- Speed up narration that reads slow by 1.10–1.15x with `atempo`, and divide the shot holds by the same factor.
- For a Ken Burns push-in, copy `kenburns_vf()` from `tools/templates/make_animatic.py`.
- Count spoken words per minute of runtime, overall and per ten minutes, before the first build. A script adapted from prose
  keeps only the quoted lines, and narration turns into silent held frames. Dawn wants every held shot carried by dialogue or
  voiceover unless the silence is the point. Give each scene enough talk that we know who is where and why.

### Pilot, then batch

**Pilot about five clips and have the director review them before the rest.** Problems like dreamy slow motion, an off-model
character or a phantom narrator infect every clip the same way. Five clips catch them for a few dozen credits. Pick pilots that
cover the risks: one action shot, one dialogue shot, one effects shot.

- Use fast mode at 720p and below. It won a 20-pair blind test, faces included.
- Use std mode for any clip with an `--audio` reference, and for output above 720p.
- Roll once per shot, and re-roll only the shots that fail.
- Expect a clip to take three to five minutes. Much longer means another project is using the workspace's eight job slots.
- Run `tools/motion_score.py` to flag clips that came out nearly still. Judge the score by what the shot is meant to do.

### Assembly

The assembler is a small script that builds one ffmpeg graph from a list of cuts. Music and ambience are layers in the assembler.
Each clip carries only its own sound.

- Cut in silences (find them with `silencedetect=n=-32dB:d=0.35`).
- Use trims creatively: a splice for a cutaway, a tighter exchange, a repeated beat as a running gag.
- Bump the version number with every change, so the director never watches a file that changes under her.

More: [playbook_detail/making.md](playbook_detail/making.md)

## 2. Iterating

Iteration takes about five times as long as the first passes. A first pass takes about a day and a second about another day; the
notes rounds after that are where the film gets good. The best workflow is still an open question. This is what we've learned.

### What usually helps

- **Revert and delete first.** About 80% of the improvements to antimemetics were going back to an earlier take or deleting shots.
  The original take was already the pick of its batch, so a re-roll is usually worse (Fixing a shot, below).
- **Keep takes the director liked** until she asks to change them. A metric can flag a take; her ear decides.
- **Build straight notes straight into the next version.** Swaps, deletes, trims, mirrors and small music changes can't regress.
  Make them and list them. Save review pages for new takes that might regress, and for option sets she asked for.
- **Review by beats and delivery.** Think of a chapter as its main beats, and spend the effort on line reads, reactions and timing.
  Fix continuity where it distracts from a beat.
- **Talk through story-logic notes before building.** When a note is about confusion or the story's rules, outline the new beats in
  chat and agree on them first.
- **Make only the changes she asked for.** List anything a checker finds, and let her choose.
- **Pilot a style change on one episode.** Put a new title open, grade or pacing change on one episode with a before and after, and
  roll it out once she picks.
- **Storyboard a scene fresh when patching stops working.** If a scene is still bad after several rounds of shot-by-shot fixes, plan
  it again as a set piece from the source, and get approval before shooting.
- **Wait for the next model when a shot is mediocre.** Keep specs, frames and audio independent of the model, so a whole pass can be
  reshot cheaply later.

### Fixing a shot

**Expect retakes to regress.** A retake fixes the flaw you noted and breaks something else: a voice, a face, the camera. If a take is
95% there, trim it, dub it, or live with it. Keep every old take on disk in versioned folders, so any revert is a one-line edit.

**Treat a re-roll as a new performance.** When only the picture is wrong, keep the old voice: lift its audio onto the new picture,
use `video_edit`, or mirror or crop the old take. When a new performance is unavoidable, show old against new and let the director
pick.

**Extend a take she liked.** To add the beat after a moment she loved, use Seedance 2.5's native extension
(`--mode video_extension --extension_mode forward --video take.mp4`). It continues the clip seamlessly. To change one thing in a
liked take, use `--mode video_edit` ("keep everything, change only..."). Edit mode keeps the shot's layout, so to move things around,
make a new angle from the master.

**Use the cheapest fix that solves the note.** A trim is free, a dub about a third of a credit, a new frame a few credits, a retake
24–36. Before a retake, check whether the note is really a trim, dub or mix problem.

**After two failed rewordings, change what happens.** Restage the event, or move it off-screen.

**When a shot fails the same way twice, look at the start frame.** The frame wins over the prompt. A wrong prop, a missing speaker or
an impossible layout in the frame survives every re-roll, so fix the frame.

### Guarding against regressions

- **Keep checkpoints:** the versions people actually watched, like the YouTube upload and the friends screening. Compare every new
  version against them.
- **Show each round as changes only,** against the version she last watched, with each change keepable or revertible.
- **Put new candidates on the storyboard as a stack on their shot.** The current take stays the default until she picks "use this".
  Keep everything unapproved out of the latest cut.
- **Build releases approved-only** with `release.py`. Each shot keeps a checkpoint take or a take she approved, and falls back to the
  screening take otherwise.
- **Give every new frame four candidates, each from its own prompt.** Seeds of one prompt come out nearly identical, so vary the
  substance between the four: face and build, hair, wardrobe, light, layout. Make v1 the version closest to the script's own
  description, and the others deliberate departures from it. Tell her that order, or shuffle the order when she wants a blind pick.
  She picks from a contact sheet, and each pick also becomes an eval item.

### Getting notes

- **Storyboard notes.** She leaves per-shot notes and approvals on the storyboard page. They're saved on the server, so read them
  directly.
- **Live sessions.** For taste and timing, work through notes together and turn each one around in minutes. Take timing notes and
  make the call; a frame-level editing tool only invited perfectionist fiddling.
- **Group screenings.** Watching a whole cut with friends, then writing notes by hand, gives the best big-picture notes. Rooms love
  the occasional absurd blooper, so ask before fixing one they laughed at.
- **Batched rounds.** With the regression guards in place, a batch of notes across the whole film works well too.

### The review pages

| Page | What it does |
|---|---|
| Storyboard (`ep_page.py`) | Every shot in order with its clip, dialogue and how it was made. Notes, approvals, candidate stacks, play-all, and a version switcher. |
| Compare pages | The new version against each checkpoint. |
| Changes reel (`review/changes/make_changes.py`) | Only what changed since she last watched, with keep or revert per change. |
| Frame lab (`framelab.py`) | Edit a frame's prompt and references, roll several seeds, and mark the winner. |
| Release check (`release_check.py`) | Each shot that changed since the checkpoint, with its excerpt and her last note, to approve. |
| Contact sheets | Four candidates per beat, one prompt each, side by side (`holdout/_work/design/run2.py` + `make_page.py`). |

### Open questions

- How to fix a picture without re-rolling a performance she liked. `video_edit` and lifting the old audio help in some cases.
- How to catch continuity breaks automatically. Every model check so far has been near chance on her notes, so she watches.

More: [playbook_detail/iterating.md](playbook_detail/iterating.md)

## 3. Frames and references

Use Nano Banana 2.1 for images. gen.py uses it by default.

### Choosing references

- **Check everything a reference shows.** A reference brings its whole state along: who is in it, where they stand, what they hold,
  how dirty or bloody they are. The prompt can't override it. A summit ref with Marion at the edge made her float, and vault refs with
  Adam in them put Adam into the empty vault. Crop or swap whatever isn't true of the new shot.
- **Pass rooms in as pictures.** Attach the location's picture set (the empty room from several angles) plus the scene's populated
  master. Pass costume changes as pictures too, like Barsin's torn-shirt portrait.
- **Give every close-up face its own anchor in the job,** and name it in the prompt ("the seated man is the man in image 2").
  Seedance 2.0 takes up to 9 images, 2.5 up to 50. Run hand-written jobs through gen.py with `--cast`, which refuses a job whose
  anchors are missing.
- **Show a shape with a picture.** Nano Banana won't stretch or deform a body from words. A reference image of the shape, with "its
  body has EXACTLY the proportions of the black outline in the reference image", works first time. To keep one object the same across
  frames, make its approved frame an anchor.

### Writing frame prompts

- **Keep the character sheet to permanent identity:** age, face, hair, build. Whatever the sheet says gets performed in every shot.
  A sheet that said Adam holds his injured hand to his chest made him clutch it in every clip. Put expressions, injuries, props and
  changing outfits in the shots that need them.
- **Restate each character's full description in every frame prompt.** "The two boys" gets you same-age twins when the script has a
  nine-year-old and his teenage brother.
- **Write youth physically, and aim low.** A face ref carries its age. Write "as she looked twenty years earlier, 28: smooth unlined
  skin, fuller cheeks, no grey at all", and remove era-wrong props by name ("bare hands, no rings").
- **To aim a small creature or object at a person, put the camera directly behind it,** with the person beyond it in the same line
  of sight. Describe what the lens sees ("the rear of its shell nearest us, its head pointing away from us at him").
- **Give each set one fixed sentence** (walls, each fixture and its count, where the door is and whether it is shut) and repeat it
  word for word in every frame prompt for that room.
- **Spell out the hair of anyone seen from behind** in an over-the-shoulder shot. Nano Banana can paste one person's head onto the
  other's shoulders.

### New angles and edits

- **For a new angle on the same moment, give Nano Banana the previous frame and one sentence:** "The same moment as this image, now
  from the big bald man's own point of view. Keep everyone and everything where they are." `nano_banana_2_shots` makes nine angles
  from one picture.
- **Change the set first, then add the people.** Nano Banana makes minimal edits, so it can't reach a pose the reference rules out.
  If the bed sits high in the frame, Red can't sit on it with his face in view. Reframe the plate or turn the chair in an empty frame,
  check it, and add the people after. Or ask for a new photograph "of the same room as image 1".
- **Fix heights in pixels.** Measure both people, scale the wrong one about their feet to the right ratio, then do one clean-up edit. Prompts never fixed a height.
- **Name which people to keep.** "Remove everyone at the table except her and the two across from her" works. Counting ("keep four
  of them") fails. For a wrong crowd, start again from an emptier plate.

### Faces and scale

- **Keep the main face large in frame.** Distortion comes from the focal face being small. Frame tighter first. Rendering at 720p
  helps as a rescue, and so do faceless extras (helmets, backlight).
- **Describe tiny faces in words.** For a figure far too small for its anchor to help, leave the anchor off.
- **Show a giant's scale in an extreme wide,** with the people tiny. Closer framings shrink the giant toward human size.

### Cleanup

- **Crop letterbox bars.** Nano Banana adds thin black bars to some "cinematic" frames. Crop them with `amigara/debar.py`, which only
  treats matching dark bars on two opposite edges as letterbox.
- **Render readable text yourself,** full-frame as the screen itself. Give video models a blank screen.
- **After regenerating a frame, check the job's actual `--start-image`** path and timestamp. Projects keep frames in different
  folders.

More: [playbook_detail/frames.md](playbook_detail/frames.md)

## 4. Writing clip prompts

### Structure

A clip prompt is the action in ordered beats, the dialogue verbatim in quotes, and three blocks repeated word for word in every
prompt of the scene:
- **Wardrobe lock:** everyone in the shot head to toe, plus the set. Keep a face-only version for shots where the costume changes.
- **Voice lock:** the accent and delivery per speaker ("relaxed dry modern AMERICAN accent"), plus "there is no narrator and no
  voiceover; only characters visible on screen speak, lips moving".
- **Standard block:** photorealistic, natural real-time motion, no text or captions, everyone keeps exactly the reference faces and
  clothes, each character appears exactly once. For dialogue scenes, add that the location is otherwise completely empty.

### Motion and camera

**Get speed from active verbs.** Write "sprints", "bursts", "actions complete quickly". Keep "slow", "slowly", "gently" and "subtle"
out of the prompt entirely, even negated ("no slow motion"): the model reacts to the word itself and the whole clip goes dreamy.

**Move the camera by default,** for a reason, the way real crews do:
- follow a walker, or lead a runner;
- pan to whoever starts speaking;
- pan along a pointing arm to what it points at;
- push in on a face as its owner realizes something;
- pull back to reveal a place.

Rules for moves:
- Make a push-in track a character. It builds into the line and lands on the face as the line lands.
- Name at most the one move a scene needs. A multi-beat exchange with no camera line lets Seedance choose, and it chooses well.
- Hold still on purpose, for a held joke, a shock, or a text insert. Write "the camera does not move". The word "static" freezes
  the whole scene, people included.
- Turn two shots of the same person back to back into one clip with a push-in.

**Give a transformation a direction:** "begins at the fingertips, advances only toward the wrist; once turned it stays glass".

**Paint the moment before the event into the frame, and let the clip perform it.** A climax painted into the start frame stays
frozen.

**To repeat a gesture exactly,** pass the earlier clip with `--video` as a motion reference.

### Performance

- **Give every listener a reaction.** The person not speaking keeps their mouth closed, has one small reaction, and keeps their eyes
  on the speaker.
- **Describe behavior** ("both are laughing"). Mood words lose to the model's default stern face.
- **Say how long an expression lasts.** Faces fade to neutral within about four seconds, so write "keeps the grin from first frame to
  last".

### Words that cast, and words that turn into props

- **Mention only the people who should appear.** Every people-word can cast someone: "real child actors" in a style line put children
  in empty shots. Write "completely alone, no other people anywhere in frame" for empty locations and solo portraits. Include a
  character's lock text only in shots they're in.
- **Describe a picture as filling the frame.** "Painting" renders a framed painting on a wall. Write "filling the entire frame edge
  to edge, no frame, no mat".
- **Name a landmark by how it looks, not by a word with an everyday meaning.** "A colossal black stone" renders a boulder, even
  against a start image of an engraved monolith. Write "the sheer wall of black volcanic glass engraved with tiny rectangles".
- **Use American words for props.** Write "flashlight" ("torch" renders a burning brand) and "American car, steering wheel on the
  left". Grep every batch for "torch".
- **Describe distinguishing features.** A "distinguished villain" brief cast a real actor. Write "crooked once-broken nose,
  sandy-ginger hair".
- **Invent song lyrics.** Real lyrics are copyrighted, and the model can't render them anyway.

### Geometry and props

- **State geometry three ways:** the camera's position, the subject's side, and the direction of travel. "Two ADULT women, small only
  because they are far away." Pursuers twenty paces back, charging toward the camera.
- **Stage props so they can only be right.** A phone always faces the wrong way, so lay it flat on the table on speakerphone.

### Examples

**A whole exchange in one clip** (The Long Game, 12 s, Seedance 2.0). Seedance covered it itself, panning between the three kids:

> Deshawn pushes forward: 'I want to go first.' Milo, at the open panel: 'You should be a rapper. Or a DJ.' Cass: 'You could be a
> basketball player. Go pro.' Deshawn, already climbing into the white reclined chair and pulling the headset down over his eyes,
> supremely confident: 'Nah. I want to be an alpine skier. Light me up.'

followed by the wardrobe lock ("Cass is 17, white, lean, pale, short dark tousled hair, watchful grey eyes, wearing a plain
heather-grey t-shirt, dark slim jeans, white sneakers. Deshawn is 17, ...") and the standard block, with the start frame and all
three anchors attached.

**A coverage take** (Lake v16, 15 s, Seedance 2.0 std, silent). Every later dialogue clip in the scene started from one of its frames:

> A small open white fibreglass motorboat at anchor far from shore on a placid golden lake at low evening sun, dark forested hills far
> off. MARNESS, a big heavy old man of about seventy with iron-grey hair [...] kneels on one knee on a red tartan blanket at the BOW
> end on the LEFT, one big hand on the gunwale, turned to the right, looking DOWN at her; MARION, the petite woman of 49 [...] kneels
> on the deck toward the stern on the RIGHT, a small syringe in her hand, turned to the left, looking UP at him. Both stay exactly
> where they are the whole time and hold each other's gaze; neither looks at the camera; nobody speaks. This is ONE scene edited as
> five shots with hard cuts, all from THIS side of the boat, so Marness is always on the LEFT looking RIGHT and Marion is always on
> the RIGHT looking LEFT in every shot. SHOT 1: the wide two-shot exactly as in the start image. CUT TO SHOT 2: over Marness's RIGHT
> shoulder onto Marion [...]. CUT TO SHOT 3: over Marion's LEFT shoulder onto Marness [...]. CUT TO SHOT 4: a close-up of Marion
> [...]. CUT TO SHOT 5: a close-up of Marness [...]. The boat and everything on it never move and nothing is added [...]. Each
> person appears exactly once.

**Specific physical detail carries the emotion** (from the open-source
[seedance-2.0 skill](https://github.com/Emily2040/seedance-2.0/blob/main/references/prompt-examples.md), MIT):

> Character A stands in a narrow apartment hallway holding an unopened envelope sealed with a crooked green library-return sticker. A
> key enters the lock outside. She starts to tear the envelope, stops with the paper stretched between both thumbs, smooths the same
> creased corner flat twice, and tucks it behind her back before the lock turns. [...] Lighting: the warm ceiling practical flickers
> once while cool rain reflection holds on the wall. Sound: key scrape, paper crease, distant rain; hold the silence instead of
> adding music. End before the door opens, with her shoulders square and the envelope still hidden.

**On Seedance 2.5, direct every shot in full: about 500 words per clip.** Run it in `omni_reference` mode with the start frame
and the anchor sheets. The first four snail clips written this way all landed in one roll, cuts included, and the director called
them "a gigantic improvement over what we were doing with Antimemetics".
- Open with one sentence saying what the scene is, then the room lock.
- Per numbered shot: where the camera is, its one move and where the move ends, where each person looks, what each face does beat
  by beat, the line in quotes with how it is said, and the sounds.
- Write feelings as things a camera can see ("the grin drains away; he swallows"). A bare mood sentence can come out spoken aloud.
- Close with the wardrobe lock, the voice lock and the standard block, and name each reference ("the first reference image is the
  man reference sheet").

**For real coverage, write one 15 s take as numbered shots** (that repo's
[multishot grammar](https://github.com/Emily2040/seedance-2.0/blob/main/references/multishot-grammar.md)). Tested 2026-11-08 on four
antimemetics scenes; four or five cuts landed in every take, and the director found them "much more epic" than our single-shot clips.
- Each shot: "Shot 2: cut to [camera position and angle]", ONE camera move with an endpoint, the action with a plain feeling and one
  physical detail, then a lock line repeated word for word (light; each person's look; who is LEFT or RIGHT facing what; camera side).
- No seconds; Seedance 2.0 follows shot order. Four or five shots per 15 s, fewer with dialogue.
- Strongest for scale: an aerial crane-out as the last shot. Build it on a nine-angle sheet and attach the best panels as references
  ("cut to the angle in reference image 2").
- Small props still drift across cuts (glasses changed colour), and a creature without a reference gets redesigned per shot.

More: [playbook_detail/prompts.md](playbook_detail/prompts.md)

## 5. Dialogue and voices

### Casting

- **Cast from the Voice Library.** It's hundreds deep for every gender, age and accent. Library voices don't use up custom-voice
  slots. `antimemetics/make_library_auditions.py` searches, screens and levels the candidates.
- **Check the recording quality** on each actor's free preview. About 40% of library voices have room noise or a muffled mic, and a
  clone reproduces it in every line.
- **Design voices only for what the library lacks,** like creatures and extreme registers. Describe pitch and tempo, and the
  voice's resting state ("laid-back, casual"). Every adjective is taken literally and applies to every line. Add "clean close-mic
  studio recording".
- **Make child voices with `seed_audio`, from the child's face picture** (`--image`). It returns a child-pitched read; clone that
  read for every line. ElevenLabs voice design blocks child briefs, and the library has no real children.
- **Keep one voice sample per character per register** in `anchors/voice/`, and check each with `pitch_check.py`.

### Seedance or H3

| | MiniMax H3 | Seedance |
|---|---|---|
| Best at | close single-person acting | several people sharing a moving shot |
| Voice | its own, converted to the cast voice afterwards (`clip_speech.py`) | the cast voice, from one `--audio` ref per speaker |
| Cost | about 2 credits/s | about 4.5 credits/s (std) |
| Resolution | 2K | 720p |

- Use Seedance where people share the frame or the take runs continuously, and H3 for close performance.
- **Keep Seedance's own audio.** It's dramatically better on emotional takes. For neutral exposition, check its pitch against the cast
  voice.
- With several speakers, pass one `--audio` ref each and assign them by order in the prompt: "his voice matching the FIRST audio
  reference".
- Write each speaker's accent in every dialogue prompt. An audio ref fixes the voice, and Seedance drifts toward British on cocky or
  dramatic lines.
- Make H3 clips at least 5 seconds long. H3 fills a scripted pause with invented lines, so cut the take to the scripted words.

### Lines without a visible mouth

- **Give a line over a wide, an insert or an off-screen speaker its own performance:** shoot a throwaway close take of the line,
  convert it like any speech clip, and lay its audio over the shot.
- **Lay in TTS lines without v3 delivery brackets,** so they match the on-camera voice. To match the lower register of the converted
  on-camera lines, clone the character's on-camera voice, have the clone read the line, then convert it
  (`sub_lastfirstday/render_v7.py`).
- **Dub a different performance only where no mouth is visible.** Converting the clip's own speech works on screen.

### Voice conversion

- Convert only the words, and keep the take's own breaths between them. Converted breaths turn into a moan or a hiss.
- Voice every line that will be converted. A true whisper converts into gibberish.
- Transcribe the converted file. When it mangles a line, play the clip muted and lay the TTS over it, timed to the lips.
- Use speech-to-speech when the read was good and only the voice was wrong. It keeps the performance's rhythm. Use TTS when the read
  itself was the problem.

### Checking dialogue

- **Transcribe every clip against the script, both ways:** missing scripted words, and extra words nobody scripted. Seedance's typical
  failure is adding lines. Drop near-silent segments first (below about −45 dBFS), because Whisper invents words over silence.
- **Expect the director to catch** the wrong person speaking and mangled names.
- **Spell names phonetically and numbers in words** in every prompt that reaches a voice model ("SCP three one two five").
- **Splice within a take freely.** Splices between separate generations of one continuous scene show, so roll the whole take again.
- **After inserting a line,** delete the shot's old TTS files, because the later line numbers shift.
- **Try seed_audio for quick dub candidates** (about 0.3 credits). It often beats ElevenLabs, and it's the fallback when the
  ElevenLabs quota runs out. Check each seed_audio line for added sentences and silence.

Foreign-language films, song captions and the ElevenLabs commands are in the detail file.

More: [playbook_detail/voices.md](playbook_detail/voices.md)

## 6. Sound and music

**Set every level in LUFS.** Measure the speech anchor: the integrated loudness of the dialogue lines alone. Place music about 15 dB
under it and ambience about 16. Mixes that sound right run 18–22 dB under during dialogue.
- Duck the whole music and ambience bus under the dialogue with a sidechain compressor. It's the single biggest fix for music
  drowning lines.
- Measure each character's lines separately. TTS voices land at very different levels.
- Regenerate any bed that needs more than about 12 dB of gain. It's a failed generation.
- Copy `speech_anchor()` and the ducked mix from `tools/templates/make_animatic.py`.

**Keep ambience beds steady, quiet and dark.**
- Make one bed per location, as a 22-second loop of the one continuous sound the room makes: a hearth, wind, a fridge's hum.
- Use steady texture only. Ticking, dripping and chirping are what the director finds most distracting, and generators add them
  unasked, so check each new bed.
- Low-pass it steeply. ElevenLabs beds carry a shrill hiss around 8–9 kHz.
- Keep the floor under dialogue at −78 dBFS or below. The reference is 055's approved debrief. Listen on headphones.
- Where a clip's own sound is repetitive (surf, clicks), mute the clip and lay designed sound.

**Give impacts weight and room.** Build each hit with body (100–400 Hz) and a crack. Set it by peak, just under the limiter, and duck
everything else for its length. Judge it in the band a laptop plays (180–5,000 Hz), since the director reviews on laptop speakers.
Keep incidental foley like footsteps and breathing low.

**Spot the music to the cut.** In tension and horror, play the room under the talk, then short cues made to the exact span from the
build's timeline. Leave silence before a jump scare, and save full music for chases. A recurring motif at matching beats reads as
intentional scoring.
- Use ElevenLabs music (`POST /v1/music`) for cues of an exact length. Give each request a timeout and retries.
- Use Sonilo for longer beds. End every prompt with "instrumental only, no vocals". "Background ambience music" prompts sit under a
  scene better than "a song".
- Cut a montage on the music's bar accents.

**Re-render a pre-mixed stem after any timeline change** inside its span, then check that one known impact lands on its shot.

**Measure what can be measured.** Get levels and audibility from ebur128 and band energy, and words and timing from Whisper. Leave
accents and casting to the director's ear.

**Keep every segment's audio identical before concatenating:** the same sample rate and channel count, audio padded to the exact
video length, and the same video timebase. One stereo segment in a mono run plays the rest of the film at half speed. Probe every
segment first, then check sync at three points of the finished file.

More: [playbook_detail/sound.md](playbook_detail/sound.md)

## 7. Batches and money

- The workspace runs eight Seedance jobs at once across every session. gen.py shares the slots.
- Run batches through `tools/pool_run.py`. It skips finished shots, so running it again is the retry.
- Downscale references before a batch (1280 px frames, 1024 px anchors). Large PNGs fail when submitted together.
- Give every job its own prompt text, with the shot name in it. Jobs are matched by prompt, so a deliberate re-roll needs changed
  text ("(Take 2.)").
- Before resubmitting a failed job, check `higgsfield generate list`. It may have finished and billed.
- When the tail of a batch fails, check `higgsfield account status` first. It's usually credits.
- Put a `qc_hook.py` in the project folder to run QC on each clip as it lands. `fix.py <shot>` rolls candidates for one shot and
  installs the best.
- **Test every QC check on a broken input first.** A check that finds nothing on its first run may not be working.

**Costs.** An 8-second clip is about 12 credits in fast mode and 24 in std. An 11-minute film is about 2,000 credits of video, and a
15-shot retake round about 400. Frames and music are small by comparison. Subscription credits expire each cycle.

- Size dialogue clips from their TTS: total audio + 2.5 s + 0.8 s per speaker, up to the 15-second cap.
- Confirm the price of any new job type by running one and checking `account status` before and after. `generate cost` has been
  wrong by a factor of 370.

More: [playbook_detail/batches.md](playbook_detail/batches.md)

## 8. Sharing

### Masters

Build the master only after the director approves the cut, from an approved-only release (section 2). Encode it at 1440p from the
native clips (lanczos and a light unsharp, CRF about 16). YouTube gives 1440p uploads a much better bitrate, so the same footage
looks cleaner. Skip AI upscaling: it's expensive and only enlarges the glitches.

### YouTube

- Upload the files by hand in Studio. API uploads from an unaudited Google Cloud project get locked private.
- Set everything after the upload with the Data API (titles, descriptions, playlists, privacy). `yt.py` next to the antimemetics
  masters does this from an upload sheet.
- Mark "Altered content" as yes. For a CC BY-SA source, keep the standard license (YouTube only offers CC BY) and credit the source
  and its license in the description.
- Make a playlist per series in episode order, and an unlisted one for family and TV viewing.

### r/aivideo

The posts that win there run under 2:30 with a five-word joke or a cost-flex title, like "a $30 nature documentary about my dog".
- Put the hook (cost, time, open repo) in the title.
- Post on a US evening. Planet Spaniel started flat on a Sunday afternoon.
- Make frame 0 the thumbnail: one frame of the film's best image before the title card.
- Behind-the-scenes and process posts do well too.

### Festivals

The AI festival world is about 30–40 active festivals. Vet each one on its own page: real festivals have a venue, named people,
selective curation, and winners who describe screenings. Read a general festival's AI policy before paying. Festivals want a cut
under 10 minutes, the master, a trailer, stills, a poster, synopses, a bio and statement written by the director, and a one-page
production journal naming every AI tool. Keep one FilmFreeway project per cut.

More: [playbook_detail/sharing.md](playbook_detail/sharing.md)

## 9. Adapting an existing work

**Read the source before writing the treatment, and mark every invented line and beat.** Memory reconstructs structure and loses
texture, and invented material reads just as confidently. On Amigara, two minutes of reading overturned the whole spine.

**Turn telling into showing at treatment time.** For prose sources, pitch what we SEE happen in each scene. Play narration only over
documents and the narrator's own shots, and let anyone on screen speak for themselves. Turn narrator facts into dialogue with a
listener, and thoughts into something the character says aloud.

**Use the source's own dialogue** where it's well attested, and mark paraphrase as paraphrase. Keep adaptations of copyrighted works
local and gitignored.

More: [playbook_detail/adapting.md](playbook_detail/adapting.md)

## 10. Content filters

- **Test the real boundary with one cheap job.** A draft-mode, mute, 5-second Seedance job answers whether a frame passes. Non-sexual
  body horror and underwear pass. Name garments and add "fully covered".
- **Reword a false flag once or twice, then restage.** The filter reads prose.
- **On a bare "failed" status, test the reference images one at a time.** An anchor that drifted toward a celebrity's face fails every
  job it rides in. Regenerate it with distinguishing features.
- **On an image flag, try once with no reference.** If that passes, the reference was the trigger.
- **Re-encode a file** that has failed many times, since an identical file starts getting rejected automatically.
- **Use other models for what Seedance refuses.** H3 takes some shots Seedance refuses, and Seedance takes some H3 refuses. Kling
  3.0 makes a giant creature actually stride.

More: [playbook_detail/filters.md](playbook_detail/filters.md)

## 11. Setup

- Install the CLI with `npm i -g @higgsfield/cli`, then run `higgsfield auth login` and `higgsfield workspace set <id>`.
- Keep keys in `~/.elevenlabs_key` (and `~/.fal_key` for fal.ai's Seedance).
- Install Python 3.10+, ffmpeg and numpy, plus Whisper and demucs for dialogue QC.
- Skip Higgsfield "Unlimited". It covers only the web UI, and CLI jobs bill normal credits.

**With a new director,** they bring the accounts (Higgsfield with credits, ElevenLabs) and do the browser login and key pasting. Drive
everything else. Then ask what film they want: length, genre, tone, any story seed. Tell them two things up front:
- Prose turns into a talking-heads film unless it's restaged as action at treatment time.
- Every film has some bloopers. Their attention is best spent on story, casting and pacing.

**For a new film,** make its own folder. Write the treatment, then follow the order in section 1. Copy what you need from
`tools/templates/`. Run batches with `python3 ../tools/pool_run.py videos_v1.sh outputs/video1 7`, assemble with
`python3 ../tools/assemble.py film_spec.py`, and review on the storyboard page.

`gen.py` sits at the repo root, and the shared tools are in `tools/`. The public repo (github.com/dawndrain/movie-gen) excludes
media and adaptations of copyrighted sources. Add those to .gitignore before committing.

More: [playbook_detail/setup.md](playbook_detail/setup.md)
