# 5. Dialogue and voices: detail

The measurements, recipes and examples behind section 5 of [MOVIE_LESSONS.md](../MOVIE_LESSONS.md). Most of it is the playbook's full text from before the 2026-10-29 rewrite, kept word for word. When a rule is promoted into the playbook, its detail goes here.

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
