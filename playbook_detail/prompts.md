# 4. Writing clip prompts: detail

The measurements, recipes and examples behind section 4 of [MOVIE_LESSONS.md](../MOVIE_LESSONS.md). Most of it is the playbook's full text from before the 2026-10-29 rewrite, kept word for word. When a rule is promoted into the playbook, its detail goes here.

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


## Full example prompts (2026-10-29)

**The Long Game a7_dibs** (`long_game/archive/videos_v3.sh`, 12 s, Seedance 2.0, start frame f_a6_panel.png, anchors deshawn, milo,
cass_17). Note its standard block still says "No slow motion unless stated", which the playbook now avoids.

    Deshawn pushes forward: 'I want to go first.' Milo, at the open panel: 'You should be a rapper. Or a DJ.' Cass: 'You could be a
    basketball player. Go pro.' Deshawn, already climbing into the white reclined chair and pulling the headset down over his eyes,
    supremely confident: 'Nah. I want to be an alpine skier. Light me up.'
    Wardrobe and character lock: Cass is 17, white, lean, pale, short dark tousled hair, watchful grey eyes, wearing a plain
    heather-grey t-shirt, dark slim jeans, white sneakers. Deshawn is 17, Black, very tall and long-limbed, expressive mobile face,
    buzzed hair, wearing an iridescent blue-and-orange patterned track jacket over a black tee, black joggers, chunky white high-tops.
    Milo is 17, white, compact, curly brown hair, thin wire-frame glasses, wearing an olive-green hoodie and blue jeans. The arcade is
    spotless and gleaming, polished near-black floor with clean neon reflections, magenta and cyan light, every cabinet in perfect
    repair; it is never dirty or grimy.
    Photorealistic, natural human motion and facial performance, correct anatomy and proportions. No slow motion unless stated. No
    text, captions or subtitles appearing anywhere. Characters keep exactly the same faces and clothes as in the reference images for
    the entire clip.

**Lake v16 coverage take** (`antimemetics/sub_lake/shoot_v16.py`, D_COVER; Seedance 2.0 std, 720p, 15 s, silent). It uses second
ranges ("SHOT 1 (0-3 s)"), which worked here although the seedance-2.0 skill repo reports that 2.0 keys on shot order, not seconds.
The full text, with the character constants filled in, is in that file.


## Seedance 2.5 directed shot lists (snail film, 2026-11-10)

- Job: `gen.py run --out ... --project snail --cast man -- seedance_2_5 --mode omni_reference --prompt ... --resolution 720p
  --duration 13 --start-image frames_jpg/03_mirror.jpg --image anchors_jpg/man.jpg --image anchors_jpg/whorl.jpg`. A start image is
  only accepted in `omni_reference` mode; plain `t2v` takes no media at all.
- Cost measured by balance: 336 cr for 48 s at 720p, 7 cr/s.
- Prompts and runner: `snail/clips_spec.py` (shared ROOM, MAN, HER, VOICE, STD lock blocks) and `snail/run_clips.py`.
- Worked example, the wish (13 s, three shots): shot 1 is the start frame, over his shoulder into a mirror; in the reflection his
  eyes slide to the door she left by, come back to his own face, and the grin drains; shot 2 a tight profile for the line; shot 3
  his hand sets the ornament on the table and the camera tilts down to it. Every beat arrived in order.
- A transformation: a "moment before" start frame, then "The ceramic itself becomes the snail. Nothing cracks, nothing breaks,
  nothing hatches, and no pieces fall", with the direction (centre of the spiral outward, then neck, then head) and "whatever has
  turned stays turned".
- The take for the wish spoke a stage direction ("all the joking has gone out of him"); keep such sentences as visible behaviour.
