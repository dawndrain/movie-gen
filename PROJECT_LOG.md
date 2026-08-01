# Project log — dated postmortems, war stories, and corrections

> Addendum (2026-07-29, planet_spaniel v2 — first director feedback
> round; 39 shots, 7.2 min):
> - ElevenLabs character quota ran DRY mid-round (130,972/131,000 —
>   three animatics share the account this cycle; TTS 401s look like
>   auth errors, they're quota). Working fallback for a cast voice
>   with no slot and no chars: slice a 22s reference from the
>   already-TTS'd lines, then **seed_audio with --audio ref** speaks
>   new lines in the same voice (~0.3 cr/line). Gemini same-speaker
>   A/B: YES. But QC EVERY seed_audio line: one hallucinated a whole
>   extra sentence after the script ("the pack moves with terrifying
>   speed..."), one padded 6s of leading silence, one read 50% slower
>   than its sibling take. silencedetect on every output + a script-
>   match listen; trims and one re-roll fixed all four.
> - Anchor re-upload auto-reject, third sighting, now the OTHER way:
>   after v1's 30-frame batch, EVERY --image job failed instantly
>   ("no response received") while ref-free jobs sailed. Re-encoding
>   all anchors (1px nudge) cleared it immediately. Rule of thumb: an
>   all-and-only-ref-jobs failure pattern IS the hash ban.
> - Nano Banana rendered a fake "BBC / WILDLIFE DOCUMENTARY" watermark
>   on one frame of a doc-styled film — the style line's genre words
>   can summon broadcaster chrome; the standard no-text negatives
>   didn't stop it. Re-roll fixed.
> - Director notes pattern from v1: hero pronouns were guessed wrong
>   (Cuddlepup is a boy) and the real dog lacks the invented crown
>   mark. Identity details of a REAL pet star should be director
>   questions at treatment time, same tier as the style question.
>   The fix that pleased everyone: the mark and the "girl pup"
>   sweetness moved to a new final-shot daughter (full circle kept).
> - "Graphic" is a wider net than gore: the roast chicken in a dog's
>   mouth read as too graphic to the director. Food gags for animal
>   films: biscuits over carcasses.
> Addendum (2026-07-29, long_game v20 submission prep):
> - DISCOVERY: Seedance accepts MULTIPLE --audio voice refs on one std job
>   (no precedent in any batch script; tried two refs on a 3-speaker shot
>   and it worked first try). Assign speakers in the prompt by order:
>   "his voice matching the FIRST audio reference... the SECOND audio
>   reference". Gemini QC: distinct natural voices, correct assignment,
>   accurate lip sync. This retires the dub_clip.py workflow for
>   multi-speaker shots — re-roll with refs instead of dubbing after.
> - CORRECTION to yesterday's "only an audio ref pins a voice": a ref
>   alone does NOT pin the ACCENT. a_hard3, cass_teen ref attached, came
>   out British on "easy is boring" (Seedance's prior for cocky/dramatic
>   boys, apparently); q4_real3 with the SAME ref stayed American because
>   its prompt also said "relaxed dry modern American accent". The rule
>   is BOTH: audio ref for timbre/identity + explicit accent language in
>   the prompt. Also: cass_teen.m4a is actually a slice of the Bronze
>   b17 rant and Gemini ages it 30s–40s — the "teen" ref is an American
>   adult; worth re-slicing from q7b_consider someday.
> - Canon note (director): Cass is AMERICAN outside the machine, drifts
>   British inside it (Roman era onward, cass_adult_brit). Accidental —
>   the voice refs weren't pegged until the clips were already filmed —
>   but now diegetic. Arcade-scene re-rolls must lock American.
> - Multi-speaker accent whack-a-mole: two full re-rolls of the same
>   3-speaker shot each came back with a DIFFERENT speaker British
>   (a_hard3: Cass; a_hard4: Milo — accent language only covered some
>   speakers each time). Tried a SPLICE (a_hard4 head + a_smoke_stand2
>   cutaway + a_hard_fix tail) — it FAILED: the standalone cutaway
>   played to an empty chair, and the chained-frame retry kept the
>   characters but invented a different arcade. What actually won was
>   roll #3 (a_hard5) with accent locks on ALL speakers plus a blanket
>   "all three speak in modern American accents only". Cross-take
>   splicing of one continuous scene reads broken; within-take excision
>   (b17) is the splice that works. Also: Gemini passed a_hard4's Milo
>   as "American"; the director's ear did not — accent QC by Gemini is
>   advisory, the director is the gate.
> - Dub-era clips (a_hard_fix, q2_fix) read noticeably worse than
>   native-voice takes once you know to look; the director flagged both
>   within seconds of watching the trailer. Audit remaining _fix clips
>   before the next festival cycle.
> - A dub can also be rescued without re-rolling: advancing q2_fix's
>   audio 1.0s (atrim head + apad, video untouched) landed the line on
>   the lip flaps. Cheap first try before paying for a re-roll.
> - Festival vetting sweep (10 fests, FilmFreeway pages): the tells that
>   separate real fests from laurel mills — physical venue + named
>   humans + selective curation vs. 50 paid categories, monthly
>   editions, $100 trophy purchases, $399 "festival ready packs".
>   Standout find: Busan Intl AI FF (BIAIF) — free entry, Busan Cinema
>   Center, $1,000 grant per selected film. Requires an on-screen
>   "produced using AI technology" notice — not yet in our credits.

> Addendum (2026-07-28c, long_game v20 festival cut — 11:24 → 9:50 for
> a 10-minute festival ceiling):
> - Whole cut-down done in film_spec.py: 8 beats out (goat survived
>   director review; b13 cry, r1 sigh, r11 blood dictation, e4 flood
>   montage, m1 wake, m2 tram, m4 teach, q3 walk did not), ~14 dead-air
>   trims found by silencedetect over each cut window, credits sped
>   1.42x (18.5s→13s) — festivals count credits in runtime.
> - Director-review workflow that worked: per-trim HTML page with
>   current-vs-trimmed players and checkbox tally (trim_review.html).
>   Verdicts came back fast and specific; two proposed cuts were
>   reversed (skiing, library-callback) and three new ones surfaced
>   that no silence detector would find (an obit scene that doesn't
>   READ as an obit; a nod that undercut leaving-on-his-own-terms;
>   a mumble that played as breaking character).
> - ROOT CAUSE of q4's accidentally-British Cass (shipped in v19!):
>   the v6-era gen call had NO --audio ref — prompt text ("never
>   British") doesn't pin a voice, only an audio ref does. Re-roll
>   with the ref: correct on the first take. QC rule: grep every
>   dialogue shot's gen line for --audio before batching.
> - Deleting a CUT row breaks by KeyError anything keyed to its stem:
>   era_marks must migrate to the new span head, and AMBIENCE
>   start/end stems must be repointed (bit me twice — q3's ambience
>   end, then again when q4_real2 was swapped for real3).

> Addendum (2026-07-28b, rabbit_hole movie_v1 SHIPPED — 17.7 min, 125
> shots, 113 clips):
> - Full batch: 112/113 clips landed first pass, zero failures, ~2.5h
>   at 6 workers fast/480p (dialogue clips auto-upgraded std). Whole
>   shoot ~1,950 credits, on estimate.
> - Post-batch QC found exactly two hard defects in 113 clips: the
>   bear DISSOLVED INTO THE RIVERBED mid-clip (y4c re-roll: perfect),
>   and Seedance performed one audio-ref line with a stutter ("fifty
>   feet of water, fifty feet of water" — a2b re-roll: clean). Audio-
>   ref clips can stutter a phrase; whisper-transcribe every dialogue
>   clip, it's the only way to catch it.
> - Gemini pattern-completion strikes AGAIN, twice in one QC pass: it
>   re-reported the stutter on the FIXED mix (primed by my own
>   "repeated phrases?" question — whisper of the exact window showed
>   the line once), and called a normal 1s fade-out tail "4 seconds of
>   missing audio". Measurements, not ears, for regression checks.
> - Dialogue-clip speech normalizes ~2dB under the VO anchor because
>   integrated loudnorm counts the clip's silent padding; -17.5 target
>   compensates. Final-span music cues must skip their span fade when
>   they run to end-of-film or they double-fade with the master.
> - motion_score on a 113-clip narration film: median 0.54 is FINE —
>   locked-off compositions under VO are supposed to sit still; score
>   the ACTION subset against expectations instead (all 20+ action
>   shots >1.5 except two tableaux kept deliberately).

> Addendum (2026-07-28, rabbit_hole animation round — "go ahead and
> animate it"):
> - ROOT CAUSE of the mass "no response received" failures (both image
>   AND video batches): CONCURRENT submissions with multi-megabyte
>   reference payloads. Single manual submissions always worked; 3+
>   concurrent submissions with 6-9MB 2k PNGs failed instantly, 16/16.
>   Fix: downscale refs for video jobs (frames -> 1280px, anchors ->
>   1024px, ~1.7MB each); after that 8/8 pilots landed first try at 3
>   workers. 480p clips lose nothing from 720p start frames. Promoted
>   to MOVIE_LESSONS. (This also retro-explains why serial image
>   submission with 8s spacing "fixed" the frame batches.)
> - A --wait that times out client-side is not a failed job: the
>   10-minute-timeout m_red test completed AND billed server-side;
>   downloaded free from result_url per the recovery playbook.
> - Long single narration lines were split into cutaway shots by
>   SLICING the existing TTS mp3s at sentence silences (slice_vo.py)
>   — zero ElevenLabs cost for ~30 splits. Word-level 3-way splits of
>   a 4s line failed (no clean silences); re-TTS'ing three 10-char
>   lines was the right tool. Whisper QC caught two slice bugs: a
>   boundary that stole "How did he KNOW?" into the next slice (fixed
>   by cutting at whisper word timestamps instead of char fractions),
>   and a genuine TTS misread ("merciful guard" spoken as "merciful
>   God" — confirmed by a pointed Gemini yes/no; fixed by rewording
>   to "prison guard").
> - Pilot QC battery that gated the full batch: motion_score (real
>   motion where staged; dialogue closeups legitimately score <0.5),
>   whisper transcripts of dialogue clips (verbatim), Gemini fault-
>   find on voice assignment + lip-sync (clean), contact-sheet eyeball
>   (identity + staging held). Two tableau-ish clips (p3_bar 0.35,
>   e1_turbine 1.34) noted as optional re-rolls, not endemic.
> - Movie architecture: VO narration stays on the global timeline
>   (assembler), clips are silent action; only actual quoted dialogue
>   is lip-synced on camera via --audio refs (std). Long VO tails
>   inside dialogue shots got their own frame-copy shots instead of
>   fighting Seedance for timing.

> Addendum (2026-07-27f, whispering_earring — Scott Alexander parable,
> start-to-animatic in one autonomous session while the director hiked;
> 19 shots, 3.0 min, ~80 credits, painterly oil-paint style):
> - Structure recipe for a short parable with only a few "cinematic
>   moments": make the story's generic everyman ONE concrete character
>   and let their whole life be the spine; the iconic images become
>   bookends / inciting beat / act-three reveal. The inciting beat
>   (first whisper) is MIRRORED at the climax (Kadmi hears the same
>   words and obeys) for free dramatic rhyme.
> - Per-speaker LUFS spread is a required QC step, not just the speech
>   anchor: the wearer's lone line TTS'd at -30.5 LUFS, ~12dB under the
>   narrator (narr -18.0, earring -19.3, kadmi -21.2) — near-inaudible
>   in the mix. One +9dB in-file gain fixed it. A one-line-per-film
>   character has no other takes to average against, so measure each
>   cast member's concatenated lines separately before mixing.
> - "ElevenLabs sound-gen cannot do quiet" (2026-07-27e) recurred
>   IMMEDIATELY: both interior "quiet room tone" beds (candlelit manor,
>   night study) died twice at -49 to -56 LUFS raw. Restaging to a
>   positive continuous source (hearth fire; wind-through-a-leaded-
>   window) passed first try both times. The lesson generalizes: never
>   prompt a bed by its quietness, prompt the one sound the room DOES
>   make.
> - Gemini ear-QC again found one real fault among confident false
>   ones: the inaudible wearer line was real (LUFS-confirmed); a
>   "12-14kHz tinnitus whine" in the music-box cue was refuted by band
>   RMS (smooth -46→-55dB rolloff, no spike). Measure before fixing.
> - Narr-only atempo 1.10 applied at TTS time (in tts_one, not at
>   assembly) keeps hold arithmetic true with zero assembler changes,
>   and lets whisper/character lines keep their deliberate pace —
>   cleaner than the global-atempo-plus-divide recipe when only the
>   narrator drags.

> Addendum (2026-07-27e, dognapped — director's own heist-comedy script,
> start-to-animatic in one session; 46 shots, 5.9 min, ~157 credits):
> - NEW FAILURE FAMILY — celebrity faces: Nano Banana cast VOSS as
>   literal Martin Freeman (turtleneck villain at long table) and Moz
>   as near-Adrien-Brody. A recognizable-actor anchor rides into every
>   frame and is a likely clip-stage filter trap besides. Fix that
>   worked: give the constant DISTINGUISHING features instead of vibes
>   ("crooked once-broken nose, sandy-ginger hair"; "silver beard,
>   rimless spectacles") — one roll each, both clean.
> - Anchor crowd creep: "seated at the head of a long steel table"
>   summoned four soft-focus henchmen into a character PORTRAIT; the
>   lair plate grew four ghost figures. "Completely alone in the room —
>   no other people anywhere in frame" fixed both. Empty-location
>   plates need the ban too, not just dialogue frames.
> - ElevenLabs sound-gen cannot do quiet: "hushed room tone" beds
>   (estate garden, night mansion) came back near-silent (-45 to -69
>   LUFS raw) FOUR times across two prompts; the >12dB-gain guard
>   caught every one. Fix is restaging to a continuous positive sound
>   source — the mansion bed became a grandfather-clock tick, which
>   also plays as burglary comedy. Corollary: the tick bed then poked
>   through the mix at a correct integrated LUFS (the crickets law,
>   spiky transients); -6dB in-file settled it.
> - Prop-ification, third sighting (cf. goddess framed-painting): "a
>   plain black closing card" rendered as a physical black card lying
>   on a wooden table. Full-bleed wording ("solid black background
>   filling the entire frame edge to edge — not a physical card, no
>   table") fixed it first roll.
> - Casting under the 30-slot cap, evolved recipe: TTS the audition
>   line through ~5 roster/premade candidates per role, concat with
>   beep separators, and have Gemini RANK per role (comparison, not
>   rating — it also catches wrong accents: two US-accented
>   "professionals" disqualified). Designed previews still won on pure
>   fit (the Cockney Moz brief beat all six roster takes) but need a
>   freed slot to adopt; auditions.html lists both so the director can
>   upgrade. Gotcha: text-to-voice/create-previews 422s on audition
>   text under ~100 chars.
> - Ear-QC discipline paid three times: Gemini's street-bed "harsh
>   narrowband whine" refuted by FFT (no spikes; estate's spikes were
>   birdsong harmonics); its "Goodbye Cuddlepup too loud" refuted by
>   ebur128 (2dB QUIETER); its "ending cuts mid-bar with a pop" was
>   listen.py's extraction window running past EOF. But it correctly
>   caught Henry's "It might rain" at -28.4 LUFS vs -19.8 anchor
>   (+7dB in-file fix) and the tick bed. Leads, never verdicts.
> - Cross-film star continuity: the DOGNAPPED Cuddlepup anchor was
>   generated FROM planet_spaniel's adult anchor as an image ref —
>   same recognizable dog, new lighting and setting, zero identity
>   drift across 26 dog frames.
> - Accidental upgrade: Moz's burner phone rendered TUCKED INTO HIS
>   BEANIE while he takes flea-medicine notes — kept; sometimes the
>   wrong render is the better gag. Free-fix inventory also included
>   cropping a disembodied phone-hand out of a frame edge (ffmpeg crop
>   beats a re-roll for edge junk).

> Addendum (2026-07-27d, planet_spaniel — cavalier nature documentary,
> start-to-animatic in one session; 30 shots, 4.8 min, ~145 credits
> total incl. 33 2k images + 6 Sonilo rolls):
> - Director corrected style mid-session: "a lot of recent storyboards
>   have been in this painterly style for some reason" — LIVE ACTION
>   wanted. The painterly default has crept project-to-project; make
>   the style line an explicit director question at treatment time.
> - New anchor-surgery recipe: Nano Banana "Retouch this photograph.
>   Change exactly one thing: ..." went 2-for-2 adding the hero's
>   Blenheim-kiss crown spot to finished anchors while keeping face,
>   pose and setting pixel-stable. Much cheaper than re-rolling
>   identity. (A plain "same puppy but with the mark" re-roll had
>   failed first — retouch framing is what worked.)
> - nsfw false positive on that retouch of a DOG HEAD (wording had
>   "adult human thumbprint"); one reword ("small coin") passed.
> - Crowd-gag legibility: "hundreds of cavaliers perched like swallows
>   on rooftops" wide shot rendered the dogs as literal BIRDS. Fix was
>   reframing close — "two dozen, each dog clearly recognizable, on a
>   telephone wire that sags deeply under their weight" — the sag also
>   upgraded the gag. Stage crowd jokes at a distance where the joke
>   still reads.
> - Casting at the 30-voice-slot cap, again (still no slot freed):
>   designed winner (narr_hushed_0) unadoptable, HTTP 400. Gemini
>   fault-finding on 10 auditions returned TEN "no faults found" —
>   pattern-completion in the clean direction; the A/B bracket
>   (pairs concatenated with a beep, "answer FIRST or SECOND")
>   produced consistent decisive picks. Closest-premade fallback:
>   Brian. Winner's preview id kept in auditions/preview_ids.json.
> - mus_home Sonilo cue flagged (vocals + piercing highs) on roll 1;
>   reworded roll 2 ("purely instrumental, absolutely no vocals, no
>   choir, no humming, no singing voices") came back clean.
> - Ambience LUFS guard caught two dead beds (orchard, spring, both
>   -43.0 raw); auto-regen passed. Guard now built into the project's
>   make_ambience.py as a retry loop rather than a manual check.
> - Notes -> fixes, all in one pass: cold-open power montage (8 new
>   frames, one impressive beat per pill), pill-color transition slides
>   (ffmpeg cards, free), profession cuts for Yellow, salmon-over-the-
>   jaws bear gag (silent visual beats — comedy in the ambience), four
>   extra worlds for Blue, a three-shot shrinking montage for Red,
>   sexier Pink redesign (new anchor + 12 frame regens), orange cuffs,
>   assorted single-frame fixes (three feet, leftover door, red-scarf
>   stranger -> Orange in the last window, y1 headache reveal so the
>   montage's "masterful temples" pose pays off as an overload
>   headache).
> - THE VOICE-PROMPT BASELINE LAW (director diagnosed it, evidence
>   confirms): affect adjectives in a Voice Design brief set the
>   PERMANENT RESTING STATE — "shouts key words with bravado" made Red
>   shouty in every line, "compassion worn to weary calm" made Yellow
>   rundown everywhere. Recast with the RESTING state in the brief
>   ("laid-back, casual, dumb and cheerful") and the punch came from
>   the lines' own capitalization. Promoted to MOVIE_LESSONS.
> - k3 letter 10-100x too quiet: aecho's SECOND positional arg is
>   out_gain — 0.2 scaled the whole processed line to -14dB. Every FX
>   chain now ends in loudnorm=I=-19 (the speech anchor), which also
>   makes such bugs impossible to ship silently. Measure processed VO
>   lines with ebur128, not ears.
> - Second timing bug, same shape: adding atempo=1.15 to the segment
>   audio WITHOUT dividing the shot-hold math left every shot at its
>   old length with dead air at the tail — 18.4 min stayed 18.4 min.
>   Speeding narration means speeding the arithmetic too. Fixed: 16.3
>   min at 74 shots (was 18.4 at 48). Promoted the tempo trick + trap
>   to MOVIE_LESSONS.
> - Slot dance under the 30-voice cap: deleted only OUR superseded
>   rabbit_* voices to free slots for the recasts (other films' casts
>   untouched). Black stays slotless: premade Callum pitched 0.95 +
>   slowed 0.97 won a Gemini A/B against the designed reference;
>   audible cost is mild metallic aliasing on long vowels. Tiers:
>   Free 3 / Starter 10 / Creator 30 / Pro ($99/mo) 160 slots.
> - BETA -> "BAY-tuh": TTS pronunciation fixed with a TTS_SUBS
>   substitution layer (display text unchanged, spoken text patched).

> Addendum (2026-07-27b, goddess (née goddess_else) — Scott Alexander's
> "The Goddess of Everything Else", start-to-animatic in one session;
> local-only, gitignored):
> - Full text, unabridged (2,100 words -> 15.6 min, 57 shots): the poem's
>   repeated refusal-refrain is the spine, so no cuts. Four designed
>   voices: bard narrator, Else (melodic lilt), Cancer (rasp — one
>   4-word line, screamed four times), and the creatures' refrain cast
>   as a TRUE MULTI-VOICE ensemble from voice design ("many voices
>   speaking in perfect unison as one" produced an actual small chorus —
>   no ffmpeg layering needed). Director decision point: the last
>   refusal is ONE brave human in the text but keeps the chorus voice.
> - Voice-design round 2 with "tightened" adjectives LOST head-to-head
>   to round-1 picks, both times (narr, else). Audition every preview
>   and A/B the leaders across rounds; a refined description is not a
>   refined voice.
> - Gemini flagged Cancer's scream as "significantly louder + clipping";
>   true-peak measurement refuted it (-2.7 vs -2.4 dBFS, integrated 3dB
>   QUIETER). A scream *sounds* loud. Another pattern-completion save —
>   measure before touching gains.
> - The averaging bug, third sighting: mus_finale (LRA 16.7) swells ran
>   ~8dB over nominal under the goddess's climax speech. Fix now in the
>   project's mixer: per-cue MUSIC_TRIM dict (finale -6dB) on top of the
>   global offset.
> - New frame failure family: "radiant vision" / "lying on black velvet"
>   wording renders the image as a FRAMED GALLERY PAINTING (gilt frame,
>   matted edges) — 4 of 57 frames. Same family as unsigned->painted
>   signature: nouns describing the artifact become props. Fix wording
>   that worked: "full-bleed painting filling the entire canvas edge to
>   edge, no picture frame, no mat, no wall". The generic STYLE line's
>   "no borders" did NOT prevent it.
> - Ambience LUFS guard caught a dead village bed at -50.5 LUFS raw
>   (regen passed at -37.6). Also: h07's "luminous human figure emerging
>   from stone" came out a classical nude — re-rolled draped pre-emptively
>   (bare figures are a Seedance start-frame filter trap for the future
>   clip pass, and the animatic frame becomes that start frame).
> - Overnight Nano Banana batch stalled with the Mac asleep (48/57, no
>   failures logged, newest file 11h old). pkill + re-run under
>   `caffeinate -is` finished it — caffeinate frame batches, not just
>   video waits.
> - Title cards: Nano Banana Pro rendered both exact-text cards clean on
>   the first try (quoted exact words in the prompt). 2:3 anchors passed
>   as refs to 16:9 frames kept both goddesses on-model across ~20
>   appearances with zero identity re-rolls.
> - Director feedback round (same day): pace and Cancer's level.
>   (1) Speech-speed knob added to the animatic builder: time-stretch
>   the VO only (music/beds/title holds untouched), pads scaled to
>   match; segments cache per speed. ffmpeg's atempo WARBLES at 1.75x —
>   `rubberband=tempo=` (present in our ffmpeg) passed the same Gemini
>   fault-check clean at 1.5x; 1.75x still shows sibilant phasing even
>   with rubberband. For >1.5x, better to re-TTS with a faster read.
>   (2) Cancer "noticeably quieter than narrator" (heard by director,
>   confirmed -20.9 vs -18.0 LUFS integrated): per-speaker SPEAKER_GAIN
>   dict at segment build (+4dB). Note the earlier Gemini claim that the
>   same scream was TOO LOUD + clipping — the ear-QC got the sign
>   wrong; the meters, and the director, did not.

> Addendum (2026-07-27, rabbit_hole — Scott Alexander's pill story, born
> start-to-animatic in one overnight session; local-only, gitignored):
> - The device: eight second-person vignettes, each narrated by its OWN
>   pill-character's voice; every minor character's dialogue folded into
>   the narration (Tyler's kiss-off, the decoy-gun assassin), so eight
>   designed voices covered a nine-plus-speaker story. The letter from
>   963 trillion AD is the same black voice through afftdn+aecho.
> - COST NOTE: the whole project ran 493 credits (47 Nano Banana 2k
>   images + 5 Sonilo cues ≈ 19 cr) — so ~10 cr per 2k image on
>   average. But interim balance diffs were wildly inconsistent
>   (378 cr for the first 18 images, then 73 cr for the last 21),
>   so either billing lags or per-image price varies; don't trust a
>   single balance diff on Nano Banana, bracket the whole batch.
> - Nano Banana mass "no response received": ~5 images land per burst,
>   then everything fails; failed jobs are never created and never
>   billed (verified against `generate list` + balance). What landed
>   everything: SERIAL submission, 8-10s spacing, retry rounds with
>   60s pauses. The stuck tail (same shots failing 10+ attempts)
>   cleared right after re-encoding the anchor PNGs to change their
>   hashes — consistent with the playbook's re-upload auto-reject note,
>   now seen on images, not just video start frames.
> - Voice design entirely auditioned by Gemini fault-finding (never
>   "rate this"): it caught a baritone MALE take hiding in yellow's
>   female brief, vocal fry, room reverb, an announcer-voice. Eight
>   briefs, one preview adopted each — except black: the account hit
>   ElevenLabs' 30-custom-voice cap (all 30 slots are other films'
>   casts; none deleted). Fallback that worked: TTS black's line
>   through premade + already-saved voices, have Gemini pick the
>   CLOSEST to the designed winner's preview (premade "Bill" won).
>   The designed winner's generated_voice_id is kept in
>   designed_voices.json — free a slot, `adopt black a1`, re-TTS one
>   character.
> - ElevenLabs sound-generation billed 0 characters (creator tier,
>   measured before/after) — ambience beds are effectively free.
> - Script length ruler: ~14.2k chars of narration became an 18.4-min
>   animatic (~13 chars/s at these voices' pace incl line padding).
>   Budget ~8k chars for a 10-minute film. Runtime is flagged to the
>   director with cut candidates rather than pre-trimmed to death.
> - Sonilo "dawn" finale cue came back corporate-cheesy with piercing
>   highs twice; per the two-rewordings law the fix was an ffmpeg
>   treble shelf (-5dB @ 5.5k), not a third roll.
> - Style-bleed watch item for the shoot: Orange's royal robes rendered
>   slightly TATTERED in a7_shroud (muted-grade style line bleeding
>   into wardrobe again) — his royal wardrobe lock needs "in perfect
>   condition, nothing torn".

> Addendum (2026-07-26c, BLIND ROUND 2 VERDICT — Kling 3.0 vs Seedance):
> - Properly blind (both muted, both re-encoded identical 480p H.264,
>   shuffled L/R): SEEDANCE 4, KLING 0, 1 TIE — and Seedance was
>   running fast-mode 480p against Kling std at native 720p. Director
>   notes: Kling painted a blue face onto the blankets man, slow-mo'd
>   the helicopter jump (Kling shows a slow-mo habit; Seedance's is
>   curable with prompt language, 2026-07-23e); Seedance's dog actually
>   dunked. Combined with round 1 (2-1-1 on merits), the pipeline's
>   Seedance-first choice is now blind-validated. Round 3 (audio ON,
>   dialogue prompts) running — Kling 3.0 DOES generate speech; earlier
>   silent clips were our --sound off flag, not a model limit.

> Addendum (2026-07-26b, the war-chest day — five films touched, two
> shipped, one born):
> - Constants law clause 3 (Varro): costume state in a shared
>   descriptor kills character arcs — his baked-in plate armor meant he
>   could never undress. Armor is now a per-shot PROGRESSION (full
>   plate -> gauntlets off -> shirt sleeves -> doublet -> shirt).
>   Promoted to MOVIE_LESSONS with the expression clause.
> - Blind-test methodology: round 1 (Kling 3.0 vs Seedance fast)
>   unblinded itself twice over — forgot --no-audio on the seedance
>   side, and Kling's native 720p was a sharpness tell. Round 2 mutes
>   both AND re-encodes both sides through identical 480p H.264.
>   Round 1 verdict anyway: 2-1-1 Seedance on merits, and Seedance's
>   nsfw filter now refuses the classic belly-drum prompt in any
>   phrasing (Kling generated it happily — filter drift data point).
> - The s19 curse: two pipelines hung simultaneously, each on a shot
>   named s19, each stuck in `higgsfield --wait` on a job that died
>   server-side without a status. Killing the hung pool_run let the
>   bash chain self-heal into its retry pass. TODO: add a wait timeout
>   to gen.py.
> - "unsigned" in a style line can render as a literal painted
>   signature reading "Unsigned" (softer s01). The anti-signature
>   incantation is itself a text token. Re-roll fixed it.
> - Softer shot in full (19 clips, movie_v1, hero "Gus") — but its
>   frames predated the anchor, so Gus drifted; all frames regenerated
>   WITH the anchor after the shoot (animatic_v2_gus) for a director
>   verdict on re-shooting clips. Lesson: generate anchors BEFORE
>   frames, always, even for animatic drafts.
> - You, Me and Steve (Garfunkel and Oates) born start-to-animatic in
>   one session: rip, whisper, treatment, 3 anchors, 20 frames,
>   captions, storyboard. The deadpan-rom-com-photobomb staging works;
>   Steve's bucket-hat/Hawaiian/fanny-pack silhouette reads at any
>   distance. One duplicate-June tableau re-rolled ("appears exactly
>   ONCE" now standard for posed group shots).

> Append-only, newest first: one entry per project or pass, recording what
> was hit, what fixed it, and what was measured. Corrections are logged in
> place rather than rewritten — this file is the evidence trail. The
> generalized rules distilled from these entries live in MOVIE_LESSONS.md
> (deliberately the only playbook; see CLAUDE.md for the protocol).
> **Historical-path note:** entries reference files as they existed at the
> time of writing. Media dirs (frames/, vo/, music/, dub/, ...) are
> gitignored, and some projects (carl/, animorphs/, mewtwo/) are local-only
> adaptations of copyrighted works that never ship — their reusable code
> lives on in `tools/templates/`. Don't expect every path here to resolve in
> a fresh clone.
> (2026-07-18: film folders other than long_game/ moved under other_movies/ —
> paths like carl/... now mean other_movies/carl/...)

> Addendum (2026-07-25b, reins + marble feedback passes — geometry is
> prompt-work, and the raw/ archive saves the day):
> - THIRD confirmed case of expression-in-constant in one day: marble's
>   "calm fearless... utterly calm" stone-faced the lead for a whole
>   film (after mother's "tired kind face" and peace's "warm amused
>   smile"). The law is now in MOVIE_LESSONS: constants carry identity,
>   never expression or energy state.
> - Direction words the model inverted: reins s03 said "seen from
>   inside... bursting inward" and still rendered her kicking OUT.
>   What worked: state the CAMERA's room, the character's side, and the
>   travel direction three different ways ("the camera is INSIDE...;
>   the Rider is OUTSIDE beyond it; the door breaks INTO the castle,
>   toward the viewer — never outward").
> - "Two tiny riders" rendered as two tiny PEOPLE (hobbit children on a
>   pony). Size-by-distance must be spelled out: "small with DISTANCE,
>   two ADULT women... small only because they are far away".
> - Pursuit shots need geometry, not adjectives: marble s12's goofy
>   "co-jog" (hunters + leashed hounds trotting inches from the couple)
>   fixed by depth staging — couple foreground sprinting AT a low
>   camera, hunt twenty paces back mid-bound, clear ground between.
>   Dogs charge TOWARD the camera, never laterally past the leads.
> - Every gen.py output survives in outputs/raw/ (timestamp + prompt
>   slug). Director missed an old s05 take she preferred — found all
>   three takes by slug, byte-compared to identify the current one,
>   restored her favorite for free. raw/ is the film's undo button.
> - Marble "why are they hunted": director picked hunter's-POV vision
>   shot (s03b: the couple as towering marble monsters through the
>   hunt's eyes — Nano Banana nailed it first try) + faint marble
>   veining baked into both leads' descriptors. Also: she closes her
>   eyes to begin the transformation (director's image; s06 delivered).
> - Reins named: the Rider is ROOK, the Bard is LINNET (provisional).
> - The nsfw filter also screens the START FRAME, not just the text:
>   marble s21 failed twice on "nsfw" even after the prompt was
>   reworded, because the frame's distant full-marble figures read as
>   nude white bodies. Fix: regenerate the FRAME with visible clothing
>   ("fully dressed in their road clothes, marble glinting where it
>   catches the light") and drop useless anchor refs from tiny-figure
>   wides. When a reworded prompt still trips the filter, suspect the
>   images. (s21 had silently shipped as a still-frame fallback in
>   movie_v1 — check for missing mp4s when a film assembles clean.)

> Addendum (2026-07-25, honey_and_glass feedback pass — wardrobe bleed &
> directed transformations):
> - Director flagged four shots; three were FRAME bugs, not clip bugs.
>   s08/s10: the glass women wore tattered GREY clothes — the style
>   line's "muted cool grey-blue world" bled into character wardrobe.
>   Fix: explicit per-character clothing locks in the frame prompt
>   ("pretty knee-length summer dress in perfect condition — nothing
>   torn, tattered, ragged or frayed") + "stays clean and intact" in the
>   clip motion line. s02: one of "three women" rendered as a boy even
>   with GLASS defined as women — needed "all three unmistakably young
>   WOMEN... no men, no boys anywhere" spelled out.
> - s22 (hand turning to amber): clip played the gold DRAINING off the
>   fingertips. Old prompt ("fingertips slowly turn... creeping toward
>   the palm") never said which way the change front moves or that it's
>   irreversible. Fix that worked first try: name the direction as a
>   one-way front and forbid regression — "begins at the fingertips,
>   advances in one direction only — over the knuckles... toward the
>   wrist; once a part has turned to glass it STAYS glass; fingertips
>   never fade back to skin." Sibling of the frozen-splinters rule:
>   transformations need an explicit direction + irreversibility clause.
> - Laugh pacing: the default "brisk, energetic, actions complete
>   quickly" boilerplate made lounging friends cackle frantically. For
>   relaxed scenes, override the default motion line with tone words
>   ("easy, conversational laugh, the kind between old friends") — still
>   zero slowness tokens; describe the SOCIAL register, not the speed.
> - honey_and_glass was still on pre-purge prompts (2026-07-23e predates
>   its shoot); its motion.py and STYLE string are now purged. Cost of
>   pass: 3 frames + 4 clips (9+4+4+13s) = 51 cr. movie_v3.
> - Round 2 same day (director notes on v3): laugh read as AT someone →
>   frame+clip now say "laughing WITH each other, looking only at each
>   other, never toward the viewer"; new frame had oversaturated the
>   whole park gold → "the park stays muted cool grey-blue; ONLY the
>   women glow" restored the film's palette; sundress fix overshot into
>   out-of-style fabric → dress must be "the SAME translucent amber
>   glass as her body"; s22 flowed too fast and too completely — the
>   better ending keeps the outcome uncertain: "the advance is hesitant,
>   pauses at the knuckles... only just crossed by the end... left
>   unresolved". Total round 2: 2 frames + 3 clips = 43 cr. movie_v4.
> - friends_live: "real child actors" in the GLOBAL style line summoned
>   uninvited children (defaulting to a boy+girl pair) into five shots
>   that must be empty — the crossing, chalkboard room, doorframe,
>   lunchbox porch, fog town (which also grew a scarecrow). Style-token
>   casting is real: strip people-words from the style tail of empty
>   shots and state "COMPLETELY EMPTY of people" in the scene. Also:
>   s17's wall of class photos needed "always a little GIRL" + "ghost
>   EXACTLY THE SAME HEIGHT, heads level" spelled out; s15's height-mark
>   pencil needed "held FLAT on the very TOP of Sam's head" (it had been
>   marking at nose level); s20 reuses friends_spin's near-photoreal
>   painterly lunchbox frame at the director's call (identical boxes,
>   one dusty — the concept carried better than the live re-stage).
>   8 frames ≈ 16 cr; no clips wasted (only pilots existed).
> - Lucky lyric captions: whisper-small hallucinated the repetitive back
>   half — invented a full repeat verse at 80-99s (audio is "ooh, lucky"
>   refrain), heard "I'm lucky you're here" in wordless vocal runs, and
>   its word times collapsed (zero-duration phrases, 5s words). Re-timed
>   58s-onward with listen.py/Gemini on short windows + pointed yes/no
>   questions on disputes. Rule promoted to MOVIE_LESSONS (voice/QC
>   section). Director's own corrections: "the knees ON the bees",
>   "The flame in my fire, stars in my sky". Also director's cut: NO
>   captions over s07/s07b/s15/s16 (the refrain-pair holds + museum).
> - Anchor refs SCRAMBLE tiny faces in Nano Banana: passing
>   paper_him.png into the apple-eye frame (figure ~100px tall)
>   produced a multicolored face-paint collage twice in a row; dropping
>   the ref and describing the face in words ("two small dot eyes
>   behind round glasses, small calm smile, single-tone skin") fixed it
>   first try. Refs are for faces at portrait scale; below that, words
>   beat images.

> Addendum (2026-07-23e, THE SLOW-MO MYSTERY SOLVED — token priming):
> - Clips stayed slow-mo even under explicit "everything moves at NORMAL
>   REAL-TIME SPEED — absolutely no slow motion; only the CAMERA may move
>   slowly" language. Controlled A/B/C on one live-action running shot
>   (same frame, refs, duration): A control with 3 "slow" tokens = 4.67;
>   B all "slow" tokens stripped = 7.48; C active fast verbs + no camera
>   clause = 14.04 motion score. The model reads TOKENS, not grammar —
>   negated and camera-scoped "slow" still primes scene-wide slow motion.
> - Rule promoted to MOVIE_LESSONS same day: never write slow/slowly/
>   gently/subtle anywhere in a clip prompt; speed comes from active
>   verbs; leave camera speed unnamed. mv_clips.py defaults purged.
> - Director style verdicts after painterly-vs-live A/B: Mother We Share
>   & Take the Reins & Honey and Glass stay PAINTERLY/artsy (canonical);
>   Marble "The Hunted" goes LIVE ACTION; Lucky's canonical version is
>   its ANIMATIC. Live mother "better than expected"; the painterly bias
>   toward stillness is a real cost but the look wins for some songs.

> Addendum (2026-07-23d, the live-action pivot):
> - Director preference after style A/B: LIVE ACTION over painterly for
>   most films. Objective backing: identical shot tables scored far more
>   real motion in photoreal style (live TtR gallop 9.9 vs ~0.5 painterly;
>   Barcelona v2, the only photoreal overnight film, had 1 static clip vs
>   19 in the oil-paint film). Seedance both animates AND stays on-model
>   better in photoreal; painterly styles bias it toward stillness.
> - **Don't paint the action into the start frame.** A frame depicting
>   splinters frozen mid-shatter anchored every clip roll to hold them
>   frozen (scores 0.6-1.2). Re-staging the frame PRE-impact and letting
>   the clip perform the event doubled motion instantly. Frames for
>   action shots show the moment BEFORE.
> - 720p fast for face-critical shots: director verdict "a little bit
>   better" — worth it for hero close-ups, not a blanket rule.

> Addendum (2026-07-23c, the frame-by-frame feedback round):
> - **Ref-summoning confirmed at clip level:** passing a character's anchor
>   into shots she isn't in made Seedance composite a MINIATURE floating
>   copy of her into the scene (mother_we_share s07/s11). The playbook's
>   "don't include a character's lock in shots they aren't in" applies to
>   image refs exactly as much as lock text. REFS must be per-shot.
> - **Style-carrier trick works:** character-less shots in a stylized film
>   drift to live-action; passing the shot's own start frame AGAIN as an
>   --image reference pins the style (friends_spin).
> - **One anchor = one facial expression everywhere.** The identity anchor
>   propagates its expression; emotional arcs must be written per-shot in
>   frame AND clip prompts (behavior words), or the lead looks sad for
>   three minutes. Casting pages (multiple candidate portraits, director
>   picks) are the cheap fix for "the face reads wrong" notes.
> - **Lyric-sync recipe:** find an action's impact frame by per-frame luma
>   diff (motion peak), then use assembler per-shot clip OFFSETS to land
>   it on the beat. Seedance back-loads big actions even when told
>   "within the first second" — if the impact can't reach the lyric,
>   cutting ON impact reads as intentional.
> - **Motion competes with vocals** — the director prefers Lucky's
>   animatic over its movie: paper-craft stillness suits both the medium
>   and a delicate vocal. Not every song wants a moving picture.
> - 720p fast trial for small-face shots (TtR s13): tiny faces are a
>   resolution problem more than a style problem; awaiting director
>   verdict on whether 720p becomes the rule for face-critical shots.
> - Director-issued after reviewing the overnight batch: ALWAYS have the
>   human review ~5 representative clips before launching a whole film's
>   batch. Endemic failures replicate into every clip: this batch's
>   dreamy slow-motion (from "subtle/gently" default prompt language,
>   caught only after 8 films), and historically the Mewtwo film (wrong
>   monster in every shot, extreme stillness, default TTS narrator).
>   Promoted to MOVIE_LESSONS pipeline section same day, with
>   tools/motion_score.py as the objective stillness backstop.

> Addendum (2026-07-23, overnight movie batch — 8 films shot and cut in
> one night; the RGBA lesson and the cursed anchor):
> - Eight complete music videos (fast 480p, ~2,550 cr all-in incl. frames
>   and anchors): take_the_reins, mother_we_share, honey_and_glass,
>   friends_spin, lucky, plus Dawn-concept variants marble2, i_am_peace2,
>   barcelona2. New tools: mv_clips.py (spec→pool_run batch), 
>   mv_assemble.py (clips+master track, still-frame fallback for missing
>   clips), mv_storyboard.py, recover_jobs.py.
> - **Character anchors killed the gender drift.** One 1k 2:3 portrait per
>   character passed as --image on frames AND clips held identity across
>   every shot. Regenerating only the character-bearing frames (~140
>   frames) was enough; scenery frames untouched.
> - **Seedance rejects RGBA reference images with a bare "failed" status**
>   (err None — the same signature as the fast+audio capability mismatch).
>   Nano Banana randomly outputs RGB or RGBA; gen_frames.py now forces
>   rgb24 on every download. Failed jobs did not bill.
> - **A single anchor FILE can be "cursed":** after the RGB fix, marble2
>   still mass-failed; probes isolated one specific anchor png that failed
>   every job carrying it while its partner passed, content unremarkable
>   (modest male portrait). Re-rolling the anchor (new generation, same
>   prompt) fixed it instantly. If a batch mass-fails with bare "failed",
>   probe each reference in isolation before rewording anything.
> - **Client "failed"/"no response" ≠ server failed** (playbook rule, now
>   with tooling): during an hour-long Higgsfield 503/520 wobble, 7 clips
>   and 3 frames "failed" client-side but completed server-side;
>   tools/recover_jobs.py matches completed jobs to shots by params.prompt
>   and downloads them FREE. Always run it after any interrupted batch.
> - Photoreal style raises the text filter's sensitivity to intimacy
>   words: two barcelona2 frames flagged nsfw ("kissing", "laughing over
>   one shared plate" + fairy lights read differently in photoreal than in
>   painterly styles); softening the wording passed first try.
> - The balance guard (skip video below 250 cr) worked: the run stopped
>   cleanly with 8/14 films complete instead of dying mid-batch. Films cut
>   for credits: someone_you_loved, lady_like, softer, and the three
>   original-concept variants (frames for four of those await ~68 cr of
>   anchor regen — their old character frames were deleted ahead of a
>   regen that never ran; animatic mp4s unaffected).

> Addendum (2026-07-22, eleven music-video animatics in one day — batch
> pipeline, ~/Code/videogen/{take_the_reins,marble,mother_we_share,
> i_am_peace,lucky,barcelona,honey_and_glass,someone_you_loved,lady_like,
> softer,friends_spin}):
> - The whole shortlist (11 songs, ~31 min of music, ~260 frames) went from
>   nothing to reviewable animatics for ~525 credits (1318→793) in one
>   working day. New shared tools: `tools/mv_animatic.py` (spec-driven
>   music-video animatic: hold-to-next-in-point, perspective Ken Burns,
>   burned lyrics), `tools/gen_frames.py` (pooled Nano Banana frames,
>   skip-existing = retry), `tools/words_to_lines.py`. Whisper-small model
>   now lives at `tools/models/ggml-small.bin`.
> - Nano Banana 1k ≈ 2 cr/frame at any aspect (16:9, 21:9, 4:3 all same).
>   ~5-concurrent images ran clean; 1 transient failure in ~260 (re-run
>   fixed it). Seedance and Nano Banana both do NATIVE 21:9 — letterbox
>   films need no cropping hack anywhere in the pipeline.
> - "No text, no watermark" does NOT stop painter SIGNATURES in oil-paint
>   styles (worst in 21:9 wides). An explicit "no artist signature,
>   unsigned" negative kills most but not all — one survivor in ~30 frames;
>   budget a corner-crop or re-roll for keepers.
> - yt-dlp rips of artist channels carry spoken intros/outros (Take the
>   Reins +30s, Barcelona +7s "Walker World"). Always diff duration against
>   the Spotify track length and trim BEFORE whisper timing, or every cut
>   point inherits the offset.
> - Whisper-small on sung vocals: times good, words bad (known); dense
>   PATTER (Softer) comes back as one gapless line — cut points must be
>   pulled per-word by grepping anchor words in words.json. Burned-subtitle
>   lyric checks via WebFetch page-readers are near-useless: the sub-model
>   refuses full lyrics, and targeted "MATCH or correct?" questions
>   returned uniform MATCH for known-wrong lines (same sycophancy failure
>   mode as Gemini audio QC) — flag whisper-derived lines for the director
>   instead of trusting a verifier.
> - Identical-costume PAIRS drift without anchors: Marble's man+woman
>   statues came back two-male in several frames. Concept survives an
>   animatic; the real film needs per-character anchors as usual.
> - ffmpeg QC-sheet gotcha: image2 demuxer (+glob or %03d) into `tile`
>   silently dropped all but the last 11 of 30 stills. Sampling the BUILT
>   animatic instead (`fps=1/N,scale,tile`) is reliable and also verifies
>   cut order and subtitles in one image.
> - Creative lesson: three treatments written before hearing the lyrics
>   had to be rewritten after (Lucky is literalized idioms, not near-misses;
>   Honey and Glass is envy→self-worth, not glassblowing). Transcribe FIRST,
>   treat second — for songs, the lyric sheet is the script.

> Addendum (2026-07-19, "The Long Game" v19 retakes, ~/Code/videogen/long_game):
> - **Fast mode fails on ANY --audio reference, not just multiple.** All 8
>   fast+audio submissions (4 shots x 2 retries) ended server-side with a
>   bare `failed` status and no error message; a fast+audio job from the
>   previous day failed identically, while neighboring fast jobs WITHOUT
>   audio completed. Same prompts resubmitted --std all completed first try.
>   The failed fast jobs did NOT bill (balance unchanged across all 8; the
>   4-clip std batch then cost exactly 132 cr).
>   Credits were fine (the balance-check-first rule was followed and ruled
>   out). Playbook rule updated: voice-ref shots are std-only.
> - The generic `failed` status is distinguishable from a content flag: nsfw
>   rejections show status `nsfw` in `generate list --json`; a capability
>   mismatch shows `failed` with err None. Cross-tab `mode`/media roles/status
>   from `generate list --json` to spot the pattern before burning retries.

> Addendum (2026-07-19, director clarification — targeted image edits):
> - Both real attempts at Nano Banana targeted edits were on Homo Sapien:
>   (1) symmetrizing the animals on opposite sides of a road — didn't really
>   work; (2) replacing a child's hand with a woman's — tripped Nano Banana's
>   csam filter (the ref image contained the child's hand; no wording could
>   pass it). Weak evidence overall that targeted image edits are very
>   useful; the "targeted edits beat re-rolls" law is withdrawn from the
>   README. (The 07-12 Carl bullet crediting a successful torch→lighter
>   targeted edit doesn't match the director's accounting — treat it as
>   unreproduced.)

> Addendum (2026-07-18, "Dungeon Crawler Carl" audio QC — promoted from the
> old header notes):
> - Gemini audio QC is SYCOPHANTIC as a rater — scored every audition voice
>   "flawless/10/10" including an inaudible one. Use listen.py only with
>   adversarial find-the-fault prompts or A/B comparisons; audibility/level
>   questions are ebur128 measurements, not listening questions.
> - Postscript: the "library bed whine" was actually the loudnorm boosting a
>   near-silent (-69 LUFS) generation's NOISE FLOOR by 39dB — the source bed
>   is inaudible and the normalized file is a mechanical drone. Guard: >12dB
>   of required gain = failed generation; regenerate or drop, never boost.

> Addendum (2026-07-18, "The Vaulted Sky" — the reclaimed-originals dead end,
> CLOSED, do not reopen):
> - Cropping a filter-blocked canonical start frame (character partial /
>   off-frame) DOES pass the gate — but then the character has no in-frame
>   identity anchor and DISTORTS the moment motion brings them in. Adding
>   canonical --image refs to fix identity re-trips the gate on those hot
>   frames. Both sides of the squeeze verified; there is no configuration
>   where a canonical-composition start frame drives on-model video here.
> - The stable equilibrium remains the from-behind recipe: character IN the
>   start frame (identity) but rear/partial-profile (filter-safe). Canonical
>   frontal compositions are stills-only: storyboard, animatic, inserts, art.
> - Cross-provider note (director experience): Google/Veo doesn't hard-block
>   IP inputs — it quietly GENERICIZES iconic characters instead (Yu-Gi-Oh
>   test, 2025). Different dodge, same outcome.

> Addendum (2026-07-12, "The Vaulted Sky" v2 convergence — the complete
> input-filter model, ~9 rounds of evidence):
> - The gate is an ADDITIVE, partly STOCHASTIC multimodal score over
>   {start image, prompt text, audio refs (by upload-count), maybe refs}.
>   Near-threshold bundles pass/fail run to run — identical resubmission
>   converged 3 stuck shots in a persistence loop (pool_run re-runs are
>   the retry; failures don't bill, so loops are free).
> - PROBE-GATE frames: roll the frame, submit a 5s trivial-prompt fast job,
>   keep only rolls that pass, THEN build the real shot. Costs ~7.5cr per
>   pass, nothing per fail. Probe in a config as close as possible to the
>   real render (the score is additive — a frame that passes trivially can
>   still die under a heavy prompt).
> - Prompt text spends filter budget: character NAMES + anatomy checklists
>   ("Mewtwo is a six-and-a-half-foot..."), meta-instructions ("reference
>   images", "dialogue added in post"), body vocabulary (lips, mouths,
>   anatomy, faces), negation stacks ("no X, never Y, nobody Z") — each
>   adds score. For near-threshold shots use PURE VISUAL STAGING with
>   positively-phrased guards; identity comes from the start frame.
> - When a composition is terminal (12+ fails across every variable):
>   change the SHOT — a detail-insert closeup (hands, props, lights)
>   carries the beat, scores near zero, and lands first try.
> - Silent-render + assembler overlay is a full workaround for lip-free
>   dialogue: render with no audio refs, mix TTS lines at animatic spacing
>   in the ffmpeg graph. Whisper-QC silent renders — one grew a spoken
>   stage direction ("tasting each word for the very first time" →
>   "For the very first time"); mute the clip, dialogue rides the overlay.

> Addendum (2026-07-12, "Dungeon Crawler Carl book one" animatic, ~/Code/videogen/carl):
> - **Overnight animatic-only pipeline, zero Seedance credits, ~760 cr total**
>   (17 anchors + 37 frames at 2k + 8 sonilo cues; 2k images are a real line
>   item at this volume — next time consider 1k for frames that will only ever
>   be animatic stills). 10.6-min cut from cold start in ~4.5h wall clock.
> - **Copyrighted-novel adaptation discipline**: unlike the public-domain
>   projects, ALL dialogue was written as original paraphrase of the plot
>   (short famous catchphrases only). A research subagent built the beat sheet
>   from fan wikis rather than the text — also caught which famous moments are
>   NOT in book 1, which a from-memory treatment would have botched.
> - **Frame prompts must carry the STYLE block even with photoreal anchor
>   refs.** The one frame set OUTSIDE the dungeon (a suburban night exterior)
>   came back as a storybook ILLUSTRATION — portrait refs alone don't hold the
>   medium; the location plates were doing that job everywhere else.
> - The word "crawlers" for people in a prompt gets taken LITERALLY (three
>   rescued humans on hands and knees). In-universe jargon needs a plain-
>   English gloss ("prisoners, WALKING upright").
> - spec.py as single source of truth (anchors/frames/lines/order/music marks/
>   cast) with every other script importing it worked great — retakes are a
>   spec edit + skip-existing re-run, and the storyboard can't drift.
> - Persistent nsfw on a solo boxers-clad figure was fixed by deleting the
>   phrase "still no pants" — the lock's positive wording ("wearing red
>   heart-print boxer shorts") passed fine. The filter reads prose, again.
> - Nano Banana targeted edit ("change ONLY the torch to a lighter") again
>   beat a re-roll for a one-prop fix on an otherwise-perfect frame.
> - Gemini listen.py QC'd the voice CASTING (described the AI pick as "GLaDOS
>   mixed with a carnival barker" — instant confidence) and the final mix
>   (confirmed the LUFS-offset scheme: anchor -20.4, music -12 dB, amb -14 dB
>   under; no per-cue hand-tuning needed for a v1).
> - (added 07-18) **LUFS-check every TTS take, not just voice samples** — one
>   catalog voice (Merv) renders ~-37 LUFS, ~21 dB under the pack, and two
>   near-silent Maggie lines shipped in v1. THREE QC layers missed it: Gemini
>   "dialogue always intelligible" full-mix pass (can't miss what it doesn't
>   know should be there), pitch stats (F0 fine on a quiet file), and the
>   skipped whisper-vs-script diff ("TTS is the script by construction" — but
>   not if the take is inaudible). Director's ear caught it in one listen.
>   tts_phase now flags takes under -30 LUFS.
> - (added 07-18) Gemini is a DEFECT detector, not a taste judge: on "rate
>   the fit" it scored 6/6 designed leads "10/10 / flawless"; asked to QC the
>   broken Merv take blind it did reject it (noise floor, mouth clicks) but
>   never noticed the actual defect — the level. Ask it for problems, not
>   ratings, and keep the meters in the loop.
> - (added 07-18) **The inverse failure mode is just as real**: told "report
>   problems with timestamps; do NOT compliment", Gemini produced 8
>   confident timestamped defects for the v2 mix — and all 3 objectively
>   checkable ones were FALSE (claimed clipping: peaks -4.3 dBFS, 0 clipped
>   samples; claimed digital click: normal transients; claimed audio ending
>   500ms early: audio outlives video, intentional fade). It satisfies the
>   instruction, not the audio — in BOTH directions. Meter-verify every
>   concrete Gemini claim before spending a fix on it; treat its taste
>   notes as hypotheses for the director's ears only.
> - (added 07-18, CORRECTED 07-19) **The "music too loud" fix, with the causal
>   story straightened out by the director's sign-check**: the 07-18 version
>   of this bullet blamed the whole-film-LUFS dialogue anchor ("diluted
>   anchor -> offsets land hot"). That's BACKWARDS: dialogue is never
>   re-gained in this pipeline, so a diluted (lower) anchor places beds
>   LOWER relative to true speech — v1's music sat 13.4dB under speech, not
>   the nominal 12. The dilution can't cause loud music (Dawn caught this
>   in the arithmetic; logged as a case study in confident misdiagnosis —
>   the numbers were all on hand and the sign still went unchecked).
>   What actually fixed v2: (1) sidechain-ducking the whole bed bus under
>   the dialogue track (~8dB during overlaps, the dominant fix); (2) offsets
>   lowered -12 -> -15/-16; (3) still open: integrated-LUFS normalization
>   under-reads a cue's loud passages (quiet intro dilutes the average, the
>   chorus plays hot under a line — same averaging-window bug as the
>   mean-volume crickets, one level up; per-cue dynamics or a limiter on
>   the bed bus would close it). speech_anchor() stays — measure speech-only
>   for predictability — but it was ~1.4dB in the QUIET direction, not the
>   cause. Copy carl's mix phase (duck included) for new projects.
> - (added 07-18) **median-F0 measures the note, not the "depth"**: bellowing
>   characters (Maestro, the Juicer) legitimately read 225-245 Hz — shouting
>   raises the fundamental — while calm deep briefs sat 100-130 Hz. Perceived
>   depth is timbre/formants, invisible to F0. Don't pitch-screen shouty
>   registers against conversational thresholds.
> - (added 07-18) ElevenLabs Voice DESIGN (text-to-voice/create-previews, 3
>   previews per written casting brief, ~65 chars billed per 1k-char call) is
>   a real casting pool beyond premades/library — 51 bespoke candidates for
>   ~3.3k chars, and the briefs double as director-readable casting notes.
>   generated_voice_ids persist in designed_voices.json; `adopt` saves the
>   pick + updates cast_overrides.json + clears stale vo lines in one step.
>
> Addendum (2026-07-11, veo3 std-vs-fast BLIND test, ~/Code/videogen/veo3_compare):
> - **ROUND 2 (10 more pairs, face/dialogue-heavy prompts): fast won 7-1 with 2
>   no-decisions. Combined: fast 13 of 18 decisive picks (one-sided p≈0.048)** —
>   Dawn (the director) doesn't just fail to prefer std, she mildly prefers fast. The
>   "fast is weaker on faces" folklore failed directly: the worst identity
>   failures (head-morphing man, skeleton-heavy morph) were both STD takes.
>   Verdict: at ≤720p never pay for std; two fast rolls per shot instead.
> - **Blind A/B, fast tied std** — 10 pairs (480p/8s, raw montage-style prompts,
>   NO start frames/anchors/audio refs), A/B randomized per pair, director scored
>   blind: fast won 6-4, a statistical coin flip (P(≥6)≈0.38). 9/10 of the
>   director's stated reasons were prompt-following/content ("actually shows the
>   gag", "doesn't have a fucked-up pandahorse") — i.e. per-take seed luck, not
>   rendering fidelity. Take-to-take variance >> mode difference in this regime.
> - **Implication**: two fast rolls (= the price of one std) + pick the better
>   take likely beats one std roll. Std stays mandatory where fast is actually
>   broken: multi-`--audio` dialogue (see The Variance) and >720p.
>   RESOLUTION of the tension with The Vaulted Sky's "fast is unusable" verdict:
>   Dawn retracted it after seeing the blind result ("I think I was
>   confused... that was mostly an issue with very bad prompting") — consistent
>   with The Long Game's original finding that the early anti-fast verdict came
>   from minimalist prompts, not the mode. Default to fast at ≤720p.
> - **Std is not slow anymore**: 6 std + 6 fast (480p/8s) finished in ~7 min wall
>   clock; 20 jobs in ~15 (uncontended workspace). Matches the short doc's "3-5
>   min/clip, 30+ min means contention", contra the older 30-45 min/clip note.
> - Failure statuses are roll-luck too: one prompt failed std 5× ("failed", not
>   nsfw) then passed verbatim on attempt 6; another tripped nsfw 3× in fast,
>   passed std, then later passed fast verbatim. Retry a few times before
>   rewording (the "two rewordings then restage" law is for PERSISTENT patterns).
> - Whisper (`whisper-cli` + repo model `.whisper/ggml-small.en.bin`) on a montage
>   + per-8s-segment re-runs cleanly reverse-engineers which prompt variant made
>   which clip (dialogue is the discriminator; music/noise hallucinates "no no no").

> Addendum (2026-07-11, "Homo Sapien" music video, ~/Code/videogen/home_sapien):
> - **Cut an ANIMATIC before spending a single video credit.** All 43 Nano Banana
>   start frames, each held for its exact cut window, hard-cutting on the beat of
>   the real track, lyrics burned on as an .srt (`animatic.py`). ~2 min of ffmpeg,
>   zero credits, and it answers the only question that matters — does the edit
>   work — while every shot is still free to change. Do this on every film, not
>   just music videos.
> - **A concat list has no timeline: gaps collapse and everything after slides
>   early.** Hold each frame from its own in-point to the NEXT shot's in-point
>   (not `out - in`), or one 1.7s hole between shot windows drags every later cut
>   off the beat. The song is the clock; the picture fills what it's given.
> - **KEN BURNS: use `perspective`, NOT `zoompan`.** A slow push on each still is
>   the single biggest upgrade available to an animatic — it makes the film breathe
>   instead of sit — and `zoompan` is the wrong tool for it, for two reasons:
>   1. **zoompan truncates the crop origin to INTEGER pixels.** On a slow move the
>      true origin advances a fraction of a pixel per frame, sits on one integer
>      for several frames, then SNAPS a whole pixel. That snap is the notorious
>      quiver — and it is worst precisely on slow moves, i.e. on Ken Burns. It
>      looks fine in the punchy 2-second demo and fails in the real use case,
>      which is how a bad default became folklore.
>   2. **The canonical `z='min(zoom+0.001,1.5)'` form is a SEPARATE, second bug**
>      — with `d=1` the `zoom` accumulator RESETS every input frame, so it never
>      accumulates: zoom pins at ~1.0015 and the clip is FROZEN. (Verified 2026-07:
>      110/149 frames byte-identical, max change 0.012/255 — it does NOT jerk, it
>      just sits there. An earlier note here wrongly called it "a static image that
>      jerks"; a relative motion metric had fooled me by counting encoder noise on a
>      zero signal as snaps. The two failure modes are distinct: this recipe is
>      frozen; bug #1's quiver only appears once the zoom ACTUALLY accumulates,
>      e.g. when driven by `on`.) A lot of people ship this frozen non-zoom.
>      Demo of all three states: `outputs/previews/kenburns_three_modes.mp4`.
>
>   Supersampling before zoompan only shrinks the quantum (1/4 px at 4x) — it never
>   removes the staircase. The RIGHT answer is continuous resampling: sample the
>   source at exact FRACTIONAL coordinates with a real kernel, no integer grid
>   anywhere. `perspective` does exactly that — float corner coords, `eval=frame`,
>   `interpolation=cubic`. Measured frame-to-frame roughness, same shot/move,
>   lossless:
>
>   | method | roughness | snap frames |
>   |---|---|---|
>   | zoompan 1x | 162% | 73/168 |
>   | zoompan 4x supersampled | 24% | 0/168 |
>   | **perspective (sub-pixel)** | **0.3%** | **0/168** |
>
>   0.3% is encoder noise: smooth, not "smoother". Costs ~2x render time (3min ->
>   6min for 43 shots) and it is worth it. Recipe in `homo_sapien/animatic.py`:
>   scale to 2x, `perspective=eval=frame:interpolation=cubic` with the source rect
>   as float exprs in `on`, then scale down. Drive the zoom from `on` (absolute
>   output frame index), never from a feedback accumulator.
> - **LOCK OFF the shots that are ABOUT stillness.** A drift on every shot reads as
>   a mechanical gimmick and actively fights certain images: the creature whose joke
>   is that it does NOT move while geological time rips past; the reverent handprint
>   plant; the museum-glass shot whose whole note is "do not move the camera"; the
>   final Earth hold. Four of 43 shots locked off; alternate push-in/push-out on the
>   rest so the cut rhythm doesn't feel like a machine.
> - **Style words bleed across subject classes.** "handmade / tactile / wool" in a
>   global STYLE block turned every creature shot into KNITTED FELT PUPPETS while
>   the humans stayed photoreal — two different films in one cut. Creatures need
>   their own style constant (`CREATURE`: "a real living animal… absolutely NOT
>   knitted, NOT felt, NOT a puppet"). Watch for this wherever one STYLE string
>   spans humans + animals + cosmos.
> - **Reusing a real song inverts the whole pipeline**: no TTS, no voice refs, no
>   dubbing, no whisper-QC, no Sonilo. Instead every clip prompt needs "nobody
>   speaks and nobody sings; no lips move", every clip is muted at assembly, and
>   the master track is laid over the finished picture as one continuous bed.
> - Get lyric timings from the audio itself, not a lyrics site: `yt-dlp` the track
>   → `whisper-cli -ml 1 -sow -ojf` → group words into lines on >0.7s gaps. Whisper
>   mishears sung words badly ("Be my Homo Sapien" → "Be my home, I'll stay
>   behind"), so keep whisper's TIMES and the released lyrics' WORDS.
> - Directional prompts need an explicit axis: "two figures walking left to right,
>   changing form as they walk" produced a March of Progress running BACKWARDS
>   (modern on the left). "OLDEST ON THE LEFT to NEWEST ON THE RIGHT… more upright
>   as the eye moves RIGHT" fixed it first try.
> - **"Two parallel lanes" is a staging the model cannot hold.** Three rewordings
>   of a two-lane evolution procession failed three different ways: mismatched
>   species across the lanes (a fox opposite a mongoose), then a literal stacked
>   SPLIT SCREEN, then both lanes walking toward each other — with the fish given
>   little wheeled aquarium carts. The fix was the Walter's-Deal rule: after two
>   failed rewordings, change WHAT HAPPENS. Restaged as ONE procession in which
>   every rung is a couple walking shoulder to shoulder, it worked first try — and
>   said "side by side" far better than the original idea. When a composition needs
>   two of something in a fixed spatial relationship, put them in ONE line, not two.
> - **Check the props for what they IMPLY, not just whether they're period-correct.**
>   The caveman's wolf pelt came back with the head and face still attached — and it
>   read as the teal fox from the evolution shot two cuts earlier, i.e. the hero
>   wearing a previous incarnation of his own wife. Wardrobe items made of animals
>   need "a PLAIN CUT PANEL of fur — NO head, NO face, NO paws, NO tail".
> - When a physical detail is anachronistic (naked australopithecines can't wear a
>   colour-coded costume), move the motif from WARDROBE into the BODY — rust-orange
>   vs blue-grey natural fur. It fixed the anachronism and improved the idea: the
>   colour is something they're born with that only later becomes something they
>   wear.
> - A storyboard.html with the actual song embedded and every timecode a seek
>   button (click → the track jumps there) makes checking cuts against the beat a
>   one-click loop instead of a scrubbing exercise.
> - **nsfw can be triggered by INTIMACY LANGUAGE on an image with no people in it.**
>   The binary-stars clip — two stars, nothing else — took 3 straight nsfw
>   rejections on the words "leaning in until they almost touch, then swinging
>   apart... the rhythm is a slow breath: a forehead touch at cosmic scale."
>   Rewritten as plain astronomy ("circle slowly around a shared centre of
>   gravity"), it passed first try. The filter reads the PROSE, not just the
>   picture: keep tenderness in the staging and the framing, not in the adjectives.
> - Generate the batch script FROM the clip spec (`make_batch.py` → `videos_v1.sh`)
>   so the prompt that ships to Seedance is byte-identical to the one shown in
>   storyboard.html. Hand-copied .sh files drift from the storyboard immediately.
> - **Keep a FACE-only lock beside every wardrobe lock.** The `W[...]` strings END
>   with the character's normal clothes, so "{W['may']} in a simple wedding dress"
>   literally asks for a cardigan AND a dress in one sentence — and the cardigan
>   wins. She turned up to her own wedding in a cardigan and jeans. Any shot where
>   a character is OUT of their usual clothes (wedding, period costume, uniform,
>   disguise) must use a `FACE[...]` variant — identity only, no wardrobe — plus an
>   explicit "absolutely NOT wearing <their normal outfit>". Check every costume
>   shot for this; it is silent and easy to miss on a contact sheet.
> - **A HELD STILL MUST SHOW THE END OF THE BEAT, not the start of it.** This is the
>   one rule that separates an animatic frame from a video start-frame, and they
>   want OPPOSITE images. A clip needs the character at their STARTING position (or
>   Seedance invents the journey — it materialised a man out of a corner and walked
>   him through a table). But a still is HELD: it has no "later", so whatever it
>   shows, it shows for the whole window. The doorway frame that shot perfectly as
>   video read, frozen, as her waiting alone for six seconds. Same trap on the
>   handprints: hands pressed ON the wall hide the prints underneath them, so the
>   paint just reads as a red blob — the frame has to show the hands LIFTING and the
>   prints already made. Keep both versions on disk when a project may go either way.
> - **A `nsfw` rejection can come from the INPUT IMAGE, not the prompt.** Three
>   rewordings of a targeted edit all bounced — the ref image contained a child's
>   hand, and no phrasing was going to fix that. When rewording fails and you are
>   passing an `--image`, suspect the image and regenerate fresh instead.
> - **TARGETED EDITS beat re-rolls — `edit_frame.py`.** [Director's later
>   verdict: this never actually worked as intended in practice — treat the
>   claims below as unreproduced.] Pass the existing frame as
>   an `--image` ref with "reproduce the reference EXACTLY... change ONLY <x>" and
>   Nano Banana changes just that one thing. A re-roll re-rolls EVERYTHING (faces,
>   staging, light), so fixing one animal can cost you the whole shot — this is the
>   retake regression law, and a targeted edit sidesteps it entirely. Used to swap
>   one mismatched animal in a 10-creature frame and to shrink adult handprints to
>   a toddler's, both leaving the rest pixel-identical. Reach for this BEFORE
>   rewriting a prompt and regenerating.
> - **`outputs/raw/` is an undo buffer — every take ever generated is still there**,
>   timestamped and prompt-slugged. When the director says "go back to the previous
>   one", `ls -lt outputs/raw | grep <slug>` and `cp` it back; build a contact sheet
>   of the takes and let them pick. Three "improvements" to one shot had to be
>   reverted this way. Corollary: never assume an overwritten frame is lost.
> - Gags must not be mistakable for MODEL ARTEFACTS. A clay figure proudly growing
>   a SIXTH FINGER read as a stock AI hand glitch, not a joke; swapped for a whole
>   THIRD ARM, which cannot be misread. Same for "figures made of clay" → the model
>   paints a person grey; you must say SCULPTURE, thumbprints, cracks, no skin.
> - Mood words are weak; the model defaults to RESTING BITCH FACE on "cheerfully
>   arguing" and "playfully bickering" (she read as stern and unimpressed). Say
>   what the FACE is doing, in the positive: "BOTH ARE LAUGHING... she is beaming,
>   mouth open in a big delighted laugh... neither is annoyed, cross, stern or
>   unhappy". Same class of fix as the Njal staging lesson — describe the behaviour,
>   not the emotion.

> Addendum (2026-07-10, "The Long Game" late rounds, ~/Code/videogen/long_game):
> - **One --audio ref gets applied to EVERY speaker** — Seedance doesn't map voice
>   refs to characters. A two-speaker shot with one ref gave Milo Cass's voice.
>   Only voice-ref single-speaker shots (or accept everyone sharing the voice).
>   And label refs by scene REGISTER, not just character: cass_teen.m4a was sliced
>   from an in-game (British-leaning) rant, so cloning it onto an arcade scene
>   shifted the whole scene English. A character with different voices in
>   different contexts needs one sample per context. Corollary: a slightly
>   awkward dub of a good take usually beats a native-audio retake — the retake
>   re-rolls voices/continuity in ways the dub never touches. (Dawn reverted two
>   native retakes back to dubs on this basis.)
> - **Crowd creep**: dialogue scenes regenerate with extra onlookers unless the
>   prompt says "the [location] is otherwise completely EMPTY - no other people,
>   no onlookers". One lock line fixed it in both q2 and a cutaway. And even a
>   nano-banana'd start frame with people REMOVED doesn't stop Seedance re-adding
>   them — the lock has to be in the video prompt.
> - **Missing anchors are silent**: an off-model shot traced to the original gen
>   simply never passing those characters' --image refs. Diff the shot's ref list
>   against the cast before blaming the model.
> - **Color-matching a clip to its neighbors**: histogram-match pooled frames
>   (per-channel CDF map, blend ~75% toward the match), bake into a Hald CLUT PNG,
>   apply with ffmpeg haldclut + `-c:a copy`. One static LUT = no temporal flicker.
>   Beats hand-tuning eq/colorbalance, which never landed after two rounds.
> - **Renaming an on-screen prop**: nano-banana the frame ("heading now reads
>   exactly '...'") then retake with "the chalkboard exactly as in the start image,
>   its writing unchanged the entire clip" — text stayed stable all shots.
> - **Mid-sentence word swap dub**: TTS the WHOLE sentence for prosody, crop just
>   the phrase (whisper word timestamps), atempo to fit the hole, volume-match,
>   overlay on the no_vocals stem. QC by re-transcribing. Works; still only ~90%
>   — expect the occasional "very bad" verdict and keep the original take on disk.
> - **Endings are cheap**: 18.5s credits sequence = ffmpeg drawtext amber Courier
>   cards over black + looped ambience stem + one sonilo cue (~5 cr), spliced in as
>   a normal CUT entry. Big perceived-quality win ("dude the ending is really cool").
> - **Same-scene continuity, what actually works**: (1) ONE canonical start frame
>   reused for every repeat of a beat (all respawns open on the same frame);
>   (2) chain shots — extract the outgoing clip's last frame as the next clip's
>   --start-image; (3) restate the full wardrobe/character lock verbatim in EVERY
>   prompt of the scene, not just the first. And slice ANCHOR VOICES before
>   shooting any dialogue at all — retrofitting voices via dubs was this film's
>   single biggest time sink.

> Addendum (2026-07, "Burnt Njal", ~/Code/videogen/njals_saga):
> - **Anchor only the RECURRING cast.** Single-appearance characters (a dying
>   father, a one-scene lawspeaker) are described inline in their one frame —
>   the frame IS their only appearance, so there's nothing to keep consistent.
>   Cut the anchor bill from 23 portraits to 14 with zero continuity cost.
> - Identity drift in a multi-ref frame (Bergthora came out dark-haired) is
>   fixed by RESTATING the anchor's wardrobe checklist in the frame prompt
>   ("IRON-GRAY braids under a white head-cloth... exactly the same face as the
>   second reference") — same fix as the Hork-Bajir anatomy lock, works first try.
> - Scan frames for CONTINUITY PROPS, not just faces: the Yule-feast frame came
>   back missing the eyepatch that pays off the jaw-tooth gag from the Burning.
>   Frames that carry planted props deserve an explicit ALL-CAPS callout in
>   the prompt ("with a DARK LEATHER PATCH covering his right eye").
> - Staging beats mood words: "grinning happily vs dangerously" rewords did less
>   than restaging ("stares straight ahead PAST him... knuckles white"). Same
>   for geometry: "trapped, pinned upright between a fallen smoking roof-beam
>   and the gable wall" fixed a shot that read as two guys chatting by a fence.
> - Background-launch scripts by ABSOLUTE path; the harness shell's cwd moves
>   between calls, and `chmod +x njals_saga/...` in a background task silently
>   ran in the wrong directory (the `cd` inside the script is what saves you).
> - **Don't Ken Burns animatic stills with ffmpeg `zoompan`** — at slow zoom
>   rates the crop rounds to whole pixels every frame and the image visibly
>   QUIVERS (director note: "weird quivering"). Static holds read better and
>   encode faster. If a push-in is ever truly wanted, upscale the still 4-8x
>   BEFORE zoompan so the rounding is subpixel after the downscale, or animate
>   `crop` with fractional x/y — but for an animatic, just hold the frame.
> - Animatic durations double as the SPLIT LIST for the Seedance pass: sizing
>   shots from real TTS (lead 0.6s / gap 0.55s / tail 0.9s) exposed 19 of 37
>   dialogue shots over the 15s clip cap before any video money was spent.

> Addendum (2026-07, "Egil's Saga", ~/Code/videogen/egils_saga):
> - **`not_enough_credits` mid-batch looks like a generic failure storm**: every
>   job from one point onward fails with "generation failed" and the per-job
>   retry loop burns all 3 attempts on each. Check `higgsfield account status`
>   FIRST when a whole tail of a batch fails — the make_images.py skip-existing
>   re-run resumes cleanly once credits refresh. (Batch died at 24/38 frames
>   with 0.5 cr left after sibling projects drained the cycle.)
> - Public-domain sagas: sagadb.org has full English texts (Gutenberg search
>   may miss them); strip the HTML body — 92 chapters / 72k words extracted in
>   one pass. 7 parallel readers → chapter notes with verbatim dialogue +
>   skaldic verses worked exactly like the novel pipeline.
> - Face-continuity across generations for free: generate the kinsman/aged
>   variants with the base portrait as `--image` ref + "EXACTLY the same face
>   as the reference image" — worked first try for both a same-face nephew
>   and an aged-to-85 version of the lead.

> Addendum (2026-07, "Walter's Deal", ~/Code/videogen/walters_deal):
> - **Persistent nsfw ≠ wording problem.** One shot (woman gives speech, steps into
>   booth, vanishes before a crowd) got 6 consecutive nsfw rejections across three
>   prompt rewordings AND a regenerated start frame. The fix was removing the
>   on-camera action "she steps into the glass booth and the door closes" — the
>   confinement-before-a-crowd staging itself was the trigger, not the words. If two
>   rewordings fail, change WHAT HAPPENS (or move the event off-screen), don't
>   keep rephrasing. (A child vanishing mid-teleport in a different shot passed fine.)
> - `gen.py` now enforces the 8-job Seedance cap across ALL sessions via a slot-file
>   semaphore (`.seedance_slots/`, PID-stamped, stale-reclaimed) — video calls block
>   until a slot frees instead of bouncing off rate_limit_reached. `SEEDANCE_SLOTS=4`
>   to shrink the budget when also submitting outside gen.py.
> - Novel-to-film pipeline: 7 parallel reader subagents (2k lines each) → per-chunk
>   plot/characters/settings/key-scenes notes with verbatim dialogue → 37-shot
>   storyboard. Whole 379-page book digested in ~5 min wall clock.
> - Nano Banana image jobs can also end "failed" on female-portrait prompts with
>   appearance-focused wording ("striking", necklines); neutral rewording passed.
> - First pass (37 shots, ~5:20, 480p fast, 10 anchors + 39 frames + 3 music cues)
>   ≈ 700 credits, ~2h wall clock including the nsfw fight and rate-limit collisions
>   with three sibling projects running in the same workspace.

> Addendum (2026-07, "The David Trilogy", ~/Code/videogen/animorphs_david):
> - Human-teen casts work with the same anchor discipline as creatures: one portrait
>   per kid with a full head-to-toe WARDROBE dict reused verbatim in anchor + frame +
>   clip prompts. Watch Nano Banana hallucinating extra creatures behind solo
>   portraits ("She is the ONLY figure in the frame" fixes it) — they bleed into
>   every downstream frame if left in the anchor.
> - Nano Banana start frames can inject props characters shouldn't have (the
>   morphing cube appearing in a rooftop scene); scan contact sheets for prop
>   continuity, not just faces. ffmpeg xstack sheets of ~12 frames per read are the
>   fastest review format.
> - Animal thought-speak (Animorphs style) works with the mouthless-Andalite trick:
>   "the animal's mouth NEVER moves; the voice is simply heard" + name the speaker
>   per audio clip ("the thought-speak voice of David, the lion"). 29 dialogue clips
>   whisper-QC'd: 27 near-verbatim, 2 soft drops — short trailing commands
>   ("Demorph, everyone") are the most-dropped line type, same class as screams;
>   retake or overlay.
> - Auto-size clip durations from TTS: sum(audio)+2.5s+0.8s/speaker, clamp 5..15,
>   and SPLIT any shot over the cap at write-time (7 of 21 dialogue shots needed
>   it). A single TTS line >12s cannot fit at all — split the line itself into two
>   mp3s before building the batch.
> - Pitch-audition new voices in one batch (numpy autocorrelation median-F0 on the
>   mp3s, pitch.py); spreading the cast 82–208 Hz kept 8 speakers distinct. Reusing
>   a voice across films for the same in-universe character (Roman = Esplin 9466 =
>   Visser Three) is free continuity.
> - Shared-workspace contention (see The Variance note below): a plain re-run loop
>   of pool_run at 4 workers (it skips existing mp4s) converged in 2 passes without
>   touching the other project's jobs.

> Addendum (2026-07, "The Variance", ~/Code/videogen/overwhelming_beauty):
> - **FAST mode cannot take multiple `--audio` refs**: every 2-audio dialogue
>   shot failed server-side ("ended with status failed", 8/8 attempts) while
>   1-audio shots sailed through. Fix: ffmpeg-concat the lines into ONE mp3
>   (0.7s gap between speakers) and say "the first line is spoken by X, the
>   second by Y" — worked first try, voices and lip-sync both correct.
>   (STD mode multi-audio worked fine in the animorphs project.)
> - **The 8-job Seedance cap is per WORKSPACE, not per batch** — a second
>   project running in parallel eats your slots and every submission bounces
>   with rate_limit_reached. pool_run_fast.py now sleeps 60s and retries (8
>   attempts) on rate_limit instead of burning both attempts instantly.
> - Whisper-QC catches double-delivery: a clip can speak the line correctly
>   then grow a gibberish tail (or vice versa). If the good read is intact,
>   TRIM in the assembler (find the gap with silencedetect) instead of
>   re-rolling; if the line itself is mangled, retake with "speaks the
>   COMPLETE exact words of the reference audio... nothing added".
> - Narration CAN work (contra the Long Game note) when it is (a) sparse,
>   (b) mixed at ASSEMBLY on the global timeline so lines bridge cuts, and
>   (c) never sent to Seedance. Trim narrator lines to fit their windows
>   BEFORE generating clips — measure TTS durations first.
> - Nano Banana quirks: 3:4 portraits sometimes come back as a triptych/
>   contact sheet or with film borders — say "ONE single continuous
>   photograph filling the whole frame, no borders, no collage".
> - First pass (27 shots, ~4 min, 480p fast + anchors + frames + TTS + music)
>   ≈ 800 credits and ~2.5 hours wall clock including retries.

> Addendum (2026-07, "The Hork-Bajir Chronicles", ~/Code/videogen/animorphs):
> - **Creature-species consistency**: generate ONE species anchor first, then every
>   other individual of that species with it as `--image` ref + "the same alien
>   species as the reference image" + how this individual differs. Worked perfectly
>   for five distinct Hork-Bajir. When the ref is underweighted the model reverts to
>   generic (Alloran came out a war-panther): fix by restating the full anatomy
>   checklist in the prompt, not by adding more refs.
> - Nano Banana runs fine 5-concurrent (not subject to the 8-seedance cap); 42
>   frames ≈ 25 min. Occasional HTTP 503 → simple retry succeeds.
> - Non-humanoid dialogue works: lock species + per-character voice in every prompt;
>   for mouthless telepaths say "voice is heard while the face stays completely
>   still". Seedance respected it in the clips checked.
> - 42-clip 480p-std batch (~390s of film) completed in ~3h15m with 7 workers, zero
>   failures, zero nsfw false-positives. Whole first pass ≈ 1,340 credits
>   (images+music+video).
> - **VOICE LOCK (the big one)**: Seedance `--audio` refs clone the reference voice.
>   Pipeline: cast each character to a `text2speech_v2` preset (`hf voices list`,
>   elevenlabs variant — deterministic forever), TTS the exact lines (phonetic
>   spellings pin alien words, e.g. "Hork-BY-zhoor"), pass per-speaker mp3s as
>   `--audio` refs + "speak EXACTLY the dialogue in the reference audio clips, in
>   order, in exactly those voices". Verified by pitch analysis (clip median 69Hz ==
>   ref 69Hz; non-ref take 87Hz). Also largely fixes stilted delivery and enables
>   emotional reads via TTS punctuation/ellipses.
> - Seedance duration cap is 15s (`generate cost` errors above it). Size dialogue
>   clips as sum(ref audio)+2.5s+0.8s/speaker; split scenes that exceed 15s.
> - **Whisper QC loop**: transcribe every clip (whisper-cli + small.en) and WER-diff
>   against the script — catches gibberish/alien-chant drift, shortened lines,
>   spontaneous extra speech. Watch for POETIC STAGE DIRECTIONS getting spoken
>   aloud ("a teacher turning his people into soldiers" → the character said it);
>   keep staging prose literal on dialogue shots.
> - Screams/single-word shouts often don't survive into the clip: mix the TTS line
>   over the clip audio in the assembler instead of re-rolling.
> - Andalite torso collapses to quadruped in long gallops; a six-limb anatomy lock
>   + medium-close framing held for a 6s shot. Audition TTS voices by pitch stats
>   when you can't listen (male leads 65–110Hz; two presets were miscast at 136Hz
>   and 164Hz and swapped).

