# movie-gen — AI filmmaking with Higgsfield

A working pipeline for making short films (5–12 minutes, dozens of shots,
consistent characters and voices) with Seedance 2.0 (video), Nano Banana Pro
(images), Sonilo (music) — all three via Higgsfield's CLI — plus ElevenLabs
(voices), Gemini (audio/image QC), and a lot of ffmpeg. About ten films have
been made this way; the first complete one, **The Long Game** (an 11-minute
comedy, ~80 shots, ~15 iteration passes), lives in `long_game/` as the worked
example.

[![Thirteen shots from ten of the films — live action, oil paint, watercolor, papercraft, storybook](docs/gif/showcase_reel.gif)](https://www.youtube.com/channel/UCb8aHfxpN6q4aJJrdUopgkw)

A taste of the output: [The Long Game's cast, voices, and start frames](https://dawndrain.github.io/movie-gen/long_game/), the [storyboard](https://dawndrain.github.io/movie-gen/long_game/storyboard.html), the [voice auditions](https://dawndrain.github.io/movie-gen/long_game/auditions.html) — and [the finished film](https://www.youtube.com/watch?v=q40M08SOhGs),
which found its audience [on r/aivideo](https://www.reddit.com/r/aivideo/comments/1v5yvpy/the_long_game_10min_short_made_with_seedance_2/).
Two more finished films: [Homo Sapien](https://www.youtube.com/watch?v=QlP-dhZTQUE) (the music video) and [Walter's Deal](https://www.youtube.com/watch?v=pHtF_ApUjRo).
There's also a blog post about the whole endeavor: [Making AI Movies](https://dawndrain.notion.site/Making-AI-Movies-39cbb81dad798077b43adcd96e3ebe75).

**Start with [MOVIE_LESSONS.md](MOVIE_LESSONS.md)** — the playbook:
the pipeline, the laws (retakes regress; after two failed rewordings change
what happens; the problem dictates the fix), prompting, voices, sound, and
costs. The dated per-project postmortems behind those rules live in
[PROJECT_LOG.md](PROJECT_LOG.md).

## The pipeline in one breath

Anchors (character portraits) → start frames (one per scene, anchors as refs)
→ cast voices and TTS the script → **animatic** (the whole film as stills +
TTS, ~free — iterate here) → Seedance clips (start frame + anchors + voice
refs) → music and ambience as assembler layers → ffmpeg assembly →
storyboard.html + preview → director notes → cheapest fix per note → repeat.

## Repo map

```
gen.py            submit Seedance / Nano Banana jobs (handles the 8-job cap)
tools/
  pool_run.py     batch runner; skips finished shots, so re-run = retry
  assemble.py     spec-driven film assembler (cuts, music spans, ambience
                  beds, grades, fades) — see long_game/film_spec.py
  dub_clip.py     replace a line's audio without re-rendering
  pitch_check.py  median-F0 screen for wrong-voice takes
  listen.py       Gemini listens to audio for QC (fault-finding prompts only)
  templates/      best-of-breed per-film tools to copy into a new project:
                  animatic, auditions, ambience, images, storyboard, batch
                  emitter, frame edits, upscale, dub pass
long_game/        the worked example: story, film_spec.py, storyboard_gen,
                  archive/ of every iteration script (media is gitignored)
other_movies/     the other film projects (sagas, Donner Party, Walter's Deal,
                  the Homo Sapien music video, ...). Copyrighted source texts
                  and a few fan-IP projects are local-only via .gitignore.
veo3_compare/     the std-vs-fast blind test harness + prompts
```

## Quickstart for a new film

This repo is built to be driven by Claude Code, not by hand. Your part:

1. **Accounts.** A [Higgsfield](https://higgsfield.ai) account with credits
   (Seedance 2.0 and Nano Banana Pro run through their CLI) and an
   [ElevenLabs](https://elevenlabs.io) account for voices. Optional: a Gemini
   API key for automated audio/image QC.
2. **Run Claude Code** in the repo root. It reads the playbook
   (MOVIE_LESSONS.md) and asks what kind of movie you want to make.
3. **Answer, and stay in the director's chair.** Claude installs the tooling,
   scaffolds the project, and drives the pipeline; the only steps it hands
   back to you are the browser logins (`higgsfield auth login`) and pasting
   your API keys. From there your job is notes on the animatic and previews.

Media (clips, frames, audio, previews) is deliberately not in git — only
specs, scripts, and docs. Everything under `outputs/` is regenerable from
them, credits permitting.

## What the process actually looks like

Claude Code drives the whole thing from a terminal — you direct, it prompts,
submits, QCs, and assembles. Every shot goes through the same steps: a
character anchor, a start frame that puts that face into the scene, and a
Seedance render that brings the frame to life:

![One shot of The Long Game: a Claude Code session, then character anchor, start frame, and finished shot](docs/long_game/gif/pipeline_one_shot.gif)

And iteration happens against generated review pages, not raw files. The
storyboard shows every shot of the current cut with its playable clip,
dialogue, generation prompt, and take history ("reverted to v6 take",
"histogram-matched to bronze palette"); the auditions page lines up each
character's headshot with the candidate voices — prompted customs and
catalog picks — next to the voice that made the film:

![The working surfaces: storyboard cards with generation prompts, and a voice-audition card](docs/long_game/img/iteration_surfaces.jpg)

Browse the live versions: the
[storyboard](https://dawndrain.github.io/movie-gen/long_game/storyboard.html),
the [voice auditions](https://dawndrain.github.io/movie-gen/long_game/auditions.html),
and the [animatic](https://dawndrain.github.io/movie-gen/long_game/animatic.mp4)
(the whole film as stills + TTS — the ~free draft everything is iterated on).
