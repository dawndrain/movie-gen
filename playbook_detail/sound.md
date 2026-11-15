# 6. Sound and music: detail

The measurements, recipes and examples behind section 6 of [MOVIE_LESSONS.md](../MOVIE_LESSONS.md). Most of it is the playbook's full text from before the 2026-10-29 rewrite, kept word for word. When a rule is promoted into the playbook, its detail goes here.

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
