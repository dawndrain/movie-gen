# Making movies with Higgsfield

What we've learned from making about ten films with Seedance 2.0, Nano Banana
Pro, Sonilo, and ElevenLabs. This is the playbook — deliberately the only one.
The dated per-project postmortems it was distilled from (war stories,
measurements, corrections) live in PROJECT_LOG.md; new lessons start there as
a dated entry and get promoted into a section here once they generalize.

## How a film gets made

Work in this order, and don't skip ahead to video.

Start with **anchors**: one Nano Banana portrait per recurring character, one
per age or era if they change, plus plates for the main locations. Characters
who appear in a single scene don't need anchors — just describe them in their
one frame. Then build **start frames**, one per scene, passing the anchors as
image references. The start frame matters more than the prompt: wardrobe, set
dressing, and any on-screen text mostly come from it, so problems in the frame
become problems in every clip shot from it.

**Cast the voices before you shoot anything.** Generate custom voices by
*prompting* ElevenLabs (voice design) rather than browsing its catalog — the
stock and searchable voices skew podcaster-generic, and the characterful ones
veer cartoonish (one candidate was inexplicably a pirate). Describe the voice
you want for each character, audition the results on an HTML page that shows
the character's face next to the audio players, and let the director pick; one
"base" read per candidate is enough — calm/drama delivery variants never
changed a casting decision. Then TTS the entire script. Retrofitting voices
with dubs after the clips existed was the single biggest time sink of the
first film. (Prompt-craft for designing the voices themselves is in the
Voices section below.)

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

## The laws

**Retakes regress randomly.** A retake reliably fixes the flaw you noted and
then breaks something you didn't — a voice, a face, the camera, extras
wandering in. If a take is 95% there, dub it, trim it, or live with it; a
slightly awkward dub of a good take usually beats a native retake. Keep every
old take on disk in versioned output folders, so any revert is a one-line edit.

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

Beyond the locks: describe behavior rather than emotion ("both are laughing",
not "cheerfully") because mood words lose to the model's default stern face —
and a stated expression sets only the START state: faces decay to neutral
over ~4 seconds ("her face falls"). To hold one, add a DURATION clause
("keeps the grin from first frame to last, never fades, never goes blank") —
fixed two chronic face-fall shots first try (2026-08-05);
give any directional composition an explicit axis ("oldest on the left").
Camera language: this guidance is about HOLDING the camera still — when
you actually want a camera move, give the explicit instruction ("the
camera tracks left with her", "pushes in to a close-up") and none of the
below applies; the original sin this rule descends from (Long Game-era
clips where the camera wandered of its own accord) is fixed by explicit
stillness language, not by banning movement words. To hold the camera
still, write "the camera does not move" — NEVER "locked-off static
camera": "static" is a stillness token like "slow" and drags the whole
SCENE static (measured A/B 2026-07-31: same prompt with the phrase
scored 0.88 on the motion meter, without it 4.02; three static-phrase
clips all sat under 1.0 through two action-language rewrites — though
the motion meter under-reads small movers, so verify "static" clips by
eye before re-rolling; one of that A/B's "frozen" clips was later found
to be moving). Omitting the camera line entirely gets the default drifty
push-in. To
repeat a signature gesture exactly, pass a previous clip with `--video` as a
motion reference. On-screen text always comes from the frame ("the text stays
exactly as in the start image") — asking Seedance to invent legible text gets
garble. Never use a real song's lyrics — copyright aside, the model can't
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
(2026-08-24). **Tiny faces** — anchor refs SCRAMBLE faces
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

Dubbing itself only works when the lips aren't visible: off-screen lines,
telepathy, recordings, mouthless creatures. Even speech-to-speech conversion
that preserves timing exactly still reads as off-sync on a visible mouth, so
on-camera dialogue has to be re-rendered with the right voice reference
instead. For surgical fixes there's a reliable recipe: TTS the whole sentence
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
transcript matcher can catch, which keep the pointed Gemini ear-pass
mandatory: WRONG SPEAKER (word-perfect line, wrong mouth) and mangled rare
words/names. And phoneticize hard names in every channel that reaches a
voice model — the clip-prompt path, not just TTS: a "Tk" that TTS was taught
to read as "Tee-Kay" came out of Seedance as "tea cake", and names leak from
action text into speech, so substitute across the whole prompt.

For song-lyric captions, trust Whisper's word times only in verses. In
repetitive sections (refrains, ooh-runs, repeated hooks) whisper-small
HALLUCINATES: it invents whole repeated verses that aren't sung, stretches
words across 20-second gaps, and stamps entire phrases at one zero-duration
timestamp (Lucky, 2026-07-25 — it conjured a second "cream of the crop"
verse and heard words in wordless vocal runs). Symptoms: identical from/to
times on consecutive words, or one word spanning 5+ seconds. Fix: re-time
those stretches with `listen.py` (Gemini) on 20-50s windows, asking for
per-line offsets — and when the two ears disagree, ask Gemini a pointed
yes/no question about the disputed words rather than a re-transcription.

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
changes the read; v2 has no such channel. And inserting a line into a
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
the room DOES make (a crackling hearth, wind at a leaded window, a ticking
clock) and mix it low instead. Then EQ
them (high-pass 100 Hz, low-pass 7 kHz, which also removes ElevenLabs' baked-in
high-frequency whine), crossfade-stitch to five minutes, and normalize.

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

And since none of us here have ears, `listen.py` sends any audio to Gemini —
but only ever ask it to FIND FAULTS or compare A vs B, never to rate quality.
Prompted adversarially it catches whines, wrong-content beds, and "this
sounds like tinnitus" that no meter shows; asked "is this good?" it calls
everything flawless, including a voice that was literally inaudible. Even its
fault reports pattern-complete: it once found a real whine (spectrum-verified,
a +18dB narrowband spike) and then claimed the same whine in beds that
measure clean. Treat its findings as leads and confirm with an FFT/ebur128
measurement before mass-applying a fix — audibility and level questions are
measurements, not listening questions. Accent verdicts are the same story:
Gemini passed a plainly British line as "General American" (twice, with
confident vowel-by-vowel analysis). Use it for transcripts, voice-presence,
and stutter checks; accents and casting-level judgments belong to the
director's ear, full stop.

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
what catches it is (a) probing channels/sample_rate on every segment
before concat — a one-line uniq check — and (b) pitch-matching a LATE
VO line extracted from the assembled film against its source mp3. When
the director and the Gemini ear-pass both describe the same audible
artifact ("slow-mo voice"), believe the artifact and localize it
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
