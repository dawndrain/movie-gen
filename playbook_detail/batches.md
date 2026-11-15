# 7. Batches and money: detail

The measurements, recipes and examples behind section 7 of [MOVIE_LESSONS.md](../MOVIE_LESSONS.md). Most of it is the playbook's full text from before the 2026-10-29 rewrite, kept word for word. When a rule is promoted into the playbook, its detail goes here.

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
