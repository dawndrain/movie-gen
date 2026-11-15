# 11. Setup: detail

The measurements, recipes and examples behind section 11 of [MOVIE_LESSONS.md](../MOVIE_LESSONS.md). Most of it is the playbook's full text from before the 2026-10-29 rewrite, kept word for word. When a rule is promoted into the playbook, its detail goes here.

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
