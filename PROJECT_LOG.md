# Project log — dated postmortems, war stories, and corrections

> Addendum (2026-11-11 — The Immortal Snail: outline grown to ~6:20, storyboard v5, the snail kept facing the wrong way).
>
> - Dawn's morning beats (neighbor's kitchen, motel, one move, slights, the cough, bar and race, one-night cell) were agreed as a
>   chat outline first, then boarded: 26 new frames, 61 shots.
> - Her most frequent frame note: the snail was not facing him. Prose such as "its eye stalks point at him" failed in most frames,
>   and "crawling toward the camera" with the man behind it put it backwards. Putting the camera directly behind the snail, with the
>   man beyond it in the same line of sight, fixed all four retries in one roll.
> - Tunnels drawn at shell height on furniture read as wrong: the snail crawls on the floor, so its tunnels sit at floor level.
> - A set described fresh in each prompt drifted (bunk or cot, one toilet or two, door open or shut); one fixed set sentence
>   repeated word for word in every prompt for that room held.

> Addendum (2026-11-10 — The Immortal Snail: plotted in chat, storyboard v3, first Seedance 2.5 "maximalist" clips).
>
> - Plotting ran as a chat discussion before any building (rules of the snail, the spine, the psychology of the turn), then a
>   42-shot storyboard (snail/make_board.py, one Nano Banana frame each) and treatment v2.
> - The lead's anchor came out with a shorter jaw than the clip he was taken from: the prompt attached the clip stills AND described
>   the face ("a broad jaw", "light-brown hair"), and the only close-up was mid-scream. Four re-rolls with the stills and different
>   wording; she picked the four-view sheet whose face panel kept the clip's startled look.
> - First four clips on Seedance 2.5 (omni_reference, start frame + anchor sheets, 720p, 10-14 s): prompts of about 500 words as
>   numbered shots with eyelines, face beats, one camera move per shot, lines with their delivery, and sounds (snail/clips_spec.py,
>   run_clips.py). All four landed in one roll with every cut. Dawn: "this is amazing!", "a gigantic improvement over what we were
>   doing with Antimemetics". 336 cr for 48 s = 7 cr/s.
> - One failure: a mood sentence in the prompt ("All the joking has gone out of him.") seems to have been spoken aloud in the take.
> - A ceramic-to-living-snail transformation worked first time written as a change of substance with a direction (centre of the
>   spiral outward, "nothing cracks, nothing hatches"), from a "moment before" start frame.

> Addendum (2026-11-09b — Eye of Argon Ep 2 notes: ep2_reddit.py -> ep2_reddit1.mp4).
>
> - Cut "Magnificent..." + "Walk, slut."; the flush beat is two new takes (c01d_face: pale, then cherry red, muttering; c01d_belly =
>   the August jiggle_1 candidate); "As always, I speak" = the cast TTS swapped over the take's own line (Seedance had dropped the
>   "I"); the pike passage is played in full over c03x_glaze2 (king's eyes stay human), c03x_pike2 and a black card.
> - Filters: three wordings of the bare-belly prince all came back "nsfw" (the August wording that passed then fails now); a face
>   close-up with the belly out of frame passed first time. A Nano Banana frame + anchors came back "ip_detected"; the same frame with
>   no anchor refs passed. Failed jobs were refunded. Seedance fast mode returned "Not found" all evening, so everything ran std.

> Addendum (2026-11-09 — Eye of Argon: Reddit cut of Ep 1, and an ffmpeg filter-order bug).
>
> - eye_of_argon/ep1_reddit.py builds ep1_reddit2.mp4 for r/aivideo: cold open on a hero frame, title card at the end, half-length
>   cards, no shot labels, kick before "Remove yourself, Sirrah" (Theis's order), short "Hya!", a new wipe insert (b03h_wipe, take c
>   of 3, Seedance std: fast mode returned "Not found" all evening), the Ep 2 eyes-darting clip as the cliffhanger.
> - Bug: `atempo=...,aformat,adelay=N` drops the delay (ffmpeg 7.0.1 and 9.0.2 both), so make_movie's appended narration on dialogue
>   shots played at t=0, over the clip's own line. Rebuilding segments exposed it; make_movie now skips atempo at TEMPO 1.0. After any
>   segment rebuild, silence-detect the dialogue shots that carry appended narration.

> Addendum (2026-11-09 — antimemetics: multi-cut "shot block" takes + nine-angle sheets, tested on four scenes).
>
> - One 15 s Seedance 2.0 std take per scene, written in the Emily2040/seedance-2.0 storyboard grammar (numbered shots, one move each,
>   a lock line per shot), 2 rolls each: Ep 6 obelisk roof, Ep 13 Adam wakes, Ep 9 gigantes from the ship, Ep 3 Grey in the lab. 620 cr.
>   Page with every prompt and input image: antimemetics/_work/skilltest/index.html. Her verdict: obelisk and gigantes "much more epic",
>   Adam "much more intense and dramatic"; Grey's lean-in creepier but wrong for that moment.
> - Failures: the gigantes had no face reference (Ep 9 spec: "never a face, never a close head"; her: "that seems dumb"), and its anchor
>   of eleven in a row became a line of a hundred. The nine-angle kaiju sheet was made from a frame without the women, so the take lost
>   them, and the kaiju's size against the obelisk changed per shot. Rules now in MOVIE_LESSONS (anchors, new angles, scale, examples).
> - Her notes on the current Immemorial kaiju beat, traced through the recovered prompts (_work/skilltest/old_prompts.json): v6_e07k
>   starts with the head already in frame, says "The camera does not move" (27 old prompts do), and nobody reacts; e07 was slowed to
>   80% in fold_v6.py to fill its line, hence the slow motion; Eli's lines over her back are eleven_v3 voice-over acting out the bracket
>   tags ("[rising fear, speaking fast]") in a bright lilting read; d14b + e01 run ~6.5 s silent between Eli looking up from under the
>   canopy and "What do you see?". New rules: move the camera for anything huge, start reveals before the reveal, never slow a clip
>   to fit a line.
> - She is NOT editing antimemetics further for now: the blog post comes first; a remaster waits for a much stronger video model.

> Addendum (2026-11-08 — antimemetics: Ep 13 Ará Orún went to YouTube without its music).
>
> - **Release builds skip post-build steps.** `build_label.py <sub> release` runs only the builder. Ará Orún's sound (the stuck-record
>   violin over the school opening, the hum, the hit, the scream, the phone hiss) lives in `finish_v16.py`, which v16's docstring says to run
>   "then:". The master never got it: the opening sat at -56 dB vs -41 in v16. All 18 masters were compared per second against their cuts;
>   only Ep 13 lost a layer (Lake's post_v9 silence card is -70 dB room tone in the master, inaudible).
> - Fix: v16's finished mix (`sub_araorun/outputs/_v11_layers.wav`) muxed onto the master picture: `13 Ará Orún (sound fixed).mp4`, identical
>   to v16 second for second. `~/Movies/antimemetics_masters/build.sh` now prints `!!` for any finish/post/mix step named in the base spec.
> - Rule: after any release or master build, compare its audio to the approved cut, window by window, before it ships.
> - Same day: the 2026-11-07 screening notes (two viewers who hadn't read the book) are in antimemetics/NOTES_SCREENING_2026-11-07.md.

> Addendum (2026-11-03, evening — antimemetics Immemorial v17/v17f: her v16 storyboard notes + the coda).
>
> - Her notes (a04/a06 OTS onto Marion, a07 reroll, t03p trees + "Mr. Schmuggles", t03 extended line, t03s smirk, t08 heights + no hand
>   holding, d04 less chipper, e03p/e03t/e07 scared, f01/h00 deleted, f01h hand, f02b frames, h02 two calls) and her 2026-10-28 coda outline
>   were done in one evening: 32 new frames (4 prompts per frame), ~40 clips, 6 dubs, two page renders. Straight notes = v17; every new take
>   in place + the coda = v17f; all new takes also sit on their shots' stacks. Scripts: sub_immemorial/_work/v17/.
> - **"Stone" is a prop word.** "Her back against a colossal black stone" put Marion against a boulder in the forest although the start
>   image showed the obelisk's engraved wall; "the black summit of the colossal stone" put black boulders on the parapet. Rewritten as "the
>   sheer wall of black volcanic glass engraved with tiny vertical rectangles" / "the flat roof of the obelisk", both came back right.
> - **Seedance 2.0 fast mode returned "Error: Not found"** on every job tonight, even a bare one; std worked. Std clips with
>   `--generate_audio false` come back with NO audio stream, which breaks take_preview.py and Whisper; add a silent track (anullsrc).
> - **H3 takes no anchor images**, so gen.py refuses an H3 job whose cast shows faces; the faces come from the start frame, so pass
>   `name:inframe` with the reason in the note.
> - The t08 height note ("two feet taller") traced to the clip prompt's continuity line "Moreno is a full head taller than Marion"; the new
>   prompt says "only a few inches taller: the top of Marion's head comes to Eli's nose".

> Addendum (2026-11-02, night — Holdout, animatic v4 from her 35-minute screenplay).
>
> - Her dialogue pass came back as a screenplay doc ("Holdout — Screenplay (35-min cut)", rev 42) rather than a new A/V script.
>   The doc XML marks every speech as a blockquote (speaker, italic parentheticals, lines), so parse_sp.py turns it into an ordered
>   element list, and the shot table (holdout/_work/animatic/v4/shots.py) only says how many speeches each row takes. That keeps
>   every line verbatim and makes the count checkable (311 of 311).
> - 199 rows on 154 storyboard pass-2 frames reused as they were, 7 code-rendered clips, and 31 new frames (34 generations with
>   rerolls, about 71 credits in all with the child voices). 151 of the 337 reads were identical v3 lines and were copied.
> - Runtime came out at 26.2 min against the screenplay's own act estimates (41.5 summed). Act 2 runs 3.4 min against "~8": its
>   montages are a few seconds a shot on the page. Timed from TTS at normal conversational gaps, a screenplay runs well under the
>   writer's guess; read act timings as a ceiling.
> - Nano Banana invents extra names on a written height chart ("Tom '75", "Sarah 1980") and puts babies' marks above the adults'.
>   List the exact labels with "no other writing" and say where on the frame each one sits.

> Addendum (2026-11-02, evening — Holdout, her notes on the animatic's first ten minutes).
>
> - She stopped watching at p2_3: "I don't think it makes sense to watch more until there's some more dialogue." The animatic ran
>   37 spoken words a minute (18 in the first ten minutes, none in the cold open's first three). The story itself is 15,000 words
>   with only ~1,900 of dialogue, and the script voiced nearly all of it, so the gap was in the story's narration. Now a rule under
>   The animatic. The dialogue pass goes to her claude.ai session (story = source of truth); DIALOGUE_BRIEF.md is the paste-in.
> - Two blond six-year-olds in near-identical striped tees read as one boy twice; contrast hair and a solid shirt colour on the sheet.
> - A prop that drifts in size (the spearhead) gets its own sheet showing it in a child's palm and an adult's fingers; close-ups also
>   need its shape spelled out ("narrow lance, parallel sides, concave base, not a broad leaf").
> - The doubling bar: the script said "a thin lower-third bar", the animatic drew a jumping number; she asked for the bar, rising
>   linearly. Implemented as one 8 fps RGBA strip overlaid over the whole cut.
> - NASA's ringtone mp3s (www.nasa.gov/wp-content/uploads/2015/01/590333main_ringtone_eagleHasLanded_extended.mp3, 590331main_
>   ringtone_smallStep.mp3) are public-domain Apollo 11 audio for animatics.

> Addendum (2026-11-02 — Holdout, animatic + code-rendered space shots).
>
> - Animatic from the script's own timecodes: each row held for its window, stretched where TTS runs over (48.9 min). The template's
>   2x-supersampled perspective Ken Burns decoded the 2.7K keyframe every frame: ~35 s per segment. Pre-shrinking each still to 1280x720
>   once cut it to ~7 s. ~110 looping bed inputs in one ffmpeg graph fails; render music and ambience as one bus each (spans never
>   overlap within a bus) and mix three inputs. Native ffmpeg 7 drops -filter_complex_script: use -/filter_complex <file>.
> - Child voices: ElevenLabs voice design blocks any child brief (403 safety) and the Voice Library has no real children.
>   seed_audio with a child's face picture as --image makes a child-pitched read (250-275 Hz); clone that read for every line.
> - Whisper base.en hallucinates on sub-second lines ("How long?" -> a paragraph); recheck short flags with small.en before rerolling.
>   ElevenLabs music refuses prompts naming composers (400); it rate-limits parallel requests (429), so run cues one at a time.
> - Space shots in numpy (holdout/_work/space/space.py): textured spheres, additive splats, perspective camera. Bugs worth
>   remembering: a Fibonacci sphere's first N points are one cap (shuffle); equirectangular u=0 is 180 W; tiles coloured like ocean
>   vanish; time each region's change to when the turning globe shows it.
> - Her storyboard notes: boys facing away from the TV (state "heads toward the TV, faces to the screen, seen in profile"); ungrounded
>   rooms default to a cyberpunk/concrete look ("filthy" people in antimemetics), so name a clean, ordinary look and pass a plate.

> Addendum (2026-11-01, night — Holdout, storyboard pass 2: sheets, era plates, coverage angles, chained scenes).
>
> - Her continuity pass on pass 1, in her words: "the main thing is that we should generate more reference images for everything
>   to get multiple angles, and then actually pass those references in." Specific notes: people vanishing between consecutive
>   frames of one scene (p1_3-p1_5), a reference missing so the model "makes stuff up" (p6_27, p7_3, p7_21, p8_6, p8_9), Dale in
>   full-length jeans because his anchor was waist-up (p1_10), "Tess and June look too similar", "a little weird if Dale wears
>   literally the exact same outfit in every scene across 100 years", the porch inconsistent, the kitchen cramped to one side.
> - Pass 2 (holdout/_work/storyboard/make_refs.py, make_places.py, keyframes2.py):
>   - one 16:9 SHEET per person per era (face close-up + full body front, three-quarter, back) = one ref slot per person, outfit
>     locked to the shoes; ~50 sheets incl. Tess redesigned (Dale's long face, straight darker copper hair), the Novaks, the dogs,
>     and one family_2069 group photo for the 11-person launch-night crowd;
>   - era PLATES all derived from one house picture (porch, doorway and yard agree; outside changes corn -> halls -> dark halls ->
>     prairie) plus a 1969 site aerial fixing the creek's course (in from the northwest, loop round the cottonwood, out under the road);
>   - nano_banana_2_shots coverage per room, cut into nine panels; about half the panels invent a PERSON (a man in the empty 1969
>     living room, a farmer on the porch). Panels with people are dropped before passing (angles.json), since a ref carries its people;
>   - scenes chained: each shot is made FROM the scene's previous frame (FROM table), locked shots from their era plate.
> - Derived plates over-age: "the same house in 2044" came back a collapsed ruin. Say what stays ("the farmhouse stays EXACTLY as in
>   image 1, lived in and kept up; only the halls change").
> - gen.py --cast needs anchors/<name>.png to exist even when the ref is anchors_sets/<name>/sheet.jpg: register every sheet.

> Addendum (2026-11-01, late — Holdout, design round 3 and storyboard pass 1: stand-ins carry their whole state).
>
> - Round 3 (holdout/_work/design/run4.py): 8 house styles (creek-side view derived from each front), artifacts, Cuddlepup coats,
>   new-story locations. She noticed "the first attempt is typically pretty good": v1 is the prompt written closest to the script,
>   so the order is a tell (rule added to MOVIE_LESSONS section 2).
> - Storyboard pass 1 (holdout/_work/storyboard/): one Nano Banana keyframe per A/V row (191, plus 20 pure overlays skipped), from
>   v1 stand-in anchors (make_anchors.py; nothing picked yet) and stand-in place/prop pictures chosen per row by keyword + year,
>   with ~80 hand overrides. Page review/storyboard/ shows each frame's actual inputs from its sidecar.
> - What went wrong: name matching needs overrides (possessives like "Walt bought color" put the dead in shot; "the boys" names
>   nobody); a stand-in plate carries its whole state (the 2032 living room's hospice bed appeared in 2039-2069 until swapped);
>   a single doorway/porch plate keeps the 1969 cornfield in every era; [CODE] rows "on the kitchen TV" render as the kitchen.

> Addendum (2026-11-01 — Holdout, design round 1: variety comes from the prompt, and everyone is cast good-looking).
>
> New original film, Holdout (the director's A/V script in Claude Docs; local copy holdout/SCRIPT.md). Round 1 was 14 designs x 4
> seeds of ONE prompt each (holdout/_work/design/run.py, 112 credits). The director:
> - "It shouldn't just be different seeds -- it should be different prompts, to get some variety. With the exact same prompt these
>   images are coming out extremely similar to each other." Dale's four seeds were the same face four times; June, Ray, Ruth and
>   Craig the same. Only the location plates varied much.
> - "I think the main issue is that these characters aren't beautiful enough ... I also feel like Ray would fix his teeth with
>   future tech ... it's very easy to have very attractive characters." Future medicine keeps everyone fit and healthy too.
> - "The humanoid is also boring and gray." (A matte grey mannequin head in a grey jacket.)
> - The angles of people and locations come after the picks.
>
> Round 1b (run2.py) wrote a shared core per design plus four variant lines (face, build, hair, wardrobe, light), with a casting line
> in every people prompt. Playbook: section 1 (cast good-looking) and section 2 (four candidates, each its own prompt).

> Addendum (2026-10-29 — moved out of the playbook's opening: the one-shot-per-line measurements and the two exchange-clip pilots,
> 2026-10-21). The director read MOVIE_LESSONS.md and asked for rules stated positively, without project history; the rules stay
> there, the evidence lives here, verbatim:
>
> Later films drifted to the opposite: one shot per line, close on whoever speaks, each built from its own start frame. Measured on
> antimemetics (2026-10-21):
> - **The cut rate was NOT the difference,** though I first claimed it was: comparing our 4.3 s shots with The Long Game's 8 s CLIPS
>   ignored Seedance's cuts inside a clip. Measured the same way with a scene detector, The Long Game cuts 11.8–13.3 times a minute
>   and antimemetics 11.0–12.0 (DOGNAPPED 8.3–9.8).
> - **The difference is what a shot holds:** 65% of antimemetics' shots with people hold ONE person, against 41% for The Long Game
>   and 33% for DOGNAPPED. The Long Game's cuts mostly fall inside one generated performance, so people stay put across them. Ours
>   join separately generated singles, which is where people "disappear" (`antimemetics/review/choppiness/`);
> - the camera was still for 68% of the running time, against 14%;
> - the director's top complaint was "it's unclear where the characters are in relation to each other, and they keep facing the
>   wrong way or disappearing ... or they're never shown in the same shot".
>
> Every per-line frame re-invents the room: who is present, where they stand, how tall they are. One frame per exchange can't
> drift that way.
>
> How it has gone so far: two pilots on antimemetics (2026-10-21), one mixed and one failed.
> - **Immemorial v7 ("I think the seedance one is probably better").** Two clips replaced four singles.
>   - Both women were in every frame, and the height ratio held throughout.
>   - Seedance pushed in, then cut out to a wide on its own.
>   - Lip sync was good at medium framing, and correct but softer in full-body wides.
> - **Tombstone barbecue v9 (rejected).** Three clips replaced six H3 singles. The director: "a mess. It's extremely glitchy with
>   Marion, and she's also just randomly standing there talking to no one for half the clip". She preferred v8: "The original v8 is
>   quite good!"
>   - Seedance placed Marion, who has no lines, standing in the open lawn about twenty feet from the grill, facing the camera between
>     the two seated men and talking to no one.
>   - After its own in-clip cut, a SECOND Marion appeared at a different (brick) grill. Her reference image had a grill in it.
>   - The agent's report played this down as "a different grill mid-shot", and I relayed it without looking. A pilot report gets a
>     frame strip from the coordinator before it reaches the director.
>   - The singles the clips replaced were already working, and that is how they lost.

> Addendum (2026-10-28 — a reference brings its whole state along: the Immemorial coda + Tombstone germ-years frames).
>
> - **The director's diagnosis:** "the issue for a lot of these is the part of the prompt *that includes the reference images* ... e.g.
>   using a reference picture of the obelisk that's right on the edge so the characters float or are super precarious, or using a
>   reference picture for Red where he's just dirty and not bloody." Same day, f05b copied rider_wounds' sitting pose.
> - **It happened again in my own batch** (`_work/coda_germ/`, 23 beats x 4 seeds, Nano Banana 2.1, 176 credits; page
>   http://127.0.0.1:8800/review/coda_germ/): both vault refs (q_vault, y_whip0) show Adam with his rucksack, so Adam walked into both
>   w12 takes and a figure stands in the background of w08 s3 and w09 s3, though no prompt asks for a person. Marion's sitting ref
>   (v6_h05b) holds the red notebook, so m07 put it back in her lap after she had put it away. Fixes: w12b = the same refs cropped to
>   leave Adam out (4/4 clean); m07b = an edit of the m06 close-up, which has no notebook (4/4 clean).
> - **Four takes per beat** is now the default for new frames (the director: "a better workflow, and we can naturally keep
>   accumulating an eval that way"). An offline eval item follows from the diagnosis: the shot's intent + its attached refs as
>   pictures -> which ref will cause trouble and why (answer key: her notes on inputs).

> Addendum (2026-10-27 — the vision eval: Claude's facing / on-model / squish misses, measured from the director's notes).
>
> - **Built `vision_eval/`** (README there; page http://127.0.0.1:8800/review/vision_eval/). The director: "claude has struggled with
>   vision tasks, especially for continuity things like making sure that people are facing the right way and that they're on model ...
>   claude couldn't tell when images were squished." Of her ~1,000+ antimemetics notes, 425 are claims that an existing shot is visually
>   wrong. Agents resolved each to the clip she was watching (version from timeline_vN.json + animatic build times, since clips_vN.json
>   key order is not cut order), the shot before it, and the take that fixed it. Synthetic squish/mirror items come from real frames.
> - **Opus 5.5 baseline (~$72 through `claude -p`, images viewed with Read):** on model vs anchor 43% balanced (chance 50%); her facing
>   notes caught 32%; scale 26%; teleport/vanish 48%; the next shot mirrored across a cut caught 47%, but mirroring within one shot 98%;
>   one squished frame 57% three-way (29% at 10% stretch); unprompted, it names her problem 44% of the time. Shown a flipped take and its
>   mirror and told the problem is direction, it picks right 9/10 — comparison works, absolute judgement of one shot doesn't.
> - **A crop confound faked a finding.** v1 of the squish pair zoomed the natural frame more than the distorted one; Opus picked "the one
>   showing more" and scored 3/12, below chance. With equal cropped area it scores 77%. Any distortion eval must hold field of view and
>   softness equal across conditions. A lenient Sonnet judge also counted "the hands look old" as catching "the hands face the wrong
>   way": the spot judge is now Opus and strict.
> - Pending: her audit of the source notes on the page (wrong clip / wrong category marks drop items from scoring).

> Addendum (2026-10-26 night — antimemetics: the stacks round, the player bug, round-2 reshoots, obelisk frames).
>
> - **"A few frames from the previous take" at the start of stack takes was the page player, not the clips.** The director: "a lot of
>   them have this weird glitchy start with a few frames from the previous take. Not sure what's causing that." Frame-diffing the first
>   frames of every cand/*.mp4 showed clean starts. The cause: ep_page_template.html swapped to a take inside its `timeupdate` handler,
>   and timeupdate fires only ~4x/s, so a take started up to 0.25 s late with the cut's old take on screen. Fix: a requestAnimationFrame
>   loop calls tick() every frame, and the take is entered ~1 frame early (it loads over the previous shot's last frame). Headless Chrome
>   (playwright, channel="chrome") measured takes now starting 0.05 s before the boundary. Patched into all 268 built pages by string
>   replacement. Her "a few frames on either end" ENDS were the next shot of the cut (k13a), not a bug. Lesson: when she reports a
>   glitch on review pages, test the player before suspecting the renders.
> - **candidates.json now has a lock** (cand.lock(page)): build agents retiring stacks and reshoot agents registering takes ran on the same
>   chapters at once. Reshoot agents generated first and registered only after the chapter's new page label was up.
> - **Two more stems were frame-locked to old cuts** (the rule in MOVIE_LESSONS): Lake's effects stem ran 0.75 s late from a35 on since
>   v19 moved a34's in-point; fixed in v21 by re-laying from a35. Lake's m18_lift climb still peaks 0.75 s late (not fixed).
> - Round-2 spend ≈ 1,670 credits by the ledger (obelisk frames 66, Tombstone+Ará 214, Wild Light 374, Unthreaded 466, Blood/Brain 581);
>   failed Seedance rolls aren't logged.

> Addendum (2026-10-25/26 — antimemetics: the whole-film notes pass, approved-only releases, candidate stacks, and the parked-notes shoot).
>
> - **Most of the improvements were reverts and deletes.** The director went chapter by chapter and left notes and approvals on every
>   storyboard. Most chapters got better by going back to the YouTube take or deleting shots. Her words: "80% of our improvements ... have
>   just been reverting clips and deletions". Rerolls kept losing to the originals because of a selection effect: the original was the
>   pick of its batch, and each picture fix also re-rolled the performance. Straight notes (swap, delete, flip, trim, small sound changes)
>   now go straight into the next version without a review page.
> - **Releases are approved-only** (antimemetics/release.py). A shot keeps its take if a checkpoint cut had it or she approved it.
>   Otherwise it falls back to the screening take, and new unapproved shots are dropped. Her reason: "I don't want it to be that we go
>   to make the youtube version, and then all these regressions get included in it."
> - **Candidates live on the storyboard as stacks** (take_preview.py for clips; `cand.py still` for start frames, added 2026-10-26). Each
>   one shows its input pictures. Nothing unapproved goes into the latest cut.
> - **Wild Light v16 intro (2026-10-26).** s02's line became voice-over on the hangar (speech_src: v12's read over w01). The tank went back
>   to v12's three takes (full tank, then the close-up with voice-over, then the cower on "incinerate"). The voice-over runs past the
>   close-up, so the close-up hands over to s04c's own silent opening through a `pic` clip insert, and s04c starts where the insert ends:
>   no freeze, no jump.
>   WAR STORY: the first build had 76 shots instead of 66. The wrapper spec did `globals().update(vars(_B))` and then read `_B.SHOTS`.
>   But the update had copied spec_v15's own `_B` (the v14 module) over the wrapper's, so the cut silently came from v14. Wrapper specs now
>   name their base module uniquely (`_W16B`).
> - **Trailer upload master (2026-10-26).** `MASTER_DIR` on ep_animatic alone gives a trailer WITHOUT the orbital strike. From v8 on, the
>   strike is laid after the build by trailer/render_v8.py `strike`, which writes outputs/animatic_vN.mp4. The 1440p master is the
>   MASTER_DIR picture plus that finished mix (`_vNwork/_vN_audio.wav`). Check it: its section loudness at the strike should match the
>   review copy's (-12 LUFS there, against -22 without the strike).
> - **The parked-notes shoot (2026-10-26).** Six agents, one per chapter group, follow antimemetics/PARKED_SHOOT_BRIEF.md. That brief holds
>   the rules: room as pictures and never prose, a Nano Banana 2.1 frame from the previous frame plus one sentence, maximalist Seedance 2.5
>   multi-shot clips, every take on the stack, and no continuity checks.
>   WAR STORIES from the shoot:
>   (a) take_preview.py spliced in ONE shared review/takes/_tmp/. Parallel agents overwrote each other's files, and the result was SILENT:
>   11 stack entries across 6 chapters played another chapter's clip. Wild Light's s04 slot showed Blood/Brain's Red, for example. Agents
>   noticed only when a run crashed. The fix is a per-run tmp dir plus a lock on the shared takes.json, and a checker that compares a
>   frame of every stack file with its source take (the scratchpad's check_stacks.py; 0 mismatches after re-registering).
>   (b) take_preview's loudness match had been failing ever since ffmpeg went native arm64. The new build prints more after the
>   loudnorm JSON, so json.loads raised, the bare `except` set the gain to 0, and every take landed at its raw level. It now uses
>   raw_decode, and every stack clip was re-registered. Lesson: a bare except around a measurement hides a broken measurement.
>   Print the failure.
>   (c) Case Hate Red v16 deleted e04 and e16b, but the ending is ONE rendered sound stem laid on e01 (sound_v13.py). So from e05 on,
>   every event in it ran 2.62 s late: the screaming stopped late, the body drop landed in the next shot, and the "Help." cut was off.
>   It was found only when her e06 music note sent me into the stem. v17 re-renders it (sound_v17.py). Rule: deleting or moving a shot
>   inside a pre-rendered stem's span means re-rendering the stem, not just re-anchoring cues.

> Addendum (2026-10-24 — antimemetics trailer v9: a synchronous session, a timing editor, native extension, and sub-bass).
>
> - **Later the same day (Grey v19, 055 tables).** Grey v19: the b06f "Fuck." became a TTS dub; c04+c04a (two different rooms)
>   became one 2.5 take in c05's white room (v19_c04n, made from a wide master of that room); c08 was re-shot with physical cues (turns to
>   Grey, head in hands). 055: 2.5 video_edit with the d06 master as reference could NOT fix the table geometry in d07/d09/d16 (it returned
>   the same framing), so angle stills came from the master instead (review/sub_055/angles/). A v19 build on native ffmpeg used every core
>   and made her YouTube lag, so builds now run under nice.
>
> The director worked through the trailer live with me (her verdict on v8: "fantastic"). v9 (trailer/spec_v9.py quotes each note):
> - **The ending re-arced.** The giraffe kill and the boat hull are out. Now: the satellite powers up (Blood/Brain v6_sat6), Red taunts "Oh,
>   are we cowering now?" (r12c, lip-synced, held 7 frames longer so the strike isn't abrupt), the strike, then Adam walks AWAY from the
>   crater (v13_r14b_2). She liked it. His line there ("Cool guys don't look at explosions") read badly, so it's muted. He still mouths it
>   in the last second; a Seedance 2.5 video_edit closed his mouth and kept the walk (clips/s04_edit25.mp4, not yet in the cut).
> - **Music sync.** f07 now cuts so the spider's foot lands on the drop (kept). f12's head turn on the drop was reverted: she preferred
>   v8's. The montage now cuts on the build cue's bar accents.
> - **h04 (Marion's hoist).** Six continuations to settle the gun: on her shoulder, the wrong shoulder, chest height, pointing at the lens.
>   Plus four Nano Banana pose stills, which barely moved her hand. Physically, a 1.5 m gun held at 45° puts the grip at her hip. She went
>   back to v8's hoist.
> - **i01 (Kim turns to the lens on "Ideas don't die").** Two last-frame splices, both with a visible jump. The second was spliced on the
>   exact frame and still showed "a very subtle jump". Then the native Seedance 2.5 forward extension was seamless; it's in v9 with the
>   model's own voice. That cost: the line runs slower, i01 +6 frames, i02 -6, and Kim's "die" now sits 0.15 s before Marion's "No".
> - **Old review pages showed the newest stills.** ep_page writes every version's thumbnails to one folder. Fixed with per-version folders
>   (trailer/version_thumbs.py, now run on every page build).
>
> Tools built:
> - **The browser timing editor** (trailer/outputs/page/editor/). She called it "pretty cool", "pretty comprehensive". Its first drop
>   display was wrong twice. First, plain onset ticks hid the drops. Then a sub-weighted score: the "big" drops weren't the ones she
>   heard. Rescored on 180–5000 Hz, it matched her ear.
> - **Sub-bass.** A laptop barely plays below 60 Hz, which explains part of the long "impacts are weak" complaint. A sweep of all 18
>   chapters found 70 sub-only hits; none fixed yet (review/subbass_check/). A missing-fundamental demo (review/bass_demo/) made the
>   orbital-strike fix audible to her: "makes a huge difference". She says Champions also shows a large laptop-vs-headphones difference.
>
> Process: synchronous, one change at a time with her watching, was far faster than agent rounds for timing and taste notes.

> Addendum (2026-10-23 — antimemetics: the friends screening, and the coverage take that finally fixed staging).
>
> The director screened the film for friends on 10-22. Cold Turkey shut the laptop about halfway through, at the hospital. Afterwards she
> wrote her notes by hand, and said that forced her onto what matters instead of minutiae (NOTES_SCREENING_2026-10-22.md;
> review/sweep/<ch>/notes_screening.md). The room loved the rare absurd bloopers. Her three classes of error: (1) the funny bloopers, keep a
> few; (2) the constant, regrettable ones, like lip sync and teleporting; (3) directing errors, where the viewer is confused, the pacing is
> off, a line lands flat, or nobody knows where people are. Eleven chapters were rebuilt in one parallel round (BRIEF_SCREENING.md), each
> judged against the SCREENED label through review/changes/ reels. Then a network outage killed eight agents at once; SendMessage resumed
> every one with its context intact.
>
> What went wrong:
> - **Ojai.** Her notes there were questions about the logic ("what the heck are Red's rules?"). An agent built v10, a reel of 16 changes,
>   and cut the very line she wanted kept ambiguous ("don't send me back"). She said she wanted to discuss the chapter first. Rule: notes
>   about story logic get a beat outline in chat before anyone builds.
> - **Zooms after the line.** The 10-21 camera pass put digital push-ins inside takes she liked, and several start after the line ends
>   ("she's giving the line and then the zoom happens for no reason"). Rule: a push builds into the line and lands on the face as the line
>   lands.
> - **Two shared-tool bugs.** continuity_strips.py cached frames by frame number across cuts, so the v10 strips showed v9's figure.
>   ep_animatic.py skipped the sound effects on every lip-synced shot even with sfx_over=True. That second one left Grey's gag silent, though
>   only 3 other shots in the film were affected, so it isn't the cause of the "weak impacts" complaint.
> - **Compositing into a kept take needs three guards** (gigantes v13): copy the take's audio back on, keep people in the edited still from
>   being pasted in, and line up the horizon (the image edit moved it 80 px).
>
> STAGING, the headline. Her #1 frustration, characters jumping around and facing the wrong way, has one cause. Coverage frames were made
> by editing a crop of an EMPTY room plate and adding one person each time ("add exactly ONE person..."), so every frame placed its person
> from scratch. The Grey debrief had three Kims and two room layouts. What she wants: "1. An establishing shot showing where the frick
> everyone is. 2. then having different angles that respect the master shot." Tests (review/spatial_study/):
> - **Orbit.** A Seedance camera arc around a populated master, with frames pulled as coverage. In the debrief, 2.5 held the line 3 of 3,
>   2.0 0 of 3. In the interview room and on the boat, 2.5 crossed the line 1 of 4 and 2.0 3 of 4, and both invent walls. Raw frames from
>   one 720p arc, sharpened with an identity reference and NO room-plan text, gave the first debrief stills she liked. A prompt carrying a
>   written room plan was "abysmal": Kim teleported to the corner of her desk. Props between the speakers must be dressed out of the
>   sightline in the master first.
> - **Atlabs recipe** (atlabs.ai, 180-degree guide). The populated master is the only reference; each angle is a fresh generation named by
>   its shoulder, screen side and gaze. Screen direction held in 10 of 12 frames, but the camera barely moved, and people shrank, duplicated
>   or stood up: 4 of 12 usable on nano_banana_2. NB: gen.py says "Nano Banana Pro" but calls nano_banana_2.
> - **Higgsfield angle tools.** nano_banana_2_shots gives 9 angles for 4 credits; its top row had correct OTS geometry, but the faces drift
>   younger and it invents action. 3d_jutsu_angles gave a decent OTS but rearranged the desk.
> - **THE COVERAGE TAKE WON.** This is one Seedance 2.0 generation from the populated master, 720p and 15 s, prompted as five explicit cuts:
>   wide, over his shoulder, over hers, her close-up, his close-up. In both scenes every cut held its side, the gaze stayed on the other
>   person and the faces held, at a sharp native 720p. It reproduces what The Long Game got by accident, when Seedance cut between Cass and
>   the two children unprompted. The director: "oh god these are so much better ... I feel like I can *finally* see where people are in
>   relation to each other." Promoted to the playbook (How a film gets made: staging a dialogue scene).
>
> Sources checked: ShoulderShot (arXiv 2508.07597) is the only research on over-the-shoulder dialogue generation, and calls dialogue scenes
> "largely underexplored". The study agent's "Hailuo guide" quote and its Neil Oseman citation could not be found. Never cite unsaved sources.

> Addendum (2026-10-22, afternoon — antimemetics: why every laid-in Marion line sounded "chipper").
>
> The director flagged Marion's voice-over as "too happy", "lilting", "incredibly bright and chipper" in Last First Day, Colourless Green
> and Unthreaded, round after round. Measured (review/sweep/lastfirstday/_work/n3/voice_an.py): every flagged line carried a [bracket],
> so the builder sent it to eleven_v3 (similarity to her on-camera voice 0.64–0.80; her lip-synced lines are 0.87–0.97 to each other). And
> her on-camera voice is H3's low performance converted (158–186 Hz) while straight TTS of the cast voice reads 213–216 Hz, peaks 320.
> Fix: an instant clone of her on-camera voice (ElevenLabs AMD_marion_oncam) reads the line grave and low, converted into the cast voice,
> no bracket: 0.92–0.95 at 143–170 Hz; Gemini, shuffled, flagged only the old reads. Applied to Last First Day v7, Colourless Green v13,
> trailer v6. Same day: clip_speech._words() now spells out any digits ("1600" had been left for H3's invented voice), and its "200"
> replacement no longer eats "2000". Rule promoted to the playbook (Voices).

> Addendum (2026-10-22, midday — antimemetics: Immemorial board check against six floor plans).
>
> The relational check (BRIEF_BOARDCHECK) on review/sweep/immemorial/storyboard2/ for 62 credits. a07's Eli measured 1.19x Marion, against
> the canon 1.096x; w02 was 1.15x, d01b about level. Every earlier attempt to fix these by prompt ("same height as", "the heights from the
> line-up") failed. Measuring in pixels, warping Eli about her feet, then one clean-up edit fixed each first time (now in the playbook).
> The summit stills had Eli on the left in three shots, the only ones that did. The far-valley end frame had a second block in it. Her
> g10 schedule card became Marion smoking: "Sixteen hundred. Time for my inspection of thirty-one twenty-five." (She: "I generally don't
> like these cards.") Shooting the whole board is estimated at about 1,600 credits with retakes. Report: review/sweep/immemorial/boardcheck_report.md.

> Addendum (2026-10-22, morning — antimemetics: We Need To Talk v8, three quiet failure modes).
>
> Notes round on ch 2 (review/sweep/weneedtotalk/build_report_n4.md). A floor-plan pass over the whole O5 office scene found Clay missing
> from 7 shots and Marion from 3 — she had named 4. Three lessons that generalize:
> - **Chained image edits drift magenta.** Each image-model edit pass on a still added about +2.5 red-minus-green; five chained edits made
>   o64 "weirdly graded". A flat colour gain turned the windows green; a per-channel tone-curve match back to the source plate fixed it.
>   Re-edit from the master plate, not from the last edit, or colour-match after every edit.
> - **A cutaway's return names a frame.** When a shot's frame was replaced, the cut back from its cutaway still pointed at the old still,
>   so her last 3.5 s of o23b played over a picture ("her lips don't move"). After changing a shot's frame, grep the cutaway lists.
> - **Naming an off-screen person in a Seedance prompt re-composes the frame.** "a man standing behind her chair" made it invent a new
>   angle showing him (and a second man). Describe only what's in the start frame; put off-screen people in as eyelines.

> Addendum (2026-10-21, night — antimemetics: blind round 2, H3 dubbed vs Seedance, and two quiet bugs).
>
> The director asked how good H3 is "after laundering through the dubbing". Round 1 had H3 in its own invented voices against
> Seedance in the cast voices. Round 2 (review/blind_models/round2/) is fresh takes: one new take per model of the same 13 Ep 1 lines,
> shot from the September start frames and prompts plus " (Take 2.)" (ep1/h2h3_take2.py, 747.5 credits, 26 of 26 jobs OK). H3's speech is
> converted with clip_speech.py exactly as the film does. Round 1b holds the September pictures with H3 now dubbed.
> - **The September start frames are not in ep1/frames/ any more.** Those are later redesigns. The originals are in frames/_prev2 (debrief)
>   and _prev3 (reception and office), identified by matching each September take's first frame (mean abs diff about 2/255 against 60–90
>   for the current frames). Hughes has been recast since September, so his Seedance ref is hughes_3.mp3 converted to his current voice.
> - **Round 1's marks never saved.** She marked on the :8800 make_browser server, which is static and answers a POST with 501. The page
>   fell back to localStorage and said nothing, so no labels.json existed and Reveal never unlocked for us. A fallback that writes through
>   review_server.py on :8123 was added afterwards. Verified in headless Chromium from both ports. The marks were rebuilt from the chat
>   verdict. Blind pages should be opened on :8123.
> - **clip_speech.locate() caches word timings by clip STEM.** Two different clips with the same name in one work dir (h3/a07.mp4 and
>   seedance/a07.mp4) silently share one transcript. The first round-2 build trimmed every Seedance clip to H3's timings, which clipped
>   Seedance's "Later." Give each source folder its own work dir.
> - **Whisper and resemblyzer in one process deadlock** under the Intel conda (0% CPU, forever). Run the speaker check in its own process.
> - Conversion QC: the timing holds (envelope lag within ±10 ms on every line). Whisper hears every converted line, with one exception:
>   the short exclamations in c13's fresh H3 take ("Object what?" → "object was", "Oh! Right!" → "Honger! Right!") mangled, while H3's
>   raw read was clean. This is the known short-line failure.

> Addendum (2026-10-21, evening — PLAYBOOK: why the films got choppy and still, and the rewrite).
>
> **The question.** The director asked how MOVIE_LESSONS.md differs from the version right after The Long Game (40ccaec, July 20; 387
> lines, now about 1,100).
>
> **The finding.** The still-camera rule is OLDER than The Long Game. The first commit (July 12) says to write "locked-off static camera"
> unless you want the drifty push-in, carried over from Egil's Saga and Homo Sapien. The Long Game's prompts mostly predate it and have no
> camera line.
> - On July 31 the A/B showed that "static" froze whole scenes, so the rule became "the camera does not move". That made stillness work
>   reliably, which is why every film from DOGNAPPED on got stiller.
> - The per-line cutting came from antimemetics alone:
>   - SUB_BRIEF's stacked rules ("one start frame, one action, one line" read as a cut per line; a speaker's frame is TIGHT; singles after
>     one wide);
>   - H3 for all dialogue, chosen on a September test of single talking heads ("more lifelike").
>
>   CORRECTION (same evening, from the choppiness analysis): measured with the same scene detector, The Long Game cuts 11.8–13.3
>   times a minute against our 11.0–12.0. Its 8 s figure was CLIP length; Seedance cuts inside its clips. The real difference is that
>   65% of our shots with people hold one person, against 41% for The Long Game and 33% for DOGNAPPED.
>
> **What the shared playbook got wrong.** It never wrote down the Long Game method, and its camera section was a recipe for holding still.
> The singles and H3 rules were never promoted into it, so outside users inherited only the camera habit.
>
> **The rewrite** (pending commit):
> - "A clip is an exchange, not a line", with the Immemorial v7 Seedance pilot as evidence;
> - the camera section rewritten so movement is the default and stillness a choice, with the measured still-share table;
> - "Check positions as a sequence, against a floor plan" promoted from the antimemetics briefs;
> - a Seedance/H3 routing note;
> - the dubbing law amended for the clip's-own-speech exception;
> - tools/mv_clips.py and mv_storyboard.py no longer default to "Locked-off static camera". It was also the banned phrasing, and the
>   storyboard used "slowly".

> Addendum (2026-10-21, afternoon — ANTIMEMETICS: what didn't work, and the continuity checker). (a) The moving-camera pilots FAILED on the
> director's eye: Fresh Hell v11 (79% -> 27% still, ~990 cr) and Ojai v6 (~745 cr) bolted camera moves onto the old one-person shot list;
> 13 of Fresh Hell's moves were prompted face push-ins ("too many zooms"), people stayed "unbothered", and it stopped being scary. Reverted
> (Fresh Hell v12 = v10 + one pan; Ojai v7 = v6 minus 18 digital zooms). The Long Game's flow came from STAGING: several people sharing the
> frame in a 10-12 s multi-beat Seedance clip, the model moving the camera itself. Camera % is not a goal. (b) Whole-chapter reboards
> (Immemorial, Wild Light, Tombstone, Unthreaded) reset the error rate instead of lowering it: every regenerated still is a fresh roll;
> she found two obelisks, wrong heights, edge-of-cliff staging. Verdict: incremental, note-driven fixes on existing cuts; boards only for
> broken or new scenes; full boards are menus. (c) Our review checked shots one at a time against their prompts, so it never asked her
> questions ("where did everyone go?"). continuity_strips.py + continuity_check.py lay each scene out as first/last frames and ask only
> relational questions; blind against her 83 storyboard notes: v1 45% caught (33% strict), v2 69% (52% strict; tuned on the same chapters,
> so an upper bound), ~90% of findings true but half trivial. Now a required finish step (BRIEF_NOTES2.md). (d) Notes she attached to MAYBE
> marks ("Moreno looks weird in f04") were never built: a defect named on any mark is a fix (BRIEF_T3BUILD.md). (e) The machine: the whole
> toolchain (ffmpeg, Anaconda) is Intel under Rosetta; 13 parallel x264 encodes hit load ~180 and throttled; ~/.local/bin/ffmpeg caps
> concurrency (its first version broke stdin pipes from Python: background jobs in non-interactive bash get /dev/null unless `<&0`).
> Lid-close on battery froze every agent for 1.5 h; a bus wifi drop killed eight agents at once (resumed via SendMessage).

> Addendum (2026-10-21, later — ANTIMEMETICS: the dad-notes continuity jobs). Hughes named on screen in ch 1 (the debrief caption as a
> transcript header + a rendered ID badge insert; the book names him only on the page) and a 1.6 s flash of his ch 1 face under "Bart Hughes"
> in ch 2; three cutaways of Ulrich in ch 14's calls (ch 15's own frames and its own take of the s09 line, so ch 15 pays them off), her voice
> left as the phone-treated TTS and her muted pictures TIME-WARPED to it; Marion's death storyboarded (the bomb is ch 6, not ch 5 as the request
> said). LESSONS: (a) lip-sync a muted take to a different read with an MFCC DTW per phrase (librosa), not hand word-anchors from whisper, whose
> word starts after a pause run 0.1-0.5 s early; nearest frames, not blends (blends ghost the mouth); (b) Gemini's lip-sync verdicts are noise:
> three runs said "lags 3-4 frames", "lags 6-10", and "her mouth never moves" on a take where it plainly does. MEASURE instead: mouth-ROI frame
> differences vs |d envelope| of the voice, cross-correlated over +/-8 frames, calibrated on untouched H3 takes (they score -1..+1); the first
> warp led by 2 frames, Gemini's suggested "+3 frames" made it 4.5; (c) on a busy machine ffmpeg rawvideo PIPES died empty with ENOSPC ("No
> space left on device" with 130 GB free: kernel pipe buffers exhausted by parallel agents); write frames with cv2.VideoWriter to a file and
> encode that (sub_araorun/render_v9.py).

> Addendum (2026-10-21 — ANTIMEMETICS: "the camera doesn't flow"). Her dad found the film less fluid than The Long Game and DOGNAPPED. Measured
> every shot of all three (ORB+RANSAC global motion per shot; Gemini for shot size): the camera is still for 68% of antimemetics' running time
> (We Need To Talk 93%, Ojai 86%) vs 14% for The Long Game and 34% for DOGNAPPED; shot sizes and angles are about the same. Cause: antimemetics'
> shoot.shoot() defaults to cam=STILL ("The camera does not move."), a rule born of Long Game-era wandering cameras, so stillness became the
> default instead of a choice. His concrete reference: the Long Game village pan to the touched woman as the man points. A one-chapter pilot of
> motivated camera moves (follow the look / the point / the walk) is running on Where Have You Been (v11); no series rule until she signs off.
> Other dad notes: the chapter jumps disorient (trial order with Ojai+Immemorial early already exists in make_screening.py); make Hughes's
> identity clear; make Marion's death in Colourless Green unmistakable; give SCP-4987 a visible form.

> Addendum (2026-10-20 — ANTIMEMETICS: the director's watch-through, notes round 2). She re-watched from the top and gave notes per chapter, one
> fixer agent per chapter (review/sweep/BRIEF_NOTES2.md; notes verbatim in review/sweep/<ch>/notes2.md; reports build_report_n2.md). LESSONS:
> (a) "grimy" strangers in the lake and Colourless Green were stills BORROWED from Episode 2, whose style line ("a grounded science-fiction
> thriller") dirties ordinary people; never reuse another chapter's frames without checking them against this chapter's look; (b) "torch" became a
> burning brand AGAIN (Blood/Brain s12/s14/s17b) despite the playbook rule, and a car came out right-hand drive: SUB_BRIEF now has an
> AMERICAN-NOT-BRITISH rule; (c) a lake close-up had been MIRRORED in an old fix, turning him away from her: check mirrored takes for eyelines;
> (d) bracketed directions route a line to eleven_v3, a different rendition of the voice: the "off" first lines of Marion (ch 2, lake) were both
> bracketed; (e) Kling U-turned a wide-open camera-relative run ("toward the camera"); a fixed END frame with the runner gone fixed it;
> (f) asked for a pull-back, Seedance ENDED the move on the start frame instead of starting from it (used the second half, slowed); (g) her dad's
> notes: his three favourite scenes are all two-people dialogue (the debrief, O5-8's office, Fresh Hell's meeting), and the debrief has the most
> uniform shot lengths in the film (median 6.6 s), so "static scenes of the same length" is not a shot-length problem; she will ask him which.

> Addendum (2026-10-19, evening — ANTIMEMETICS: building the director's approved staging, batch 1). She marked 100+ of the 223 type-3 proposals
> (review/sweep/labels.json); per chapter an approved_b*.md (proposal + her verbatim note, note wins) went to a build agent (BRIEF_T3BUILD.md, 300 cr
> cap): 14 chapters rebuilt (Immemorial v6, Wild Light v10, Blood/Brain v8→v9, Tombstone v6, Champions v6→v7, Colourless Green v10, Ará Orún v8,
> Last First Day v6, Case Hate Red v8 + an ENDING STORYBOARD (19 stills, not shot), Lake v9 (+ the MIX PILOT), Fresh Hell v8, Unthreaded v8,
> SCP-2256 v10, Where Have You Been v9). LESSONS: (a) the lake was loud not because of its bed but because the builder levels each action clip's
> OWN sound to -24 LUFS, 5 dB under talk, and never ducks it — the pilot mutes non-speech clips and lays one designed stem; music there went from
> 5.7 min to 70 s; music covered 70-98% of most chapters (review/sound/); (b) she dislikes ticking clocks in beds: removed in 8 chapters (ch 2
> left); (c) a generated "build to a hit" peaks and FADES on its own: align its loudest second to the cut (sub_unforgettable/spot_v12.py) — and
> score to the cut: a cue that runs under a gag kills it; (d) never trust a metric over her ear on a take she liked — but also LOOK before you
> say it's restored: my s58 crop was written for 1280x720 on a larger source and showed only sky (Fresh Hell v7, reverted); (e) a sweep agent
> rewrote the packet's reviewed-cut label, which silently mis-maps every timestamp on the page: packets are read-only to builders; (f) the gang
> came back as posed line-ups until each person's distance was named and "not a line-up" said; "re-render this crop as a sharp photograph"
> added a photographer behind Marion; (g) H3 refuses "kill myself"; Kling played "rears up" as a body sitting up; nobody could make a hum
> recognisably Bach. Kling 4.0 is not on Higgsfield yet (2026-10-19); untested there: Wan 3.0 / Prime, MiniMax H3 Max.

> Addendum (2026-10-19 — ANTIMEMETICS: THE WHOLE-FILM SWEEP). The director, after marking the reviewers' findings on ch 5: the notes fall into
> (1) recurring goofs, (2) continuity, (3) staging that does not land, "the thing I'd expect a director to actually do"; "apply this process to the
> whole movie while I'm at work". Done in one day on 18 chapters: a review packet each (review/sweep/<ch>/: the cut, shots.txt with every shot's
> intent and lines, the book chapter; sweep_prep.py), Gemini on types 1–2 (sweep_gemini.py), a Claude reviewer on types 1–2 and a separate Claude
> "director" on type 3 per chapter (BRIEF_T12 / BRIEF_T3, walled off from the notes), then a fix agent per chapter (BRIEF_FIX: verify first,
> cheapest fix first, 120-credit cap, new version + page + Gemini pre-screen). Ch 2 reviewed only. Results: 223 type-3 proposals (66 rated
> impact 3, 53 free) on review/sweep/ for her to approve; 182 type 1–2 problems fixed across 17 chapters (each chapter's fix_report.md), about
> 25 findings rejected as false on inspection (mostly Gemini "lips don't move"), about 1,250 credits for the day including ch 5 v8. Her first
> read of the proposals: "a lot of these notes are pretty fantastic ... you're finding a lot of scenes that could land much better!"
> LESSONS the fix agents logged: (a) a bracketed TTS line is eleven_v3, an audibly different rendition of the cast voice; dropping only the accent
> words is not enough — no bracket for lines that must match on-camera speech (playbook rule rewritten); (b) H3 reads "3125" in digits as
> "three-two-one": spell numbers out; H3 refuses "kill myself"; (c) a bed defined as dict(other_bed, start=X) inherits the other's END and can
> play 0.5 s (Ará Orún had no room tone for two versions); (d) voice conversion converts only the words whisper matched: a British spelling
> ("Manoeuvre") stays in the raw take's voice; (e) a character-sheet fix leaves old clips carrying the old note (Adam's clutch survived in d01,
> s06a, s06c); (f) Gemini's male/female and accent calls flip run to run — decide with a speaker embedding (resemblyzer); resemblyzer and
> faster-whisper in one process hang under load; (g) the builder's room tone is ~-80 dBFS by design (anti-digital-black, not a bed): dropouts
> are gaps in a chapter's own beds, fixed per chapter; (h) ep_frames.py crashes after writing frames when a spec has no COPIES (harmless);
> (i) Nano Banana puts a phone in the wrong hand of a camera-facing man; profile staging fixes it; H3 "glance over his shoulder" turns him round.
> And the director caught what nobody did: ch 1's opening file was still text pasted over a photographed CRT, overrunning the bezel — now
> rendered full-frame on ch 5's database page (sub_055/render_file_v6.py, v6). Neither reviewer was asked about the screen itself.

> Addendum (2026-10-18, late night — ANTIMEMETICS: Gemini against a blind Claude, Case Hate Red v6). (1) THE COMPARISON: three fresh Claude
> reviewers, walled off from the notes, each given one cut (ch 5 v6, Blood/Brain v5, Case Hate Red v5) and the same brief as Gemini, frames +
> whisper + loudness + pitch at will. Against the director's 26 checkable notes: Claude blind about 12 full + 4 partial; Gemini's best single run
> about 7, four Gemini runs pooled about 9.5; the two together about 16. Claude measures (mouth strips, LUFS, F0) and reads story order; Gemini
> hears voices (Kim's VO accent, Adam's two timbres, "SCP-321" for "SCP-3125" in ch 5 c01b). Cost: Claude ~150-200k tokens and ~20 min a cut;
> Gemini Flash ~130k cheap tokens and ~1 min. NOBODY caught: s01a's teleport, s17b's scale, r12s's confusing gash, r15's hair, Kim off-model in
> the two-shot, b07, c15's lips, c15's jump back to playing. (2) THE PRE-SCREEN EARNED ITS KEEP the same night: on Case Hate Red v6 Gemini caught
> that the new c19r put a full-haired stranger beside Adam instead of Luján (an edit of a CROP that had cut Luján's face off invents a face: give
> the person's portrait as a reference); on Blood/Brain v6 it caught Red's two new lip-synced lines going out UNTREATED (the builder treats TTS,
> not clip speech; fold.py's possessed graph had to be applied by hand: possess_v6.py) - which is what the director had heard as "Red's voice is
> off". (3) ELEVENLABS MUSIC IGNORES A COMPOSITION PLAN'S INSTRUMENTATION: asked for orchestra -> orchestra drops out -> violin alone, both takes
> were violin alone throughout (Gemini listened). It also refuses a composer's name with a bare 400. The fix was an excerpt of the OLD concerto
> where its own orchestra stops (found by asking Gemini second by second): one piece, as she asked. (4) A rule I broke again: say("a",...) carries
> Adam's "soft, quiet" voice description, so a scream prompt through it is self-contradictory; c32b states the scream plainly.

> Addendum (2026-10-18, night — ANTIMEMETICS: a machine that watches, and Kim's accent). (1) GEMINI WATCHES WITH SOUND: blind test on
> the two cuts the director had just noted (ch 5 v6, Blood/Brain v5), antimemetics/gemini_watch.py, key in ~/.gemini_key. One run catches about a
> third of her mechanical notes; the union of four runs about half (lips not moving in the two-shot, the keycard held, Kim's voice changing,
> random cutaways, the hand bandage, the weak strike, the pendulum not reading, Red's voice). It never caught motion inside a shot (d09's 180,
> s01a's teleport), scale (s17b), hair length, or story intent (e09's neck, b07). It adds plausible finds she did not list (old man's hands on
> Kim's knife, one reaction shot used three times, a two-slot toaster for "four slots", the recording's clock running backwards, Adam's voice
> alternating between two timbres = TTS vs converted). Flash at HIGH media resolution beat Flash at MEDIUM; Pro was no better than Flash; giving
> it the shot list with the intended lines removes false alarms on intended effects and lets it check words against picture. ~130k tokens a run.
> Reports in review/gemini_test/. (2) KIM'S BROOKLYN WAS IN THE TEXT: his lines carry "[faint New York accent]"; a line starting with "[" goes to
> eleven_v3, which PERFORMS the bracket, and it plays "faint" as thick. Lip-synced lines only use the bracket as a prompt to the video model.
> Accent directions belong in the video prompt and the voice choice, never in a TTS bracket.

> Addendum (2026-10-18, later — ANTIMEMETICS: ch 5 v7 "inverted containment", Blood/Brain v6). (1) TWO-SHOT REGRESSION: v6 pulled ch 5's
> opening back to a two-shot "closer"; at that scale Kim went off model, Marion's lips stopped moving, and she held her keycard to the reader for a
> minute. Brief rule N: one silent establishing wide, then singles; the prop appears on its line. (2) THE JOKE WAS IN THE CUT TEXT: the entry on screen
> already said nothing may leave the room, but Kim only READ the last line, over TTS ("a really intense Brooklyn accent"). Now he reads the
> no-information rule and the purge on camera (H3, his own converted voice), the screen between his reads. (3) LEFTOVER FRAMES: two copied frames
> were not what their names said ("broken arithmetic" was a grimy man in a workshop; v_flash was a grimy couple) and the house STYLE ("grounded
> science-fiction thriller") pushes ordinary people toward dystopian grime: rule O, a REAL style for cutaways. (4) THE 3125 SET, a pilot of a visual
> language: spores everywhere outside the room and none in it (rendered as a particle overlay; Seedance drew a few specks), the list shown ordinary
> then RETURNED TO with its shape in it, black rectangles, eyes as holes, the black-green branching hand descending through a red gash. Image edits
> keep failing in the same ways: a black rectangle on a wall becomes a TV, black-hole eyes become sunglasses (fixed by naming what it is NOT and by a
> second edit on the face). (5) THE ROOM'S RULE: "God, my eyes hurt" inside the shielded room contradicts "the only room where 3125 is not present";
> the book is ambiguous (she "gets up and moves offscreen"), so the line now plays over the EMPTY room after the door, before the purge flash.
> (6) Blood/Brain: the hand errors came from the CANON SHEET ITSELF ("his bad hand ... he mostly keeps it held against his chest"; v5's "bandaged like
> a mitten and held against his chest") riding in every prompt: a character sheet sentence is an instruction to every shot. New sheet ADAM8: both
> hands ordinary, arms loose, longer hair, no holster (he loots the gun on screen). Her direction: lean into comedy ("Adam deserves this after being
> tortured for two years"): Goodnight Moon to the gash, a waltz cassette for the worst driving, the vending-machine smash that was pointless, an SCP
> binge, the handset toss, "another bullet wound", an epic strike (Seedance x3 + a generated 12 s strike sound, not a rendered 100 ms flash).

> Addendum (2026-10-18 — ANTIMEMETICS: audience notes, ch 3 v10, the kaiju's heading, Eli round 3). (1) OVERCORRECTED: the director's v8 note
> about a18's one-off woman was read as "populate the canteen"; v9 put eleven extras in, and her reply was that the canteen "is supposed to be almost
> empty, because there are very few antimemetics staff left since they've been picked off one by one". The room was right; only the one-off was
> wrong. When fixing "X appears only once", the cheapest fix is to plant X in the existing wide, not to change the world around X. (2) Editing the
> crowd DOWN failed: "keep only four of them" left seven to ten on eight of nine frames. Nano Banana removes a class of people reliably and counts
> badly. Going back to the v8 plates (three far researchers) and staging a18 at their table worked first time ("remove everyone at the table except
> her and the two across from her": name WHICH people, never how many). (3) a20 retaken twice on the empty plate: both times Grey stood up BESIDE the
> table (the plate seats him at its end), losing the phasing she liked; v9's "turn and follow" take didn't phase either. Fix: CHAIN, keep v8's take
> (which phases) and shoot a continuation from its last frame (he turns and follows), joined into one 10 s shot. (4) Spotted cues are cut to spans:
> two spans changed (6 -> 10 s, 19 -> 25 s) and were re-spotted (spot_v9.py v10 g9_rise g9_soothe). (5) THE KAIJU'S HEADING: the "second wide" came
> back as a copy of its reference frame, and both walked AWAY from the stone down their own trail; it is coming FOR the stone. New k7_side without
> the copied reference; Veo held the heading, Kling turned to camera midway. (6) Eli round 2 (new close frame, five voices) was no better and the
> H3-voice clone sounded lower-fi; her real complaint was the LATER lines. Round 3 keeps her voice and re-takes e03/e09/e13/e17 in their own framings.
> (7) AUDIENCE (Dawn's mom; a friend): the SCP numbers confuse (the cut SAYS 055, 4739, 2256, 3125, 4987, 4051 aloud); what the Foundation is
> doing is unclear (mnestics both perceive AND remember; amnestics forget; both at once is confusing); 3125's many forms read as different monsters.
> Liked: the de-aging, Kim ("he's smart"), the giant spiders. Proposals sent; nothing changed yet (series-wide = pilot rule).

> Addendum (2026-10-17, late — ANTIMEMETICS: ch 3 v9, the starveling, Eli's takes). (1) THE EMPTY CANTEEN, AGAIN: v8 "fixed" a18 by
> putting Kim's target in a lab coat, but the room was still empty in every other shot, so she was still a one-off. The book had the answer all
> along (the ten new hires at one table, a few instructors, otherwise deserted): one populated bible plate (u9_a23), every canteen frame edited
> from it, a18 at the group's own table, sixteen canteen clips re-shot. The bible edit dropped GREY twice (an edit that adds people can silently
> delete a principal); a PIL composite of just the group region into the original frame fixed it. Edits of different cameras copied the group to
> different distances until each same-camera frame took its people from a sibling frame of the same camera (u9_rise). Brief rules L and M.
> (2) c09 had Grey alone in a room we could see all of: the frame sheet now checks heads against the scene's cast list. (3) FLASHBACKS from the
> book: Kim reads the dead men's notes aloud ("Combat knife and Glock. If you're reading this, it didn't work, and I'm dead"; the botanist's
> "whatever I can find that's heaviest. There's video."), then we see how it went, the CRT one as CCTV of the very lab whose floor has the
> smashed set. (4) GREY'S MUSIC was a two-minute Sonilo bed meandering under the scene; now five short cues generated to the cut's spans, the
> table talk unscored. (5) a20b: the room fades round Grey, then he walks at the lens in the dark (a green-key edit only half keyed: masked by
> 'not green-tinted', aligned by a scale/shift search; Seedance refused the black-void walk as IP, H3 shot it). (6) KAIJU: design 2 picked; the
> image model kept the rider man-sized against a ten-metre head until an EDIT shrank him; a ref image anchors its camera, so 'from behind' came
> back as a front view until the front-view ref was dropped; Seedance swayed the giant in place, Kling 3.0 and Veo 3.1 walked it. (7) ELI: the
> voice candidates only re-voice a take, so new takes first, close and directed hard, in H3 and Seedance, then converted into each candidate.

> Addendum (2026-10-17, night — ANTIMEMETICS: ch 3 v8 and the ch 12 continuity post-mortem). (1) GIANT THINGS NEED A BIBLE: in Immemorial
> every frame redrew the stone (a 91 m block from the air, a 3 m slab at the threshold: "sometimes it's 10 feet wide, other times 300") and the
> kaiju ("looks completely different" every time: four unrelated designs). (2) DIALOGUE SCENES NEED A CAMERA MAP: every angle in the corridor
> looked at the same door, so the reverse shots put it behind both women. (3) Check frames BEFORE video. Written into SUB_BRIEF as I, J, K; the
> ch 12 rebuild waits on the director's kaiju pick (review/immemorial_bible/). (4) VOICE CONVERSION KEEPS THE PERFORMANCE: a "flat" converted
> line may be a flat take; the voice page puts raw take, converted and a more expressive conversion side by side to tell which. (5) The
> lip-synced-clip conversion also re-voices any speaker given a stand-in cast voice (the gentle trailer's subject became Hughes).

> Addendum (2026-10-17, later — ANTIMEMETICS: four chapters of notes in one evening: Champions v4, Wild Light v7, ch 7 v7, Unthreaded v5;
> the gentle trailer). Lessons:
> (1) A PIC-INSERT CLIP CAN VANISH SILENTLY: ch 7 g04's second picture (clips/g04_x140.mp4) had been deleted, and the builder held its last frame
> for seconds ("an awkward couple of unmoving seconds"). ep_animatic now exits on a missing pic-insert clip.
> (2) A DUBBED SHOT RUNS ITS PICTURE CLIP'S LENGTH: m06b's dub (9.9 s) over a 6 s insert lost its last words. When the dub is longer, join the
> picture (insert + cutaway) into one clip first (sub_champions/clips/v4_m06b_pic.mp4).
> (3) RETAKES NEED NEW PROMPT TEXT (the never-resubmit guard returns the same file); H3 failed the two-word "You're here." twice ("You have
> monitors.", "It seemed to lead my field.") and got it on take 3.
> (4) A TTS LINE OVER AN INSERT SOUNDS LIKE A DIFFERENT ACTOR than the lip-synced lines round it (Champions m06b, Wild Light k12/k16): dub
> every such line from a throwaway close take of the same character.
> (5) GEOGRAPHY OF A METAPHOR: in heaven "you last as long as somebody DOWN there remembers you", but every thread had been drawn going UP. Check
> that a visual rule points the way the line says.
> (6) THE DIRECTOR'S STRUCTURAL NOTE MATCHED THE BOOK: ch 7 as a mystery (the numbers falling, nobody knows why) before the camera, then the
> realisation; that is the SCP file's own order. Read the source's order before restructuring.
> (7) A WORD CAN FILTER AN AUDIENCE: the director's mother heard "antimemetics" in the trailer and decided the film was too scary. A gentle
> trailer (trailer_gentle/: comedy of forgetting, the pet, the gigantes, Marion and Adam; no spiders, guns or blood) cut entirely from chapter clips.

> Addendum (2026-10-17 — ANTIMEMETICS: the Wild Light v6, young look A for Marion and O5-8, and the memory beat). The director picked
> look A for both. 17 frames edited to the young look from their own plates + the y8 portraits; 17 clips re-shot from the ORIGINAL prompts with the
> young descriptions swapped in (shoot_v6.py), and three new shots for "unclear that she was losing her memories" (k13b the drug hits her, k17 the
> book's "We don't need to remember why. Got it?" restored on a two-shot, k18b she reads her own palm as if someone else wrote it). Lessons:
> (1) IDENTICAL PROMPTS COLLECT EACH OTHER: the same edit text on eight plates (only the refs differed) let the never-resubmit guard hand three
> frames their siblings' images (y6_r05n came back as y6_hq35, y6_v2_mech as hq36's edit). Prompts are now unique per shot and ep_frames refuses
> duplicates. (2) "KEEP EVERYONE ELSE AS THEY ARE" IS NOT ENOUGH: two de-age edits invented extra people (two men behind the glass, a woman on the
> stairs); "Do NOT add any people: exactly the same people as in the first image" fixed one. (3) A BACK-OF-HEAD SHOT WOULD NOT EDIT: three tries
> at v2_mech (her knot, from behind) gave extra people and then a floating head; k10 keeps its grey-streaked original, which is too small to read.
> (4) Cost came in above the estimate (~150 quoted for A, ~300 spent): every shot where a face reads had to match its neighbours, including the
> medium two-shots where she is not speaking.

> Addendum (2026-10-15, later — ANTIMEMETICS: chapter order and time cards; the Wild Light 2008 looks). The director asked whether to re-sort the
> non-chronological chapters. Kept the book's order (each flashback lands just before the present-day thread needs it), with two changes. Lessons:
> (1) SMALL LOWER-LEFT TIME CAPTIONS DON'T REGISTER: ch 10 opened on "1995 · TWENTY YEARS EARLIER" and ch 13 on "ONE YEAR LATER", yet the jumps
> confused her ("14 -> 15 was very confusing"). A time jump gets a FULL-SCREEN card with an absolute WHEN in big type (make_screening.py).
> (2) A RE-ORDER IS AN ASSEMBLY CHOICE, not a re-shoot: make_screening.py's ORDER list builds the whole film with cards. Trial: Ojai and Immemorial moved
> up before ch 5 (Immemorial ends on the walk to the 3125 inspection; the rider's two gunshot wounds come from Ojai). Check what a moved chapter
> depends on before suggesting a move: Immemorial alone would have shown Red's wounds before Ojai gave them to him.
> (3) CARD TIMEBASE: a card at ffmpeg's default 1/12288 timescale ahead of 1/24000 chapters doubled every frame (206 min for 106). See the playbook's concat rule.
> (4) AGE UNDER A MASK: in Wild Light the germ covers everyone's eyes, so "younger" has to read from hair (no grey), jaw and neck, and wardrobe.
> A face-only de-age would be invisible in the wides. Edit the grey-backdrop identity portraits first, test each look in an existing close-up, and
> have the director pick before re-shooting.
> (5) THE CUT LINE THAT CARRIED THE PLOT: "We don't need to remember why. Got it?" was trimmed for length, and with it the only signal that Marion
> is wiping her own memory at the end ("unclear that she was losing her memories again"). When trimming dialogue, keep the lines that state what is happening.

> Addendum (2026-10-15 — ANTIMEMETICS: trailer v5 reviewed (v3 still preferred; "make the clips v3 uses better"), the monitor round, and ch 2
> v5 from the director's second notes. Lessons:
> (1) VOICE OVER A WIDE SOUNDS WRONG ("too perky because it can't sync to her lips"; o48b-d "their mouths aren't moving"): a TTS line over a shot with no
> readable mouth never matches the lip-synced lines around it. Keep the wide and DUB it: shoot a throwaway close H3 take of the same line, STS it, lay
> its speech over the wide (ep_animatic clips.json "speech_src"/"speech_ss"; slow the wide a few % if the line runs long). The director asked for
> exactly this: "I definitely don't want to lose ... these zoomed out views of the whole scene."
> (2) VIDEO MODELS RE-DRAW SCREEN TEXT AS GIBBERISH: every Seedance monitor take that corrupts its text ends non-English. Real text = a blank-screen
> plate + the page composited on to the glass in perspective (trailer/render_monitor.py: auto screen quad, plate falloff kept, digital glitches).
> (3) H3 FAILED BOTH 4 s JOBS (and twice before at 4 s); the same prompts at 5 s went through. Shoot H3 at 5 s minimum.
> (4) H3 FILLS A SCRIPTED PAUSE WITH INVENTED LINES ("There is none", "Are you certain?") in the speaker's own voice. Harmless when the shot is cut
> to the scripted words (the builder keeps only located lines), but never let a take with a pause play uncut.
> (5) SEEDANCE TOOK THE GUNSHOT when it was written as "knocked backward twice as if shoved hard in the chest", without "fires"; it even drew a muzzle
> flash. The second flash was painted (render_v5.py o58).
> (6) CONTINUITY OF A STANDING THIRD PERSON: Clay "disappears when he should be behind her" — every single and wide in the stretch after he holsters
> needs him placed (soft behind her by the door), and when he moves (to the desk) her eyeline follows him rather than him jumping back.

> Addendum (2026-10-11 — ANTIMEMETICS: the whole film screened for friends (one loved it; another: "still a draft", continuity errors and AI voices
> distracting), then the director's chapter-by-chapter notes, worked as one parent plus a fork per chapter (ch 2-17 in one day). Lessons:
> (1) PARALLEL CHAPTER FORKS WORK when each owns one directory, logs to NOTES_BY_CHAPTER with a targeted insert, and shared decisions travel by
> message or a shared file (ULRICH_VOICE.md: one voice across ch 14-15; sub_casehatered/frames/n_mob5.png: one mob across ch 13-14). Cross-chapter
> continuity is the parent's job: tell every fork the new canon (Kim's navy wardrobe, fingers CRUSHED not severed, giraffe gigantes).
> (2) ON-SCREEN NOTES WITHOUT A VOICE NEVER WORK: the director flagged them in ch 5 (b05), 12 (g11), 17 (c02, s21a, r17). If text matters, a hand is in
> frame and the character reads the key words aloud; otherwise cut it.
> (3) SEATING CONTINUITY in meeting scenes (ch 16: "10-20 continuity errors with where people are sitting and standing"): every start frame is generated
> on its own and nothing makes them agree. One populated master per story state, a written seating chart in the spec, every frame cut or edited from
> it (the ch 5 blocking pilot, applied to every room with more than two people).
> (4) THE BUILDER SKIPPED SFX ON CLIP SHOTS: ep_animatic dropped a shot's sfx list whenever the shot had unmuted clip sound (ch 3's jump-scare sting,
> ch 7's shutter and lowing, ch 9's lock clunk never played). Now opt-in: sfx_over=True. ElevenLabs effects arrive ~10 dB hot (the sting peaked +3 dBFS).
> (5) THE STILL CACHE only refreshes when the source frame is NEWER: restoring an older correct frame silently keeps the bad cached copy (ch 2 had six).
> (6) "WHITE NOISE": the generated beds were the source: prompts asking for "computer fans", "air conditioning whoosh", "ventilation", "gas hiss"
> produce broadband hiss under whole scenes. Prompt beds as hums, clocks, wind, creaks, and say "no fans, no hiss". (The builder's own room tone is a
> -74 dB rumble above 4 kHz: not it.) A bed prompted with the word "silence" comes back silent (ch 9).
> (7) MUSIC PROMPTS THAT ASK FOR "A NURSERY TUNE REMEMBERED WRONG" OR "A LULLABY" PRODUCE A LULLABY: the director heard one under the 3125 reveal (ch 5,
> copied into ch 11; ch 7's "walkers" too). Dread cues: no tune, no music box, no bells.
> (8) VIDEO-MODEL REFUSALS: H3 refused "I could kill myself in here" as nsfw twice (route the line to TTS over a shot where the mouth is hidden);
> Seedance refused a gunshot (ch 2) and a man walking across an office (ip_detected, ch 5: H3 took it).
> (9) EXPOSITION: the director wants the ideas understood "even if it means a couple more exposition dumps". The book usually has the line (ch 5's
> recording explains inverted containment, the poison coating, the amnestics): restore the book's sentences before inventing.
> (10) TWO SPEAKERS IN ONE H3 PROMPT SHARE AN ACCENT: Adam's British cue bled into Marion (ch 10). One explicit accent cue per speaker, US spellings
> for American characters.

> Addendum (2026-10-08, night — ANTIMEMETICS: a screening night; the director watched ch 9-16 back to back and sent notes as she went).
> Built tonight: ch 9 v4 (21 lines re-blocked to two-shots), ch 10 v4 (the roof on one geography; "Show me the door" said TO him), ch 13 v4 (the
> drop, the stomp, the five closing in at the wall, ch 14's opening with the same five), ch 12 design round 2, ch 14 v4 in progress. Lessons:
> (1) BEFORE SHOOTING A "MISSING" HALF, LOOK IN THE OLD EPISODES: "do the second half of chapter 14" was already in ep5's spec, lip-synced
> (the chalk conversation), and the book tells that scene TWICE (ch 14 from Adam's side, ch 15 from Marion's): our sub-films had kept only
> ch 15's telling, which is why ch 15 "circles back to Adam". (2) A character known by two names reads as two people: the film calls her
> Ulrich everywhere and "Daisy" once, so the director asked whether to cut "Daisy" (she is Daisy Ulrich, and she runs ch 14-18). One name.
> (3) Fixing one beat can break the next: c16b (all seventy drop their instruments) was cut in before shots that still showed them holding
> instruments, and started SEATED after c14 had them standing; the continuity sheet caught it. Insert a state change only where every later
> shot agrees, or re-order (the drop now follows Luján taking the violin). (4) The image editor would not empty the hands of a crowd in two
> tries: restage (a low crop on the feet and the fallen instruments made the better stomp anyway). (5) ep_frames DEDUPES BY PROMPT TEXT: three
> frames given the same edit prompt with different refs came back as one image ("collected, not re-submitted"): make every prompt unique.
> (6) Seedance refused a hand close-up as ip_detected; H3 took it. (7) A sound the director loves can outlive its clip: the old violin crunch
> laid on the re-shot stomp, offsets matched by envelope peak (70 ms, 150 ms). A real generated SFX (ElevenLabs sound-generation) replaces the
> synthetic "hit" that sounded "like a toy hammer"; ep_animatic.sfx() now takes "file:<path>". (8) Shell: zsh does not word-split $vars and
> macOS bash 3 has no associative arrays; write share-encode loops as explicit calls. (9) The book answers most "why is this here?" notes (the
> skull is a Vegas room, not inverted containment; ch 8 is the 3125 file and so repeats ch 5): answer from the text first, then propose.

> Addendum (2026-10-08, evening — ANTIMEMETICS: why the blocking keeps failing). The director on ch 5: "it's uncomfortable
> not just having Kim and Marion on screen together... I think we overdid something at some point when trying to write up a
> guide for how to do blocking", then: "Marion is in front of the tube thing, and then we cut to Kim... and she's weirdly not
> in front of the tube thing anymore?? ... He also weirdly jumps back in the next clip a05. And then in a09 he's talking to
> no one haha." Diagnosis: no single rule in movie-gen-text/MOVIE_LESSONS.md's "procedure" (copied into SUB_BRIEF.md) says
> "shoot singles", but six of them stack into it: "a speaker's frame is TIGHT" (a lip-sync constraint written as a staging
> rule), "one start frame, one action, one line" (a cut per line), "the editor seats ONE added person reliably", "the
> LISTENER on screen ~40%" (implemented as cut-in reaction singles), "each has their OWN background", and an ep_validate
> metric that rewards speaking shots that leave the speaker. The continuity bugs share the root: plates are EMPTY and each
> frame adds only its own speaker, so f_kim_med (ch 5 a04) faces the tube with Marion's spot empty; each frame places Kim
> independently (desk, then a chair by the window, then standing back); and f_kim_med was reused for a09 after Marion had
> entered the tube. ep_continuity compares neighbouring clips AFTER shooting; nothing ever recorded who SHOULD be visible.
> Proposed (awaiting her go, ch 5 tube scene as pilot): populated blocking masters (both principals on their marks, one
> forward and one reverse) per STORY STATE, with every closer setup cut from or edited off them; frames tagged by state, and
> reuse across states is an error; a floor-plan visibility table checked against every start frame before credits; dialogue
> as longer two-shot takes; singles reserved for emotion and Adam's-POV Marion.
> PILOT RESULT (same evening, she asked "have you redone the start of episode 5 yet?"): ch 5 a02-a09 re-made from f_ante_two (the
> populated master): 4 room states, 7 clips, ~170 credits, every spoken clip 95-100% on the first take, and ep_continuity's sheets
> clean at every cut for the first time (both people in frame at every cut; Kim's walk in a05 lands where a06 finds him). What the
> method caught BEFORE credits: generated reverse angles put a SECOND airlock on the wall the camera stands against (all three
> attempts; painted out with a remove-only edit), and the ep2 master gave Marion black glasses (identity re-render with her
> portrait). Close two-shots = edit the WHOLE master (move one person), PIL-crop, then one "re-render sharp + identity" edit with
> both portraits: sharper than the crop, people and room unchanged. Two same-angle shots back to back (a02 -> a03) read as one
> continuous take, which is fine. Not yet promoted to MOVIE_LESSONS: awaiting her verdict on the pilot.

> Addendum (2026-10-08 — ANTIMEMETICS: a notes day, fifteen chapters touched while the director was at work): her three
> batches of personal notes (sorted into antimemetics/NOTES_BY_CHAPTER.md with NEW / PASSED ON / IN CUT / BOOK / CONFLICT tags)
> became new cuts of ch 2, 3, 4, 5, 6, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, plus a ten-mockup page for ch 19's "gap" and a
> 34-still monster design round; roughly 1,400 credits by my per-job count. Mid-day blocking note, verbatim: "there are still *a lot* of scenes where
> we weirdly don't see the two characters in frame together... the jumping back and forth between characters has felt kind of
> purposeless" (a cop show: ~90% of shots hold both people somehow), then "we can still show singles sometimes... if there's real
> emotion or drama", and "I *really* like when we see Marion from Adam's perspective". New shots were staged accordingly.
> Lessons: (1) a shot backed by another film's clip plays the WHOLE clip unless clips.json gives it a "t": the Class Z flash
> burst first ran 3.4 s a flash; (2) a new shot id that matches an OLD clip file on disk is silently SKIPPED by shoot.py
> (ch 18's "e09" collided with a v1 take): name additions with a suffix (e08b); (3) the video model will not "rise like a
> marionette" (it just stands up), but it collapses beautifully: shoot the puppet-collapse and REVERSE it; (4) "one-on-one with
> a recording" = composite the recording clip onto a laptop screen in an over-the-shoulder plate, frame by frame at the same
> timing, and cut to it with pic=@same-offset so lips stay in sync (ch 5 render_v3.py); (5) words that must be unsayable get
> EATEN on film: static over the word span (word timings from the transcript) + the file-screen corruption over the mouth
> (ch 9 render_v3.py); (6) generated frames for the red-world chapters came back in grey daylight twice: a RELIGHT edit naming the
> rust sky and the blood-red raking light fixed it; a monolith that floated twice was restaged on the ground (law: after two
> rewordings, change what happens); (7) a placeholder FRAMES entry with no source on this machine (w_track, ms_count) can be
> recovered from frames_from_clip/ for use as a start frame.

> Addendum (2026-10-07 — ANTIMEMETICS: "why are there all these filthy
> people replacing good clips"): the director found a scruffy stranger in
> an olive jacket in sub_055 x05 (her favourite gag: the reader goes blank
> and bobs her head to a tune) and in sub_weneedtotalk r07 (the reception
> clock). Nothing had been overwritten; two gaps from the machine move
> stacked up. (1) Some CLIPS existed only on the other machine. x05's
> three H3 takes had been re-collected here into clips/_takes/ (one 11 s
> job was submitted three times during the 2026-09-22 503 backlog), but
> the PICK (take 1, copied to clips/x05.mp4) happened there and was not
> in the text bundle, so the STANDINS build fell back to the shot's still.
> (2) That still was a placeholder generated as if it were a prompt. On
> 2026-10-04 a fill pass "regenerated missing frames" and sent every
> FRAMES entry it found to Nano Banana, including ~165 whose prompt is a
> PLACEHOLDER ("(copied from ep1: a researcher reading the file...)",
> "(made by prep.py: ep2 pw_floor)", "(RENDERED by render_text.py...)",
> "(a CROP of ...)"), with no refs. The model answered every one with the
> same generic post-apocalyptic survivor: the wall clock became a woman
> kneeling at a coffee table, Ara Orun's redaction pages became ruined
> cities, ep5's redaction frames had "BARS ON BLACK" painted on them.
> Repair, no credits: x05 = take 1; Ojai's four "possessed" Red clips
> re-made by fold.py (clips.json byte-identical); all placeholder frames
> moved to frames/_bad_oct4/ and remade from their real sources (episode
> copies, prep.py, make_indicator / make_redaction / make_board_text /
> render_text / render_screens / make_graf / make_lamps / redact.py, the
> crops); six with no source on this machine put back and flagged
> (immemorial a_marion + c_29x, lake g_a_empty + g_fb_44_bomb, unthreaded
> m_ref, colourlessgreen v_flash); Champions b02w, Colourless Green b07c
> and Fresh Hell v2_s27 (only on the other machine; the CLI lists the
> last 100 video jobs only) point at their raw takes. Ten chapters
> rebuilt as animatic_fixed. Guard: ep_frames.py now refuses placeholder
> prompts. Lessons: a FRAMES entry is not always a prompt; a "fill the
> gaps" pass must route copy/crop/render entries to their scripts; and a
> machine move must carry the PICKS (which take became clips/<id>.mp4),
> not only the takes.

> Addendum (2026-10-07 — ANTIMEMETICS sub_055 v3: the sketch test restaged,
> the antimeme composited): The director's note on ch. 1: the sketch
> artist should look at the photo and we see a hazy figure; when he looks
> down to draw, OUR view of it disappears and his pencil stalls; then a
> second look. Built as a locked-off over-the-shoulder Seedance take (12 s:
> up, down, up, down, pencil laid down) plus an H3-silent face close-up,
> ~80 credits. The figure is NOT asked of the video model: s_ots (empty
> white cell in the photo) and s_fig (the same frame, the photograph edited
> to hold a hazy figure) are differenced, the difference masked to the
> figure, and ADDED to every clip frame with an opacity keyed to his head
> (sub_055/sketch_fx.py). Head pose read off the clip by template-matching
> his EAR (match score drops from ~0.95 to 0.60 when the head tips down) —
> a cheap pose detector for any "visible only while X looks" effect; the
> photograph's own template match showed the camera truly locked (0 px
> drift), so a static overlay sufficed. Adding a difference rather than
> pasting a patch keeps the clip's own grain and light under the figure.
> GOTCHA: ep_frames.py dedupes by PROMPT; after re-rolling a plate, the
> frames edited FROM it came back "collected, not re-submitted" — the old
> images, built on the old plate. Change the dependent prompts (or the
> dedupe key should include the refs). Also: this machine lacked x05 and
> d01_c, so v3 builds with STANDINS=1 exactly like the restored cut; and
> make_index.py silently shrinks the review index to whatever review/sub_*
> symlinks exist (it went to 2 films before the links were restored).

> Addendum (2026-09-19 — MiniMax H3 price re-check: the "3x" is stale):
> Asked why we never switched to H3 after it narrowly won the champions
> blind (3 firsts vs 2), I repeated the August reasons — 3x the price, and
> start/end frames can't be mixed with references. Re-checked both on the
> CLI. Price: H3 is now 2 cr/s at native 2K — a real 5 s job moved the
> balance by exactly 10 credits, matching `generate cost` (16 cr / 8 s).
> That is ~1.3x Seedance 2.0-fast and cheaper than 2.0-std; the new
> minimax_h3_max is 12 cr / 8 s at 480p. Constraint: unchanged, verbatim in
> `model get` for both variants. So cost is no longer a reason; the recipe
> is the only one. A job flagged "nsfw" (an empty Pacific beach at dusk,
> no people) was refunded in full. Lesson: prices in memory go stale in
> weeks — re-quote AND balance-diff before repeating a cost argument.

> Addendum (2026-09-19, evening — UNSONG recast from the library, all 26
> voices): Dawn independently re-derived the attractor finding ("the voices
> you get from prompting elevenlabs are drawn from an extremely small set")
> and asked for every Unsong voice redone. `unsong/make_library_voices.py`
> imports the Antimemetics machinery rather than forking it (PREFIX made
> configurable; preview cache shared), and adds what that round lacked:
> no actor twice across the cast, and voices cast in other films excluded.
> 104 reads, ~35 min, zero API failures. The tag-ranked picks are
> narrator-flavoured: want-words like "cold/deadpan/weary" almost never
> appear in library tags, so Jane drew four warm hosts and McCarthy's
> deep-register slot was filled by a voice literally named "Pirate" (the
> playbook's original pirate, back again). The `search=` keyword query fixed
> what filters couldn't: "deadpan"/"cold serious" for Jane, "child" for
> eight-year-old Sohu (the library has "very young" narrators; filters alone
> gave adult women), "asian american"/"chinese american" for Lin. Keyword
> hits still need a sanity read of the NAME — "deadpan" returned a
> "Motherly, Soothing" voice. Same session: alternate anchors. White hair
> drags age — three of four Comet King candidates briefed "mid-thirties,
> white hair" came back 55-65 until the prompt said the hair is "natural
> born coloring, not age" plus "smooth unlined youthful skin"; and
> character words like "resting scowl" bake a grimace into an anchor (use
> "face at rest, brow smooth"). Uriel scale studies
> (`unsong/make_uriel_scale.py`): "five hundred feet tall" in the prompt
> does nothing alone — first rolls were a crisp man-sized angel pasted
> behind an oil rig, and a bust floating in cloud. What sold size: a
> known-size yardstick SHARP AND DARK in the foreground (platform,
> helicopter, kayak in the palm), the giant pale/low-contrast/blue with
> "miles of haze like a distant mountain range", cloud bands crossing
> and hiding parts of him, and framings that cannot hold him (robe hem
> as a surf-beaten cliff; over-the-shoulder down to a toy boat).

> Addendum (2026-09-19, later — ANTIMEMETICS casting round 2: gaunt men
> are celebrities, and ethnicity isn't a filter): Picks: Kim = Tex (kim_7,
> "for now"); Marness SWITCHED to Wyatt, Frank now the alternate (account
> voices renamed to match; voices.json is truth). O5-8 looks C/D/E: the
> "tall, gaunt, long-faced man of 55" brief returned a Peter Capaldi
> lookalike (grey swept hair) and then a Nick Cave lookalike (slicked black
> hair) on consecutive rolls — an unnamed description that lands in a thin
> region of face-space resolves to whoever famously lives there. Both
> shelved in anchors/_prev/, never shown as candidates. Fix that worked:
> change COLOURING to one with no famous owner (pale sandy-red, freckles,
> blond lashes) and keep the bone structure. O5-8 voices: round 1 was four
> smooth executives, none picked, so round 2 (`--more`) searched DIFFERENT
> briefs (quiet/measured, hollowed-old, British) instead of deeper into the
> same one; "transatlantic" is not a library accent (pool 0). Small parts
> cast (Clay, Li, old Marness, Sanchez, Lujan, Bochner). Li: the
> accent=chinese filter returns accented narrators, not Chinese-AMERICAN
> actors — that fact lives only in free-text descriptions, so use the
> `search=` keyword and hand-pick (`--ids`); 4 of 6 hand-picks then failed
> the quality() gate, so budget 3x. pick() doesn't dedupe actors across
> characters (Matthew Schmitz turned up a fourth time). Monsters: only the
> Hughes-organism has lines, and it is a TREATMENT of Hughes' cast voice,
> not a casting — his read as a vocoder modulator over noise / detuned-saw
> carriers (make_organism_voice.py); Gemini still transcribed the static
> and blended variants verbatim, the pure mosquito one garbled.
> Same-day picks: O5-8 = look C (promoted to the canonical `o5_8` anchor,
> A/B/D/E to _prev/) voiced by Severin — a BRITISH read from the round-2
> "different brief" search, after four American executives drew no pick;
> old Marness = Spuds Oxley (not the same-actor Wyatt read — a voice seam
> across the on-camera de-aging to solve in the mix); Clay = Deon M; Li =
> Richard Yu; organism = variant 3 (whine riding on static).
> Last three cast: Lujan = Edoardo, Bochner = Nicole, Sanchez = Nik. Two
> director notes exposed holes in the audition chain. (1) Nik "needs to be
> louder / kind of muffled": his read was -33.7 LUFS against a field of
> -15 to -25 — HF was fine (-15 dB), he was just 17 dB quiet, and quiet
> auditions as muffled. Reads were never loudness-matched, so every
> comparison so far had a loudness bias. Fixed: level() gains each read to
> -18 LUFS (static gain + limiter); all 81 existing reads re-levelled.
> (2) Jeff "a little echoey": quality() has NO reverb measure — room echo
> fills the gaps between words, which only nudges the SNR number (preview
> 40.9 vs the 38 floor; his READ measured 34). Added a second gate on the
> read itself (read_dirty, ⚠ on the page); it flags Jeff, and also two
> standing picks marginally (Jim/Barsin SNR 35, Jenifer/Ulrich HF -32).
> (3) "Some of these are just a little monotone, not low quality per se"
> (Quang Anh, Keith, Cooper — all three wore my ⚠ "noisy/dull" tag). The
> tag conflated two recording defects and implied a third thing it never
> measured. Tried to measure flatness: 10-90th percentile F0 spread in
> semitones put her three mid-pack (5.4 / 6.1 / 6.6 st) with several PICKS
> below them (Edoardo 4.4, Tex 5.0, Dominic 5.1) — pitch range is not what
> she hears. Gemini absolute ratings were useless too: E=8-9 for all eight
> clips, monotone or not (it flatters; no anchor). So: no instrument for
> liveliness yet — the director's ear is the gate. Tag reworded to name
> the actual defect ("dark mic" / "room noise/echo") and nothing else.
> (4) CALIBRATION: the director hand-rated all 30 flagged reads on a
> 5-step scale (antimemetics/auditions_lib/quality_labels.json). Result:
> the gate has NO ordering power inside the set it flags — Spearman vs her
> rating: HF -0.11, SNR -0.07, a decay-slope reverb proxy +0.13, envelope
> range -0.21 (n=30, all p>0.25). Half the flags were false alarms (15/30
> "okay" or "good"; Keith at HF -41 dB is "good", Tom at HF -13 "unusable").
> The +0.4 correlations that appear when her PICKS are added as "good" are
> selection bias, not signal. Gemini did no better: a forced-critical
> 8-defect checklist + 1-5 overall gave rho 0.07 — it answers
> "slight, slight, none…" for nearly every clip. So as of today there is
> no automatic instrument for library-voice quality; the numbers catch
> only gross cases and the ear is the gate. Missing piece: she only rated
> FLAGGED clips, so recall is unknown (Brady J, unflagged, was "somewhat
> poor"). First attempt at a blind page reused the 52 unrated AUDITIONS —
> the director: "can you do fresh voices? These aren't blind." Right: she
> had heard every one with its name and tag attached. make_quality_blind.py
> now pulls 40 never-heard library voices with NO gate applied (the set
> needs the awful end too), one fixed line, levelled to -18 LUFS, opaque
> filenames (b01..b40, key in auditions_lib/blind/_key.json), with a free
> text "what's wrong?" box per clip. Ben resolved: "bad".
> BLIND RESULT (39 of 40 rated, auditions_lib/blind/_ratings.json): the
> UNGATED library is mostly fine on its own — 1 unusable, 6 bad, 13
> somewhat poor, 15 okay, 4 good. The gate barely moves that: passers
> average 2.48 vs failers 2.25, okay-or-better 13/23 vs 6/16, and 4 of the
> 7 bad-or-worse clips PASSED it (preview HF rho +0.20, SNR -0.10, n.s.).
> So the gate is a mild lean, not a filter; what keeps bad voices out of
> the film is four candidates per role and the director's ear. Her call:
> "it's fine if like a third of the voices are still mediocre. So let's
> stop worrying about this." CLOSED — gate stays as a cheap pre-screen, no
> further metric work. Keep: loudness-levelling, and honest tag wording.

> Addendum (2026-09-19 — ANTIMEMETICS casting review: library voices are
> real, and so are their bad microphones): The director picked 10 of 12
> roles by ear from the library round (Sloane/Marion, Dominic/Adam,
> Erby/Hughes, Plain/Gauss, Kira/Moreno, Jim/Barsin, Luke C/Hostile,
> Jenifer/Ulrich, Frank/Marness with Wyatt as alternate, Jawhny/Grey —
> added as AMD_<char>, ids in antimemetics/voices.json) and flagged that
> "*a lot* of these have very poor audio quality". Measured: two failure
> modes — noisy rooms (Lee: 24 dB speech-to-gap SNR) and muffled
> band-limited mics (Eddard Voss: nothing above ~2 kHz) — and the actor's
> own preview shows the identical defect, so it is the SOURCE recording,
> not our TTS call. Her ten picks were nearly all in the clean half: the
> ear was already doing the screening the script should have. quality()
> gate added (preview HF >= -30 dB, SNR >= 38 dB); 9 of 20 Kim round-two
> candidates failed it. Kim ("a little bit more asian"): six new reads
> from Asian-American and light-Korean-accent voices (kim_5-10); one read
> (Keith) came out duller than its preview, so the gate is a filter, not
> a guarantee. O5-8: she read the anchor as "a (masculine) woman" — my
> "perfectly symmetrical unlined face + close-cropped white hair" is a
> Tilda Swinton recipe; canon withholds his looks but he is he/him.
> "Strange" must come from proportion and stillness, not from smoothing
> the face — smoothness reads as androgyny. Alternative o5_8_b generated
> for her call. Also learned: library voices don't use voice slots, so
> yesterday's add->TTS->delete dance was unnecessary.

> Addendum (2026-09-18 — ANTIMEMETICS: the cast goes to the library, and
> refs carry their age): The director, reviewing casting.html: "if you use
> a prompt to generate a voice through elevenlabs, then you basically just
> end up with one of ten different voice presets" — the attractor-pool
> finding, rediscovered by ear on auditions made a week BEFORE the
> embedding study. All 12 roles recast from the Voice Library via
> antimemetics/make_library_auditions.py: search shared-voices by
> gender/age/accent (pools of ~200), rank by description keywords (+acting
> use-case, -novelty tags: asmr/gamer/meditation), download the top 45
> FREE previews and measure F0, pick four spread across the character's
> target register, then add -> TTS the audition line -> DELETE (48
> candidates > 41 free slots; owner/voice ids live in library_cast.json
> for re-adding winners). ~11k chars total. Gotchas: one read came back at
> -44.7 dB mean (F0 script read it as 0 Hz — a 0 means "check the level",
> not "no voice"); loudnorm'd. One actor (Matthew Schmitz) surfaced under
> three different voice_ids for three roles — dedupe by voice_id doesn't
> dedupe the PERSON. Picking is by metadata + pitch only; the ear is the
> director's. Same session: she noticed the young Marion/Adam anchors
> "don't look that much younger". Canon: married 1995, "seventeen years",
> so the present is 2012 and both are ~50; the Fresh Hell flashback
> predates the wedding, so ~30. The era variants were reffed from the
> age-50 anchors with "but aged 30" and the ref dragged its age along
> (she read ~40, he ~50 — and wore his wedding ring before the wedding).
> Re-rolled with the youth spelled out physically and low-balled to 28;
> old versions in anchors/_prev/. Promoted to the playbook.

> Addendum (2026-09-05 — SKYLIGHT v7: the doors gag, the gray, and real
> voices): The director asked for the Severance nod (Macrodata / Microdata /
> Mesodata Refinement doors) as if it were new — it had shipped in v6 as a
> single 5s empty wide (a04b_wings) and never registered. Lesson: a gag
> the director described as a SEQUENCE ("a door, then a door, then a door,
> where she works") dies as one establishing shot; it's a rhythm joke and
> needs three cuts with the character in them. Restaged as a04b_macro /
> a04c_micro (she walks past, 2.5s / 2.0s) / a04d_meso (she goes in,
> 3.5s, locked). Text held on the first roll for the two walk-bys; the
> punchline roll wrote "MESODATA REFINEMENT: G-1483" on the sign (the
> model fused the sign with her badge) and turned her to camera — fixed
> by "exactly and only ... (no other words or numbers on the sign)" and
> staging her from behind mid-stride. "Still all gray" note: phase A is
> graded at saturation 0.35 on frames whose grey-blue shirts carry almost
> no chroma, so not only does the compound read gray, the phase-G "the
> shirt's blue quietly returns" payoff never shows either (f02b_lucy at
> G is still gray). Built a decision page (make_color_compare.py →
> color_compare.html): free grade knob (0.35/0.50/0.65) vs a baked-in
> hue (cornflower / sage regens of a08 + a05, shown under A and G).
> Sage is indistinguishable from current (the anchor pulls the hue back);
> cornflower is clearly a color; the a08 cornflower sketch dressed the
> two colleagues in scrubs — the anchor-less "identical X-shirt uniform"
> phrase reads as medical. Recommendation on the page: cornflower frames
> + phase A at 0.45. Voices: the director called Ray's designed voice
> (slot-1 male attractor, exactly as the 2026-08-24 embedding study
> predicted) "abysmal ... doesn't sound like how any real person talks"
> and asked for REAL voices. ElevenLabs' Voice Library has thousands of
> professional clones of real actors (GET /v1/shared-voices, category
> professional/high_quality, filter by gender/age/accent/use_case; POST
> /v1/voices/add/{owner}/{voice_id} adds one to the account, ~40 slots
> free on the pro tier). Eight conversational American males added as
> SKY_ray_* and TTS'd on his b06+b08 lines → ray_auditions.html. This is
> the escape hatch the playbook's attractor-pool finding asked for:
> leads from non-design sources. Also flagged by the director: the
> assembly-hall tech era drifts per frame ('84 Macintosh with Apple logo
> next to a late-90s PC running a modern video-call UI in f02c_call)
> because ASSEMBLY only says "ordinary beige desktop computer" —
> era-ambiguous props must be pinned in the constant or the model picks a
> decade per frame. Tooling gotcha: a `(cmd && cmd) > log &` launched
> inside a backgrounded shell is NOT killed when the wrapper exits — it
> detaches and keeps running invisibly. I assumed it died and relaunched,
> so both runs generated every frame (~6 wasted credits) and the stray,
> still holding the OLD a04d prompt, overwrote the approved reroll four
> seconds after it landed; the seg contact sheet caught it (restored from
> outputs/raw by timestamp). Never `&` inside run_in_background; check
> `ps` for gen.py before relaunching. Screening note, same night: "no
> sound at all for the first minute" — the compound plays hum-only by
> design, but the generated hum bed is almost entirely sub-150 Hz
> (>1 kHz at -67 dB), which laptop/TV speakers cannot reproduce, so the
> load-bearing bed was literally inaudible on the director's screen.
> Fix: hum_loop is now DERIVED (make_ambience.derive_hum) from the
> stitched bed (kept as hum_sub_loop) + itself one and two octaves up +
> a 300-2500 Hz pink-noise air band; humwarm/humdark re-derive from it.
> Energy above 300 Hz in the opening rose ~9 dB. Lesson for the playbook:
> audition every ambience bed on laptop speakers, not headphones, and
> band-check low drones (`highpass=f=300,volumedetect`). And the
> director wanted score when she first sees the sky — "the hum IS the
> score" was too pure: the wonder cue now plants at a03_skylight and
> cuts at the doors gag, so its return at the run reads as a callback.
> animatic_v8. Ray recast the same night: eight library voices →
> three finalists (Stokes/Cooper/Boyd) → round-2 page with each reading
> ALL his lines stitched into the real exchanges with G's takes (the
> in-scene stitch is what made the pick easy; a solo audition line
> didn't). Cooper (126 Hz, quickest read) chosen over Stokes (106 Hz,
> too close to the Operator's 103). animatic_v9. Then the live
> screening-notes round (v10/v11): compound sat 0.35→0.50 (B1 0.65, F
> 0.25 moved with it), phase G to 1.0 + warm ('the end should be raw'),
> the night bed re-briefed without crickets (they read as a
> rattlesnake at the crossing), Ray's face drift fixed (b04/b09 had no
> ray anchor AND the RAY constant never said 'beard' — the anchor lost
> to the text in b09 even once the ref was added; identity constants
> must name every feature the anchor shows), the manuscript title page
> re-briefed from 'tall ornate hand-inked capitals' (came back typeset)
> to hard-pressed ballpoint with SOLARA struck through, and a
> concrete-vs-liminal-office pilot (liminal_compare.html) because the
> director asked whether all the brutalist concrete was 'a little
> much' — it is; sage-green drywall + drop ceiling reads Severance AND
> answers the color note. INCIDENT: a str.find-based prompt edit
> matched the shot's PHASE_OF entry instead of its FRAMES entry and cut
> ~570 lines out of spec.py (untracked, no backup). Recovered by
> exec'ing __pycache__/spec.cpython-312.pyc into a namespace and
> re-emitting the lost section as literals — values verified identical,
> comments for that stretch lost. Lessons: anchor edits on the
> unique ' "shot":\n' FRAMES form (leading space) or use a parser;
> and commit skylight/ — spec.py has been untracked for a month.
> Second race the same hour: a make_images run that started before a
> prompt edit regenerated the retired frame with the OLD prompt (it
> imports spec at start; skip-if-exists sees the moved file as
> missing). Move frames only when no generator is running.
> Awaiting: liminal verdict, Cuddlepup-tab shot, terminal-era call.

## 2026-09-05 — Amigara: Japanese-language cut with English subtitles

Director's experiment: the whole film spoken in Japanese, English subs
burned in. `animatic_v5_japanese.mp4` (7.80 min vs 6.97 English — the
Japanese lines run ~12% longer). All overrides live outside spec.py
(`spec_ja.py` + `build_v5_japanese.py`, the build_v5ja.py vo/-swap
pattern); the American cut stays canonical.

The earlier "jp"/"ja" cuts were never Japanese — v5jp was Japanese-
ACCENTED English, v5ja was the Japanese library clones speaking
English. This is the first time the voices speak their own language.
Cast = the round-1 ja library picks (Akira/Rie/Koji/Henry) plus a new
rescuer, Sekishusai (205 Hz, "cheerful, clear" — nearest native match
to the 182 Hz thin American rescuer), adopted as amigara_ja_sekishusai.
Translation was done in-house, chunk-aligned: every line is a list of
(japanese, english) sentence pairs in the same order, so the subtitle
for a chunk is timed by that chunk's share of the measured line
duration — no word timestamps, and it tracks well enough on the
16-second Nakagaki speech (verified on frame grabs). Register: Owaki
polite to Yoshida until they're a couple, plain after and in his own
head; Nakagaki plain and serene; rescuer 俺; surveyor polite to 先生.

Findings:
(1) **Kanji-reading fumbles are the Japanese form of the
phoneticize-every-channel law.** Whisper-ja QC (faster-whisper small,
language=ja; the unpitched .raw take for the VO_FX lines, because the
pitch shift alone wrecks whisper) flagged the same words across
different voices and takes: 吉田 (heard クリタニー/期待), 岩 (がお/
キャオ/顔 — three separate lines), 夢 sentence-initial (行く絵/意味込め),
今朝, 隣, 三十, 滑らか, 刑. Writing those in kana (よしだ, いわ, ゆめ,
けさ, となり, さんじゅう, なめらか) and rewriting 刑 as 刑罰 fixed every
one on re-roll; whisper then heard the kanji back. Amigara is katakana
(アミガラ) from the start. The em-dash "——" is voiced as a stray
syllable in eleven_multilingual_v2 (b07 "手を——手を" came back "手をよ、
瓶を"); the TTS text now swaps it for "、" while the subtitle keeps the
dash. Whisper-ja on synthetic speech is noisy even when correct
(homophone kanji swaps, 穴→木/国), so the threshold is loose (0.75) and
the flags are read, not trusted.
(2) **drawtext mis-measures CJK width** from the Hiragino .ttc — the
Japanese title AND the English line under it both landed left of
centre by the same amount. libass (`ass=` filter, explicit PlayRes and
\pos) centres correctly; the burned subtitles go through libass too
(auto-wrap, outline), via a generic `make_animatic.SUBS` hook that is
inert when empty.
(3) Speech anchor -19.2 LUFS on the Japanese VO vs the American mix —
the bed gains recomputed themselves, nothing hand-tuned.

Open for the director: whether Japanese-with-subs is the film; if so,
the dialogue pilots (a03, b04) are void and Seedance dialogue prompts
need Japanese speech + these refs. Loose end: 5 amigara_ja_* voices now
in the workspace (was 4).

Same day, director: "I like the Japanese a lot more than I expected" —
Seedance test ordered. **Seedance performs Japanese dialogue first
try**: a03_ask (two speakers, 3 lines) and b04_my_hole re-shot with the
Japanese lines quoted in the prompt, Japanese voice refs cut from the
vo_v5_japanese TTS (anchors/voice_ja/, pitch-checked 120/193/139 Hz),
and the accent lock rewritten to "speaks his lines in natural fluent
native JAPANESE — every word in the Japanese language, never English".
Whisper auto-detect: ja at 0.99 / 0.97, line match 0.94 / 0.98, lips
in sync on the frame strips, identity held. One ear-check: 断層 came
back as ダンス on a03 (Seedance or whisper — unresolved). ~48 credits.
build_pilot_ja.py emits the batch; outputs/pilot_ja/.

Director notes on the same skim (review_2026-09-05.html carries the
candidates, nothing adopted): (1) horror not landing yet; (2) the
last frames — holding hands — don't match the monstrous far-side
silhouettes (true: f07/f08 render ordinary well-proportioned outlines
and f09 is a bas-relief handshake, after f04's wildly stretched
outline); (3) the reveal should be gigantic — "every person has a hole
waiting for them". Six Nano Banana candidates in outputs/candidates/:
three colossal-amphitheater reveals (tiers of silhouettes rising into
cloud, tiny figures for scale — imposing, though they read as terraced
rows, more necropolis than fault; next pass wants irregular scatter),
and deformed-outline f07/f08/f09 (stretched strand-limbed figures whose
inner arms converge; the clasped hands as a flat black cut-through,
not a carving). Assessment given to the director: the cut is a
romance with three horror images; fixes proposed are the reveal and
ending restage, fewer even-lit couple portraits, a POV-into-the-black
beat, and body-shaped passage frames instead of a cave corridor.

Director picks, same evening: a06_giant_C and f08_strands_B adopted
(f09_hands_B "still looks too much like actual hands"); new note that
Act E's passage "just looks like a normal cave" — must be constricting,
"only that hole's person could move through"; more f05 candidates
asked for. Done: FAULT rewritten colossal (FAULT_V5 kept), CROWD
sentence rides behind HOLES in the wall shots, new anchors fault_giant
(= a06_giant_C) and ending_pair (= f08_strands_B), DEFORMED constant
for the lovers' outlines; a09/b01/d03/f07 re-rolled off the new
anchors and ADOPTED (frames_v5_backup/ holds v5). d03's first re-roll
came back in daylight — the day anchor overrode "at night"; "deep
night, sky black, wall visible only where the beam sweeps" over "the
same wall as the reference" fixed it in one. Candidates awaiting picks
(review_2026-09-05.html §4): f09 ×3 (strand-fingers / pure knot /
joined channel with knot — the last recommended), passage ×3 (a
body-shaped BORE described as a skin-tight stone sheath; e01_sliver_B
recedes to a person-shaped coin of daylight, e03_narrow_C has Owaki
wedged from behind — both strong), f05 ×7 over two rounds. Creature
lesson: Nano Banana will not stretch a body from adjectives ("drawn
out impossibly long", "pulled taffy", Giacometti/funhouse all came
back human-proportioned, and a yoshida ref dragged her back into her
sweater); what worked was a SHAPE reference — f04's deformed
silhouette passed as an image ref with "EXACTLY the proportions of the
black outline in the reference image" (f05_E_outline, emaciated and
stretched, first roll after one filter bounce on the word "naked").
Animatics not rebuilt yet — one rebuild (English + Japanese) after the
f09 / passage / f05 picks.

Later the same night: the director's picks matched every recommendation
(f09_hands_wide, e03_narrow_C wedged Owaki, f05_E_outline), with one
keep — c02_dream1's original dark sliver "already pretty good with all
the darkness", so e01 stays v5 (the bore frame is on file as
e01_sliver_B). Then the nude problem: f05_E_outline is naked, and a
draft-mode Seedance PROBE (mute, 5s, half credits — the cheap way to
ask the start-image filter a question) came back FAIL for the nude
frame and OK for the same shape-ref creature in a camisole and shorts
(f05_E_under): the covered frame is the shooting frame, the underwear
convention holds for creatures too. Then a full NOTES ROUND off the
Japanese animatic:
 (1) warm music under a05 — the "hands" cue now ends at a05 (silence
     into the reveal), only the offered hand gets it;
 (2) b07's black "looks looney tunes" — restaged twice (v1 of the
     restage made a cave DOORWAY with his arm outside it; "keeps the
     exact human outline of the reference image" + hole_plate fixed it);
 (3) her hole had three silhouettes — new anchor her_hole_plate (= c05,
     the contorted long-haired one) and a HER constant; c04, c07, c08,
     d05, d10, d11 re-rolled off it, ONE shape now (d10 needed a second
     roll with hole_plate added to get HIS opening beside hers);
 (4) b10 "way more dramatic, see into the tunnel, he doesn't sound
     distraught" — new shot b09b_inside (helmet lamp, a bare foot
     sliding around the bend, rope going taut), b10 restaged as the
     rescuer hauled out backward mid-line, and the line re-cut through
     eleven_v3 with audio tags ("[shaken, breathless, close to tears]",
     tags silent on whisper) in both languages — outputs/b10_takes/
     holds shaken/sobbing/hollow/v2-unstable + originals;
 (5) d10/d11 "way more intense, no music" — dread cue now runs from
     d10 into the passage (deeptime from e01), both frames restaged
     with the flashlight on the ground lighting him from below and both
     openings in frame;
 (6) "happy music at the end reeeeally isn't working" — the motif
     returns WARPED (mus_hands_warped: rubberband -4 st / 0.72 tempo,
     lowpass 1.6k, echo), the same trick as his voice pitching down;
     the opening cue is unchanged so the irony engine still has a
     tender thing to corrupt — director to judge;
 (7) "he should call her beautiful" — new c10 line "You're so
     beautiful." / 「君は、本当に綺麗だ。」 between hers and "Tomorrow",
     echoing a07's 綺麗だ about the fault; inserting a line SHIFTS the
     later index, so the stale c10_held_1 mp3 had to be deleted in both
     vo dirs or TTS-skip-existing would have kept the wrong take.
Film pass started the same night ("in prep for when my friend comes
over"): spec.CLIPS authored for all 54 shot-frames (frame-overrides-
prompt, from the adopted frames), OVERLAY extended to every off-screen
line (b09's rescuer, both dreams, d04, e02, e04, f04), make_clips_ja.py
emits the Japanese batch (Japanese lines swapped into the prompts,
voice_ja refs for all five, durations from the Japanese VO). Batch 1 =
42 stable shots, batch 2 = the 9 restaged; a03/b04 (ja test) and b06
(mute, English pilot) reused. outputs/film_ja/. v6 animatics (57
shots) rebuilding in both languages.
Result, ~2.5 hours later: 51/51 clips landed FIRST ROLL (batch 1 42/42,
batch 2 9/9), 54 shots with clips counting the reuses, ~330 s of
footage; all 20 dialogue clips whisper-detect as Japanese (0.97-0.99),
line match 0.79-1.00 (the 0.79 is kanji-vs-kana on the name). Strips of
the twelve hardest shots: d11_enters SWALLOWS him into his own outline
until only the two black openings remain (the b06 action again, in
underwear, passed the filter); d08's shadow trick reads (he steps, the
dark form doesn't); c07 stacks the stones; the covered creature moves
with its long limbs; e04_stretch did NOT stretch him (he inches, arms
lengthen a little — reshoot candidate with stronger wording or a
mid-clip frame); e01's drift into black works. film_review.html; v6
animatics 7.15 / 7.92 min. No film assembler exists yet — that is the
next build.

"Can you turn this into a full movie now?" — make_film.py, same night:
outputs/film_v1.mp4, 8.14 min, 57 shots. Clips (864x496) upscaled to
720p, graded per PHASES, the three card shots from the animatic's
synth frames (Japanese title via build_v5_japanese's frame). Performed
lines stay in the Seedance clip audio; their English subtitles are
timed from whisper-ja WORD timestamps (cached outputs/film_ja/align/),
each script chunk placed by its cumulative character share along the
timed words, ending on the last word inside the chunk. OVERLAY lines
are laid over from the Japanese TTS, before or after the performed
lines as the script orders them; when the voice needs more room than
the clip has, the clip is freeze-padded (tpad clone) at head or tail —
b09's rescuer line lands before Owaki's performed reply that way, and
e04's two dream lines stretch a 9 s clip to 14.9 s over a frozen last
frame. Beds, cues, SFX marks and the sidechain duck are the animatic's
code (imported), the speech anchor measured over the dialogue
segments' actual audio (-18.3 LUFS). First frame sheet: subs land on
the right clips at the right moments across 12 spot checks. Not yet
ear-checked: clip-audio ambience under the beds, the freeze-pads in
motion, the warped cue's mix. Reshoot list stays e04_stretch.

## 2026-08-29 — Amigara + Skylight pilot rounds (first video for both)

Five pilots per film, spec-driven end to end (CLIPS section appended to
each spec.py; make_clips.py emits the batch from it, dognapped pattern;
voice refs concatenated from the TTS lines by make_voice_refs.py and
pitch-screened). ~240 credits total, ten for ten clips landed.

Amigara (v5 dub-convention cast): all five usable. The b06 underwear
entry passed the Seedance start-image filter AND performed the
swallowed-by-the-black action first try — the restage-around-the-filter
fear is now dead twice over. Dialogue matches 100%/93% (the "93%" was
whisper spelling "my hole" as "my whole"). f05's stretched creature
advanced toward camera with a calm face, no coaching needed.

Skylight: dialogue 96-100%, the three-speaker f02b_lucy assigned all
three voices correctly (second three-ref success). Two findings:
(1) **a04_stream orbited** — the corridor "stream" walked a closed ring
around G like a carousel. Frame-rooted: the start frame stages a closed
oval, and the clip faithfully circles it (same family as the v2
corridor-stream fights). A one-reroll topology prompt ("enters at the
top, exits the bottom, a river around a stone, never a circle; no
worker passes twice") OPENED the loop and got the column streaming
in/out at the far end — real improvement, near arc still closes. If the
director wants it fully fluvial, the fix is a frame restage.
(2) **"LUMINARA" came out "Lumen Nara"** — the invented-name law
(phoneticize every channel that reaches a voice model) applies to
proper nouns coined for the film, not just hard real names; CLIP_PHON
added to the spec for the film pass. Also confirmed: whisper dropped a
load-bearing "don't" ("straps are just so you don't jump") that the
pointed Gemini ear-pass verified intact — transcript QC alone would
have flagged a clean take.

Dawn's notes: horsenado horses "too large" (they were knee-high ponies —
frame-rooted, per the start-frame law), more cuts in the duck chase
("we could actually make it really horrifying!"), and — the big one —
**"I've basically found the announcer's quips annoying in every one of
these videos."** The register doctrine already said sincere straight
man; the lesson is that even lines that FEEL like dry doc-analysis
("There is late support. For the gorilla.") are quips when they carry
punchline syntax — em-dash reversals, fragment twists, arch asides.
A 15-film kill-list of ~10 clear offenders + borderlines was built and
is PARKED awaiting her picks; nothing was cut without her word.

What was built (duck5_spec.py, ~230cr): the man recast as "loaf-man"
(pasty, tan quilted puffer — Dawn's own pitch: "the guy is pasty and
kind of looks like a loaf of bread") with a new anchor; drake gets
motivation with ZERO announcer lines — he cuddles his tiny horses in
the drake's pond, a drake-POV insert shimmers him into a crusty loaf
(the direction+irreversibility clause played it forward first try,
again), and the honk gets Dawn's translation sub: "Bread." / "BREAD."
at the fence. Chase recut as five fast shots (wide 3.5s, heels 2s,
look-back 2s, trip 3.5s, tree-hide with entering webbed foot). Score
via SCORE_WINDOWS: comedy cue dies at the cuddle cut, silence +
heartbeat SFX through the chase, returns at the vault.

War stories: (1) horsenado scale fix that WORKED — three real mallards
standing IN the herd as a living scale reference, plus the size stated
three ways ("size of a mallard", "backs no higher than mid-shin",
"~35cm at the shoulder"); herd held duck-scale through the whole clip.
(2) Adjacency struck twice in one round: both chase and fence frames
put the drake BESIDE the man like a footrace; depth language ("five
paces further from the camera, partially hidden by his body") fixed
both. The fence also needed layering stated hard ("the rail passes in
front of his legs") — attempt one put him already past the fence.
(3) NEW failure mode, genre-drift on anatomy: "enormous orange webbed
foot" in a horror-genre clip rendered a scaled THEROPOD TALON —
convincing, wrong animal. Fix that worked in one roll: describe the
anatomy positively ("broad soft triangle of swim-flipper webbing,
the paddle foot of a mallard") plus explicit negations (NO claws, NO
talons, NOT a reptile foot). Genre words tilt anatomy the way style
words tilt wardrobe.


> request). Dawn: "hm, I'm not sure if I like the new intro. We should
> have discussed this first." Process lesson, now a standing rule (see
> pilot-creative-changes memory): the pilot-before-batch law covers
> CREATIVE PACKAGING — an open-ended aesthetic note ("idk if there's a
> way to have a snazzier intro") is an invitation to pitch ONE piloted
> episode, not to restyle sixteen films. Cleanup done: all 16
> package builds deleted; showcase reverted to the round-4 cuts;
> every package effect in make_film.py (sting prepend, card
> punch/flash/whoosh, STILL_PAD 0.6, ANN_TEMPO) gated behind
> spec.INTRO_CLIP, which is now commented out in all three specs; spec
> title lines/holds and their VO restored so a rebuild reproduces the
> shipped films exactly. Assets retained at zero risk: the sting clip
> (outputs/round4/www_sting.mp4), the storm-logo frame, whoosh_hit
> SFX, and the "_sting" spec entries — the whole package is one
> uncommented line + a reassembly away IF she ever wants it, and any
> future open gets pitched as stills/one-ep pilot first. Dawn's verdict on round 4: "starting to get some more laughs"
> (liked: car handheld camera, both habitat beats, Gary getting the
> girl, "die already", the prop-mace). Remaining note: held title/
> winner cards read as dead air (she watches at 2x); wants a snazzier
> open like the Onion's sports-lab parody. Fix = the Onion formula
> itself: ONE canned over-produced series open reused everywhere.
> Built: a generic storm-logo card (NBP) → ONE Seedance sting clip
> (~20cr total) — lightning strikes and camera punches animated AROUND
> the static letters ("text stays EXACTLY as in the start image,
> never moving or morphing" held; letters stayed sharp) — trimmed to
> 3.1s carrying "WHO. WOULD. WIN." + a new whoosh_hit SFX. Assembler
> gained the package: INTRO_CLIP prepend, is_card() detection, decaying
> zoom-PUNCH on card cuts (perspective z × (1+0.10·exp(−n/3))), 2-frame
> white flash-in, auto whoosh on every card, STILL_PAD 1.0→0.6, and
> ANN_TEMPO=1.08 (announcer-only atempo; letters/characters untouched;
> vo_dur estimates divided by tempo so still holds don't inherit dead
> air). Title cards went silent-1.8s punch-ins (the sting owns the
> catchphrase; episode subtitles like "Boxing rules." stay as short
> tails) — REMEMBER: vo_files() GLOBS by shot name, so removing a line
> from LINES without deleting its stale mp3 leaves it in the cut;
> purge on every line removal. All SIXTEEN WWW films reassembled with
> the package (round-4 thirteen + gray_whales/persistence/dash ports)
> — assembly-only, versions bumped, walmart/car re-loudnormed. Emu
> tightened 1:47→1:42 for free from pad/tempo changes alone. Sixteen
> concurrent rebuilds took ~1h wall — four parallel make_film runs
> thrash the laptop (every segment re-encodes + serial lufs probes);
> two at a time is the sweet spot.
> Addendum (2026-08-28 — WWW round 4, the GENRE PASS: thirteen episodes
> redone in one run, ~707 cr all-in — 27 clips ≈ 320, ~36 NBP 2k stills
> making up most of the rest; 2k stills at this volume are a real line
> item, not noise — balance 1804 → 1097). Director's notes (five messages, escalating): commit each ep to
> ONE clear parodied genre; kill remaining "memespeak" narrator lines in
> favor of real exploration of the hypothetical; trim 8s clips to their
> actual content; show real contact ("there's never any actual
> violence??"); fix floaty physics; plus eleven itemized notes and two
> full episode restructures (acacia → ELEPHANT vs. THE ANTS with the
> stomped-ants-survive beat; polar → 100 men / substitution-only-on-
> elimination rules, bear tires, then PINS Kevin — queue yells "Die
> already!", Kevin declines). Genre builds: emu → KEN BURNS (4 sepia
> NBP stills incl. a dead-perfect fake Wikipedia "Result: Emu victory"
> infobox card, a period tactical map, an aged-Australian letter-reader
> voice designed via ElevenLabs — preview slot 2, 108 Hz, adopted
> provisionally as dkBFlsPsg4NxhAhgs2X8 — and a solo-violin cue);
> romans → DEADLIEST WARRIOR (two expert talking heads performed
> in-clip VERBATIM first roll, a ballista-vs-armor-plate weapons test
> replacing the "cardboard" ballista shot Dawn refused to watch, a
> 1,000-battle sim card); kangaroo + polar → PPV fight night (tale-of-
> the-tape cards, bell SFX, shared fightnight_score); car →
> caught-on-camera phone footage (no narrator between cards, in-clip
> laughter, Toyota badge delogo'd off both frames before shooting).
> Technique notes: (1) spec.TRIM landed in make_film.py — 38 shots
> trimmed; VO-fit arithmetic caught FOUR lines that would have
> tempo-squeezed past the 1.3x warble limit (pin, pond, pivot, e5) —
> check vo_dur against (trim - vo_in - 0.15) BEFORE shooting, and put
> LETTERS-length VO on stills (they auto-extend), never clips. (2) The
> likeness law fired AGAIN, same actor class: g_e5_closers (little
> person prominent in frame) failed generic twice; anti-likeness regen
> (round boyish face, ginger beard) passed. That's twice for little-
> person frames — treat any prominent little-person face as a
> likeness-screen risk and describe distinguishing features up front.
> (3) The polar hug "second bear with a bloody chain" Dawn reported
> was FRAME-ROOTED (the board frame was literally two bears and a
> sled-harness chain, no Kevin) — playbook law confirmed; inspect the
> frame before ever re-rolling. (4) g3_swarm2's "Gary starts flying"
> got a GROUND lock block ("feet keep full weight on the ground, never
> leaves the ground") + strengthened PHYSICS constant (ground reacts:
> dust, shudder); the reshoot holds all four limbs planted while
> throwing two men — contact pass verified on a contact sheet. (5)
> NBP wiki-style pages: the article title/infobox render clean but
> SIDEBAR link text garbles (one pseudo-link was obscene-adjacent) —
> crop the sidebar off rather than re-roll. (6) walmart restructure
> introduced a cart-continuity trap: a kept clip (sneer) showed the
> OLD cart contents; restaged frame + reshoot rather than trimming
> around it, and reordered sale-before-machete so the lava lamp's
> cart appearance is continuous. (7) zsh word-split bit AGAIN in a
> bash -c loop ("set -- $var" passes one word) — ten assemblies
> failed with bare IndexError; run per-episode commands instead.
> All 4 new dialogue clips (2 experts, Marcus interject, "Die
> already!" queue) whisper-verified verbatim, zero re-rolls. Films:
> acacia v4 (0:56), duck v4 (0:45 w/ giant-duck pond habitat), emu v4
> (1:47 — the long-format KB ep), gorilla v6 (one-at-a-time
> entrances), polar v2 (0:59), puppies v2 (0:20), walmart v2 (0:54,
> loudnorm -20), gary v2 (0:43, short romantic wink + arm-in-arm
> ending), car v2 (0:26, loudnorm -20), kangaroo v2 (0:47, the kick
> CONNECTS + count), romans v2 (1:05), triangle v2 (0:23), six_pct v2
> (1:00, fantasy-first elephant beat). Snail 3-min horror treatment
> pitched (snail_treatment.md), production held for Dawn. Cut per
> director: bacteria, shrimp-vs-whale, octopus heist, lions-vs-sun,
> moose test. Ep 23 premise corrected (kid-per-day attacks YOU).

> Addendum (2026-08-27/28 — WWW batch 2: TEN new episodes zero-to-cut in
> one run, ~400 cr, balance ~1804). polar_queue, puppies, snail,
> walmart, gary_football, car, kangaroo, romans, triangle, six_pct — all
> boards-to-film using the boards-graduate pipeline (board frames = start
> frames), 31 clips, 8 new Sonilo cues, 2 new beds (ice, arena),
> batch2_spec.py. Findings. (1) DAWN CALLED THE FILTER: the babies
> episode is unmakeable on Seedance — even the harmless walkout beat
> ("he never touches any baby") returned "NSFW content detected".
> Episode PARKED, boards remain. (2) NEW LAW-GRADE LESSON: Seedance
> likeness-screens START FRAMES, not just refs — the locker-room coach
> drifted into a Clint Eastwood likeness in NBP and the clip failed
> three times with GENERIC "job failed" (no NSFW message; the tell vs. a
> content flag). Regenerating the frame with an anti-likeness
> description (round jowly face, walrus mustache, heavy glasses) fixed
> it first roll. Generic repeated "failed" on one shot while siblings
> pass = check the start frame for an accidental celebrity. (3) In-clip
> dialogue is now a solved problem: coach line, the "You're drunk,
> dude / Well, now I'm not bloodlusted" exchange, and the two-speaker
> mace scene ("You used REAL mace?!") all performed VERBATIM first roll
> (whisper-verified, nsp≈0). (4) A NO-NARRATOR film mixes ~8dB quiet —
> nothing sits at the speech anchor — so walmart needed a one-off
> loudnorm to -20 LUFS after assembly; if more muzak-only eps come,
> build anchor-less normalization into make_film. (5) The six_pct
> goose restraint came out exactly per the realism doctrine (chaos →
> arm's-length neck hold → goose walks off offended). (6) Known flaws
> shipped for review rather than retaken (retakes-regress): polar hug
> clip grew a SECOND bear (Kevin waves from under a two-bear pile —
> continuity break vs. one-bear premise, Dawn's call); walmart_ball
> fantasy has a garbled text patch on the shopper's shirt in its first
> frames; Todd's voice is provisional (premade Josh) pending Dawn's
> ear. Boards.html repaired the same night: produced episodes now show
> their real production beats with frames (tape cards, habitat, POV,
> kitchen), no more bracketed production notes; make_boards no longer
> hardcodes the ANN: prefix on dialogue/no-narrator beats; orca_seals
> cavalry line now carries the real explanation (whales answer the
> distress sounds of any smaller mammal).

> Addendum (2026-08-27 — WWW round 3: five slate v3 films + both pilot
> restages built overnight from Dawn's notes, ~265 cr). Production:
> acacia +ants-climb macro clip (the unclear beat, now unmissable);
> gray_whales +surface circling clip ("always between the calf and the
> fins"), flee clip + "This again" sub CUT — that subtitle now lives in
> orca_seals as the callback; persistence +kudu-POV clip (NBP returned a
> between-the-horns over-shoulder framing instead of literal POV —
> scarier, kept; clip prompt rewritten to the frame per the
> frame-overrides-prompt law) + regenerated slasher score; duck_horses
> +house-hippo habitat beat (living-room herd, resigned retriever — NBP
> ad-libbed a "COFFEE & PONIES" mug and a BUDDY bowl, kept); emu
> reframed to the ORIGINAL 1932 war (new title/stats/winner cards, rout
> clip with the tracer missing wide, and the raptor-kitchen homage with
> two kids — Seedance PERFORMED the whispered line "Don't move. It's
> after the scones." verbatim, first roll, whisper-verified; accent
> pending Dawn's ear). Pilots: gorilla v5 (7 bloodlusted challengers,
> one-man-per-limb strategy that "for three full seconds is winning",
> SAVE GARY activist anchor — sign text clean first roll — who tackles
> a CHALLENGER; "bloodlusted" line plays over her serene face); dash v5
> (Onion sports-news register, 20-yard handicap start, aerial gaining
> shot, bear stops at Dave 60 yards short, sprinter "wins on merit",
> new ON MERIT podium card). Findings: (1) NBP failed a "buried in a
> pile of babies" winner card 3x (likely filter) — restaging babies
> AROUND the man passed first try; change what happens, not the words.
> (2) One NBP frame came back as a split-panel collage (d2 start-line);
> "one seamless photograph, no split panels, no collage" + explicit
> left/center frame geography fixed it. (3) Ensemble frames still drift
> (little person rendered full height once, one duplicate-woman creep);
> one targeted retry with "no duplicate people" + height language fixed
> the worst, minor drift accepted per retakes-regress. (4) Whisper on
> noise-only foley again hallucinated full sentences ("Let's skip this
> part as you can see") — cross-model inconsistency remains the test.
> Boards: babies/six_pct/walmart/orca_elephant/gary_football rebuilt to
> Dawn's new format doctrine (characters talk back to the narrator;
> walmart has NO narrator; six_pct goose fight is realistically WON by
> the man). All on showcase awaiting review.

> Addendum (2026-08-26 late night — WWW slate v2 built same night: full
> register rewrite + ANIMAL SUBTITLES). All five slate films re-cut in
> register v2 (~65 cr): every announcer line rewritten sincere, four
> tale-of-the-tape stat cards, per-episode Sonilo score mixed full-length
> under the VO (new score layer in make_film, ANCHOR-13dB, ducked with the
> bed), and Dawn's new ANIMAL-TRANSLATION SUBTITLE device — deadpan
> subtitle over an animal vocalization, burned in assembler-side
> (spec.SUBS + drawtext; spec.VO_AT gives per-shot VO delay so a gag can
> land before the announcer speaks). Three deployed: elephant flail "Hot.
> Hot. HOT." (trumpet SFX), fleeing orcas "Come on. This again." (whistle
> SFX), emu at the scone window "The scones. All of them." (drum). All
> three verified on frame grabs — they land. Findings: (1) Nano Banana
> tape cards went 4/4 first roll with clean text (split stat-card layout,
> short quoted strings — THE TALE OF THE TAPE header, one big number + one
> small label per side). (2) gray_whales restaged per the new suspense
> doctrine — pod in transit, NOT hunting, rebuked anyway; 2 reshoot clips
> (transit + flee), both first-roll; flee frame came out with the orcas
> moving TOWARD camera so the clip prompt was rewritten to match the
> frame before shooting (frame-overrides-prompt law, applied proactively).
> (3) Whisper QC on noise-only foley hallucinates one-word phrases
> ("Prepare toduck" / "Cameraman" on the same wav, base vs small model,
> no_speech_prob ~0.5) — inconsistent single words across models = no real
> speech; don't recast foley on one whisper reading. (4) boards_spec VO
> rewritten for all 33 scenarios in register v2; walmart-vs-legionary
> (#26, Dawn's premise) added with boards. Slate v1 VO files kept in vo/;
> v2 lives in vo2/ via new spec.VO_DIR.

> Addendum (2026-08-26 night — WWW register correction: the announcer was
> the comedian). Director's notes on slate v1: the humor isn't working, and
> the named offenders are all narrator quips — "The trunk has opinions",
> "The elephant is brave. The elephant is wrong.", "here come the neutrals,
> who remember everything". Diagnosis, by contrast with Planet Spaniel
> (whose every line landed): Spaniel's narrator was 100% sincere
> Attenborough — complete documentary sentences, total commitment, never a
> wink; every line would survive in a real nature doc with the nouns
> swapped ("the wild tennis balls have come down to graze"). The comedy was
> the GAP between that register and the absurd content. The WWW announcer
> instead made the jokes himself — meme-cadence fragments, borrowed
> references ("Clever girls"), commentary *about* the footage rather than
> information — so the clips became illustrations of quips, and a clumsy
> quip had nothing under it. New doctrine (TREATMENT.md Register v2):
> announcer = straight man, almost-educational real facts, ~one joke per
> clip carried by the PICTURE (e.g. man-vs-babies: he visibly considers
> fighting them — staged, never narrated); genuine suspense — both sides
> get a credible factual case, no telegraphing ("One salad. Surely." flags
> the upset from beat one), winner card is a verdict not a punchline; and
> continuous sincere score throughout (Spaniel had wall-to-wall music; the
> old "no score under gags" rule was a dialogue-comedy rule — playbook tone
> rule rewritten in place). Slate v1 narration to be rewritten in the new
> register before any further cutting; boards.html lines for the 32 pending
> scenarios need the same pass. New episode added as #26: $100 at Walmart
> vs. a Roman legionary (Dawn's premise — aisle deliberation as act one,
> honestly debatable outcome).
> — elephant/tree, orcas/gray-whales, duck-horses, persistence-hunt,
> emu-war — ~180 cr, all clips first-roll). First use of NATIVE FOLEY as
> the clip-audio path. Findings. (1) Seedance `generate_audio` works in
> FAST mode (separate from the `--audio` voice-ref that fails fast) and
> costs nothing extra; add a `--genre` (action/comedy/horror/epic) for
> tone. Anti-narration prompt language ("no human speech/dialogue/
> narration; animals and environment may make natural sounds") held on
> 11/11 clips — zero spontaneous narrator, the thing the playbook feared.
> (2) But foley CONTENT is unreliable — it mismatched the subject on ~4
> of 11: a TIGER growl over the elephant, a FLOOR SANDER over the giant
> duck, PENGUINS over the emus. So the workflow is: shoot with foley,
> whisper/Gemini-QC each clip for (a) narration and (b) subject match,
> then MUTE the mismatches (spec.MUTE_CLIPS honored in make_film) and
> cover them with a targeted ElevenLabs SFX — keep the good foley
> (elephant trumpet, galloping hooves, waves, underwater bubbling,
> footsteps all landed right). Net: far richer sound than the pilots'
> hand-placed-SFX-only mix, for one QC pass. (3) Board frames graduate
> straight to production start frames (copy full-res to frames/, 1280
> downscale to frames_sub/) — the boards ARE the frame layer, no reshoot.
> (4) Tooling generalized: make_film.py reads WWW_SPEC / WWW_CLIPS env
> vars so one assembler serves multiple episode specs; slate_spec.py +
> make_slate_batch.py hold this batch. (5) The persistence-hunt clip is
> the standout — Seedance put the runner REFLECTED IN THE ANTELOPE'S EYE
> unprompted, then silhouetted him drinking water against the sun; the
> horror framing (genre=horror foley = bare footsteps, no music) works.

> Addendum (2026-08-26 evening — WWW notes round + physics shoot-out).
> Director's pilot notes: announcer unintelligible, physics wobbly,
> restage requests, one casting cut. Findings. (1) CORRECTED SAME
> NIGHT — the "unintelligible announcer" was never the voice: it was
> the stereo-segment half-speed concat bug (now a playbook law under
> Segment concat and AV sync). One SFX-mixed segment came out STEREO
> in a mono segment run; stream-copy concat trusts the first header,
> so from that segment on the narrator played an octave down at half
> speed — "normal at the start, slow and distorted after" in both
> films. I recast the voice on a wrong diagnosis (pitch-measured the
> VO files and mix, which matched — because the corruption happens at
> PLAYBACK of the concat, not in any stem), shipped v3 with the same
> bug, and only the director's second report ("still the exact same
> bug") forced the per-segment probe that found it. The deep 91 Hz
> voice is restored as the series announcer at the director's request.
> Meta-lessons: verify a fix against the SYMPTOM (extract the late
> lines from the assembled film and pitch-match them to source), not
> against upstream artifacts; and when two independent ears report
> the same audible defect, localize it before overriding it with a
> meter reading. (2) REFERENCE IMAGES ARE LIKENESS-SCREENED (playbook
> Content filters section rewritten): the regenerated lineup anchor's
> little person drifted into recognizable Peter Dinklage and every
> Seedance job carrying that ref — fast and std — failed bare, while
> the same job without it passed; NBP had accepted the ref happily.
> Bisect refs on repeated bare "failed". Interim: shoot with the
> animal anchor only, identity carried by the start frame (held fine
> across 8s). (3) Physics blind ran two action shots across kling3_0
> (34 cr/8s), veo3_1-fast (34), wan3_0 (32), minimax_h3 (8 — 2K-native
> and by far cheapest) vs seedance 2.0 fast (12): physics_compare.html
> + sealed key, director verdict pending. TIMING: kling/veo ~90s,
> wan/minimax ~4-6 min. (4) Reshoot regression check on "realistic
> strength" prompts worked: "staggers three steps and sits down"
> replaced the ten-foot yeet cleanly. (5) Ops: closing the laptop lid
> sleeps the machine regardless of caffeinate -is; hours of background
> renders froze silently until wake. For long unattended batches,
> clamshell must stay open (or run on power with lid-open policy).
> (6) Full-slate storyboards (32 episodes, ~140 NBP frames) generated
> from a boards_spec.py of beat sheets -> boards.html; approved boards
> reuse directly as production start frames at 2k.

> Addendum (2026-08-26 — WHO WOULD WIN? pilots: two ~30s comedy matchup
> shorts, "5 Humans vs. 1 Silverback" and "The 100-Yard Dash", built
> zero-to-cut in one session, ~113 credits total including infra). First
> real action-sequence project; format = title-card still + three 8s
> action clips + winner-card still, announcer VO/sting/ambience all
> assembler-side, clips dialogue-free (every clip fast-mode eligible).
> Findings. (1) ACTION IS CHEAPER THAN DIALOGUE: 7 of 7 clips usable on
> the first roll (one re-rolled for a summoning error, not motion);
> active-verb prompts scored 4.5-13.3 on the motion meter with zero
> dreamy-motion failures. Seedance even ADDS editorial coverage cuts on
> action prompts (g3: wide -> close-up on the shove; d3: bear-cam /
> runner-cam / Dave-cam) — these print as 7-10x spike flags on the
> motion meter but are cinematic, not glitches; eyeball spikes before
> re-rolling an action shot. (2) The lock-summoning law bit EXACTLY as
> written: d4's lock text still described Dave ("in lane three") in a
> shot he'd canonically fled, and the clip faithfully painted Dave
> jogging behind the racers. A Dave-free lock plus "the man in the grey
> t-shirt is NOT in this shot" fixed it in one roll. For matchup shorts
> the lock must be per-SHOT cast, not per-episode cast. (3) fast+
> --no-audio clips carry NO audio stream at all — no narration risk,
> but also no foley; a one-shot SFX layer at assembly (ElevenLabs
> sound-gen: pistol crack, body thud, crowd gasp, bear roar, ~anchor
> -8 dB) sells the action for ~0 credits. Keep SFX out from under
> punchline words — a thud at anchor-5 masked "takedown" and made
> Gemini mishear "gorilla" as "hippo". (4) NBP is startlingly good at
> versus-poster TITLE CARDS: split-screen art with "WHO WOULD WIN?" +
> subtitle text rendered perfectly 4/4 first try, including a
> grass-stained #2 suit on the podium card. Cards as assembler stills
> (Ken Burns) keep a 30s episode at ~3 clips ≈ 36-48 credits. (5) The
> episode announcer came from voice design's deep-bass escape zone
> (91 Hz preview, brief asked for monster-truck-rally bass); Gemini
> A/B ranking agreed with the pitch stats. Its gravel reads to Gemini
> as "digital distortion/slow-mo voice" — peak-measure before believing
> any distortion report on a designed extreme voice (measured -6.5 dB,
> no clipping). Series infra (spec.py with per-episode shot lists,
> unified animatic/film builder, storyboard, batch emitter) lives in
> who_would_win/ and should template the next episodes.

> Addendum (2026-08-24 — AMIGARA FAULT v5: the director's restructure,
> 56 shots / 6.97 min / 51 new frames / 5 voices). Director notes
> arrived mid-session three times and reshaped every act (romance-irony
> opening, cast cut to five, rescue rollercoaster, clasped-hands
> ending); the whole rebuild — spec rewrite, 8 anchors + 50 frames,
> new music cue, new voice, TTS, mix — ran in one scripted pass plus
> one targeted retry of 4 frames. Findings. (1) BRITISH "TORCH" IS A
> FIRE-STARTER: three night frames rendered literal burning brands (a
> flaming stake planted in the scree; the hero bellowing with a
> firebrand). "Flashlight" everywhere, plus "electric, no fire, no
> flame anywhere" where it must not regress. Promoted to the playbook's
> prop-ification family. (2) STRING-REPLACE CAN'T EDIT MULTI-LINE
> F-STRING PROMPTS: a phrase-level replace over spec.py silently missed
> five occurrences because the phrases were split across f-string
> source lines; after any bulk wording change, grep the KEYWORD, not
> the phrase, before trusting it. (3) A DESCRIBED RELATIONSHIP BETWEEN
> TWO CARVED SHAPES ("the contorted long-haired opening beside it")
> is the first thing the model drops under load — d09 rendered two
> generic male outlines until the re-roll described BOTH outlines
> in full, each with its own clause. Same failure class as v4's
> HOLES sentence: the model renders nouns, not references. (4) The
> reveal plate came back with a mid-height TERRACE despite "sheer
> above" wording — stepped-bench geology is apparently baked into
> quarry-like training imagery; acceptable here (it wraps, it looms),
> but a true single-bench cliff likely needs the terrace negated
> explicitly. (6) ACCENT CONTROL, first hard facts (study:
> amigara/accent_study.py -> accent_study.html, director verdicts
> pending): a bracket direction like "[strong Japanese accent]" fed
> to eleven_multilingual_v2 is READ ALOUD as dialogue (whisper-
> verified) — v2 has no direction channel, accent lives entirely in
> the designed voice; eleven_v3 (this key has access) consumes the
> same tag silently as a stage direction; language_code=ja forced on
> English text (turbo v2.5) still speaks clean English. Design-brief
> wording is the proven lever: "a natural Japanese accent" rendered
> faint, "a native Japanese speaker speaking English as a second
> language" + concrete phonetics rendered strong. Director's-ear
> observation across five 3-preview design trios: the THIRD preview
> was consistently the most accented, first two near-duplicates —
> when casting for accent, audition the whole trio and expect the
> divergent take last. The study's competitor wing runs through
> HIGGSFIELD, which turns out to carry four TTS engines besides
> Sonilo: inworld_text_to_speech has NATIVE-LANGUAGE preset voices
> (Asuka/Satoshi are ja — a native Japanese voice given English text
> is the accent for free), qwen_audio_tts has BOTH a per-snippet
> `instruction` field and a `language` override, seed_audio takes
> audio references (cloning), and text2speech_v2 fronts
> elevenlabs/minimax/seed_speech/vibe_voice/cozy_voice behind one
> voice list. Samples 10-14 on the study page; all five spoke the
> line correctly (whisper-checked). Post-study the director called it
> back to AMERICAN-reading voices (the "natural Japanese accent"
> briefs render effectively neutral) — animatic_v5 is canonical, v5jp
> and the study stay archived as the accent reference for future
> films. Second director's-ear pattern, same day: ElevenLabs design
> COLLAPSES MALE BRIEFS INTO A "RETRO NEWSCASTER" ARCHETYPE — polish
> words ("clear", "professional", "matter-of-fact") are the
> attractor, and near-duplicate previews recur ACROSS briefs, not
> just within a trio. Counter-steer with anti-broadcast texture
> ("slightly hoarse, unpolished, talking to a colleague beside him,
> never announcer-like") — worker_grit was the test case and FAILED
> for slot 1: the director heard the same pattern in the new trio,
> so we measured it. Speaker embeddings (resemblyzer) over ALL 198
> design previews in the repo (66 briefs, 14 projects):
> cross-brief same-slot similarity 0.746 vs different-slot 0.642;
> greedy clustering at 0.85 collapses 198 previews to 42 voices, six
> of which (one per slot per sex) cover ~120 previews ACROSS
> PROJECTS. The preview SLOT, not the brief, largely decides the
> speaker: slot-1 male IS the retro newscaster, everywhere, and
> worker_grit_1 clustered with worker_dry_1 despite an
> anti-broadcast brief (worker_grit_0 escaped — escapes are real but
> land in random slots). Accent wording changes accent, not speaker
> (worker_dry_2 ~ worker_jp_2 at 0.982). Three of amigara's five
> adopted voices are attractor voices shared with other films'
> casts; the rescuer (boy_thin_0) is a true singleton. Full report +
> the 36-distinct-voice menu:
> amigara/accent_study/voice_dupes_report.txt; analysis script
> amigara/voice_dupes.py. Promoted to the playbook's Voices section.
> This is celebrity-drift's audio sibling: vibes-words cast
> archetypes; idiosyncratic texture words cast people — and design
> preview slots cast the SAME people. FOLLOW-UP (same day, director
> asked what decides escape vs attractor;
> amigara/accent_study/escape_pattern.txt): escapes are decided by
> REGISTER, not adjectives. Escape rate 26% overall but 48% under
> 100 Hz and 42% in the 140-200 Hz no-man's-land vs 23%/16% inside
> the male/female modal bands where the attractors live; texture
> words add only 22%->31%; female briefs collapse harder (19% vs
> 29%). All 23 all-attractor trios were ordinary young-adult briefs;
> all 3 all-escape trios demanded combinations the pool doesn't
> stock (bass velvet narrator, gravelly HIGH creature, dry aged
> voice). Also suggestive: three of the five strong-Japanese-accent
> previews that escaped carried no texture words — accent phonology
> itself can push a voice out of the pool. Promoted to the
> playbook's Voices section.
> (5) What went RIGHT and is reusable: reading all 32
> reference pages BEFORE restructuring made every director note graft
> onto canon in one pass with zero invented-beat drift, and the
> QC-the-anchors-before-frames habit caught nothing this time but cost
> four minutes — cheap insurance on a 50-frame batch.
> THE BIG ONE: I wrote a 49-shot adaptation of a copyrighted short manga
> ENTIRELY FROM MEMORY and presented it to the director as an
> adaptation, flagging only a single character name as uncertain. The
> director asked "why did you stray so far from the original story?" and
> was right to. Pulling reference took four searches and about two
> minutes, and it overturned the film's spine: the holes' origin is
> revealed through the PROTAGONIST'S DREAMS (he dreams he is an ancient
> criminal walking into his own hole while his body stretches), not
> through a professor explaining a chronicle on TV — a character I
> invented wholesale who was eating 54 seconds of a 6.6-minute film. I
> had also missed the entire spine of act three (he fills her hole with
> ROCKS to protect her; she drags them out while he sleeps), the rescue
> team, and the fact that the protagonist finds his own hole at the END,
> lit by the torch he drops. RULE: **when adapting any existing work,
> pull reference BEFORE writing the treatment, and mark every invented
> line and beat as invented in the treatment.** Memory reconstructs
> structure adequately and texture terribly, and the failure is
> invisible to the director because invented material reads as
> confidently as remembered material.
> Second: my own filter caution cost fidelity. I dressed the entrants
> and invented rows of shoes on the theory that bare skin trips the
> content filter; the source strips them to their UNDERWEAR, and when
> rebuilt that way all five underwear frames generated with zero flags —
> as did a fully nude creature frame. Non-sexual body horror clears
> image generation fine. The documented risk is bare-skinned figures
> from BEHIND reading as nudity to the start-image check, not clothing
> level per se. Don't restage around a filter you haven't actually hit.
> Third, SUMMONING again, in a new costume: re-rolling the final
> creature shot with "Horror film creature effect, practical prosthetic"
> in the style line put a CAMERA OPERATOR WITH A CINEMA CAMERA in the
> frame. Production-craft words cast a film crew exactly the way
> people-words cast people; strip them from any prompt whose frame must
> not contain a crew.
> Smaller: ElevenLabs voice-design previews require the audition text to
> be >=100 characters (HTTP 422 string_too_short) — two leaner v2
> audition lines silently failed their whole brief. And a wait-loop
> grepping a batch log for "^done\." fired on the ANCHORS stage's
> completion line while the FRAMES stage was still running; when one
> script prints the same sentinel per stage, match the stage too.

> Addendum (2026-08-23 — AMIGARA FAULT, first horror film: animatic
> v2, 49 shots / 6.64 min / 44 frames / 6 designed voices, no video
> shot). Three findings. (1) NANO BANANA BAKES LETTERBOX BARS into
> "cinematic" frames — and they CLUSTER: 7 of 44 came back with a
> ~24px top / ~20px bottom black border, including the entire
> act-seven climax (all four far-side shots). Held nine seconds under
> a locked-off camera that reads as a defect, not a look. Crop, never
> regen — the bars are a border, not a composition problem, and a
> retake would re-roll the whole image and regress something else.
> `amigara/debar.py` does it; the part worth copying is its
> discriminator: only a black run on BOTH opposite edges, each under
> 5% of the dimension, is letterboxing — a ONE-SIDED dark edge is
> image content (a tent wall, a shoulder in shadow) and must be left
> alone. Two frames here had 131-135px left-only runs and were
> correctly skipped. (2) TWO QC PASSES THAT REPORTED "ALL CLEAR"
> WHILE TESTING NOTHING. `ffmpeg -v error ... cropdetect` prints its
> result at INFO level, so `-v error` suppresses the exact line being
> grepped — the scan reported zero findings across 44 frames because
> the captured variable was empty every time and the comparison never
> ran. And cropdetect needs several frames to emit at all, so it is
> the wrong tool for a single still; measuring border-row luma
> directly with PIL/numpy found all 7 instantly. General rule: a QC
> pass that finds nothing on its first run has not been tested — feed
> it one deliberately broken input before trusting a clean report.
> (3) THE AMBIENCE QUIETNESS LAW, re-confirmed by breaking it. Wrote
> "quiet", "faint", "distant" into three bed prompts despite the rule
> already being in the playbook; all three came back DEAD
> (-57/-48/-51 LUFS), a fourth marginal at -41. Rewriting them to
> name the sound each place actually MAKES — a compressor running
> strongly, wind snapping tent fabric, wind rushing hard over stone —
> gave -37/-27/-12, and the marginal one went -41 to -22. Nothing
> changed but removing the softness words and stating the source
> loudly. Smaller: ffmpeg `drawtext` has no `letter_spacing` option
> (exit 8, killed the title card); and a wait-loop on
> `pgrep -f "make_images.py anchors"` matches the parent shell whose
> own command line contains that string from the heredoc that wrote
> the script, so the loop can never exit — match on something the
> watcher's own text does not contain.

> Addendum (2026-08-16b — Eye of Argon notes round: two word-level
> prompt bugs with animated consequences): (1) WALKING BACKWARDS —
> characters exiting a scene walk backwards facing camera because the
> reference set contains no REAR view; the video model refuses to
> invent the back of a head it's never seen. Fix: generate
> from-behind anchors per lead (grignr_back, carthena_back) and
> attach them to any clip staged away from camera, with "backs to
> camera, faces never visible, nobody turns around" in the action.
> Director confirms this failure has recurred across projects —
> promote to playbook: every recurring character gets a rear
> reference at casting time. (2) MID-CLIP EYE GLOW — Grignr's orbs
> (and once the king's eyes) ramp into light sources mid-clip because
> the character descriptor said "GLOWING glass orbs"; a still reads
> that as specular shine, a video model reads it as an ANIMATION
> INSTRUCTION. Reworded to "glossy... catching the light" + a NEG
> clause pinning eye brightness constant. Generalization: adjectives
> in descriptors are LITERAL MOTION CUES to video models — audit
> character sheets for verbs-in-adjective-clothing ("glowing",
> "dripping", "billowing") before a clip batch.

> Addendum (2026-08-16 — Eye of Argon overnight cinematic: the
> ffmpeg-254 ghost was a missing directory): three consecutive
> assembly "crashes" (exit 254 on perfectly good PNGs, misread first
> as a build race, then as file corruption) were make_movie's
> still-fallback borrowing make_animatic.build_segment and writing
> into outputs/animatic_segs — which only make_animatic's own build
> phase mkdirs, and which the pre-assembly `rm -rf` had just deleted.
> ffmpeg can't open an output in a nonexistent dir and says almost
> nothing at -v error. Debug rule: when a batch ffmpeg fails but the
> verbatim command succeeds by hand, diff the ENVIRONMENT (cwd, dirs,
> concurrency), not the media. Fixed in build_segment (mkdir
> exist_ok). Bonus lesson: `cmd 2>&1 | tail` swallows exit codes —
> chains that gate on && MUST set pipefail, or failures cascade
> silently into the next stage (one night, two re-learned lessons and
> one new one).

> Addendum (2026-08-15b — Eye of Argon: STALE SEGMENTS, the sibling of
> stale VO): build_segment caches per-shot mp4s named {index}_{shot}
> and returns early if the file exists. Editing a shot's LINES (or
> swapping its frame) does NOT invalidate the cache — the VO manifest
> regenerates the mp3, but the old segment keeps playing the old
> render. Inserted shots shift every LATER index (those rebuild), so
> the bug bites exactly the shots BEFORE your insertions: v16 played
> b02_wench without its brand-new narration line for this reason.
> Rule until the template grows a content hash in the segment name:
> after ANY spec edit that touches existing shots, rm -rf the segment
> pools (animatic_segs AND episode_segs) before rebuilding — never
> rely on the per-segment skip. Same discipline as the 08-12 stale-VO
> guard; promote both into one "derived artifacts must hash their
> inputs" playbook rule once the template is fixed.

> Addendum (2026-08-15 — Eye of Argon: the green-spectacles plague, the
> reproduce-exactly swap, and the picker-to-anchor loop): Three
> reusable findings from a ~50-gen frame day (11-note fix round +
> Carthena continuity wave + new-joke shots). (1) SPECTACLES DRIFT —
> fresh generations keep rendering Grignr's inset gemstone-orb eyes as
> round green SUNGLASSES, even with explicit "NOT glasses" prompt
> language (the armored disguise-anchor prompt failed twice with the
> clause in). What works, 12/12 today: a second-pass EDIT on the
> candidate itself ("remove the spectacles entirely — his own eyeballs
> are solid emerald orbs... eyelids wrapping them like ordinary
> eyes"). Prevention: dedicated grignr_profile + grignr_closeup
> anchors — the strict side profile is the disambiguator (glasses need
> arms over the ears; an inset orb doesn't). (2) IDENTITY SWAPS for
> continuity: seeding an edit with [current frame + new canon anchor]
> and "replace only the woman" fixes the face but can restage the
> shot; the phrasing that preserves composition is "Reproduce this
> photograph EXACTLY — identical camera angle, every person in their
> identical position — changing ONLY her face and hair to the SAME
> actress as the second reference." 17/20 first-pass; nsfw flags were
> mostly transient (verbatim retries cleared two); ONE persistent
> prose-flag ("huge hand clamped gently over her mouth" + bare-midriff
> wardrobe) cleared FIRST TRY after neutralizing the restraint staging
> (finger-to-lips shush, her eyeroll) — the 08-12 ladder holds. (3)
> The director-picker loop: cast.html renders every frame of a
> character with click-to-star → director stars canon frames → picks
> get copied into anchors/ as pick_*.png and referenced by the anchor
> ANCHORS entries → anchor pair regenerates in-canon (plus a
> one-variable de-cast edit fixed the purple bounce-light on the
> primary pick first). Also: edits inherit letterbox bars from
> letterboxed refs — "extend to full frame" edit removes them; and
> beware Carthena wardrobe swaps flagging when the SEED composition is
> violent (torch attack, scream-and-cling) — those cleared on brute
> verbatim retries, not rewording.

> Addendum (2026-08-12b — Eye of Argon: two pipeline guards from the
> animatic-iteration marathon): (1) STALE VO — editing a line's text
> while keeping its (shot, index, speaker) filename silently keeps the
> old recording, because TTS skips existing files. Bit three times in
> one day (doubled nose narration; an old line resurfacing under a new
> beat). Fix now in make_animatic.py: vo/_manifest.json maps filename
> to the exact text it was synthesized from; tts regenerates on
> mismatch. Copy this into the template. (2) BUILD RACES — overlapping
> background builds of the same segments dir (a stale v7 task rm -rf'd
> outputs/animatic_segs while v9 was writing) corrupt the concat
> silently until a dur_of() crash. Rule: kill superseded build tasks
> BEFORE launching a successor on the same output dir.

> Addendum (2026-08-12 — Eye of Argon: the content-filter forensics
> ladder, and the edit-channel rescue): A revealing-costume redesign
> round produced every filter behavior the playbook describes, in one
> day, plus a new rung. Ladder as experienced: (1) TRANSIENT flags —
> 4/5 pilot clips flagged nsfw, ALL passed on verbatim retry (retry
> before rewording, always). (2) PROSE flags — image-side, persistent:
> peril/submission language ("cringing", "chains at her wrists",
> "screaming in terror", kneeling-before-a-figure) combined with a
> skin-baring wardrobe; neutralizing the peril words fixed some frames.
> (3) The residue: four compositions kept flagging through TWO
> rewordings + a full restage + reference re-encoding (hash-cascade
> theory tested and disproven — identical refs passed in sibling
> frames the same hour). The new rung that WORKED, first try, all four:
> **switch channels — Nano Banana EDIT mode seeded from an
> already-passed frame of the same character** ("keep the same woman,
> same outfit; restage: ..."). Fresh prompt text, approved pixels,
> identity preserved for free. Generalization: when a composition is
> cursed in the text-to-image channel, stop negotiating with the
> filter and edit an approved neighbor instead. Related same-day
> lessons: a bombshell-female descriptor (big solid-color eyes + vivid
> hair + "flawless skin") flips output to ANIME — ground it with "a
> real photographed human actress" + practical-effect language for the
> impossible features; "real pores and texture" renders PORES (adjective
> literalism); and "wearing only a loincloth"-class phrasing plus
> bare-skin start frames makes the video filter jumpy but only
> stochastically — pool_run re-runs mop it up.

> Addendum (2026-08-10b — champions & resolution rounds built; arena
> rivals scouted; votes pending on three pages):
> - Arena top-3 reality check: AA text-to-video board runs Gemini Omni
>   Flash 1243 / MiniMax H3 1237 (open weights, US-excluded license!) /
>   Seedance 2.0 720p 1223 — a ~20-Elo spread, ~53% head-to-head. The
>   arena does NOT normalize resolution (Kling 3.0 appears twice: 1080p
>   1109 vs 720p 1101 — same model, +8 Elo for pixels), so H3's 2K-native
>   output collects a sharpness subsidy our 480p-normalized blind strips.
> - Pipeline-feature matrix of the rivals (from `hf model get`): Gemini
>   Omni has NO start_image and NO audio refs — unusable for the
>   frames-first pipeline regardless of Elo. MiniMax H3 has start/end
>   images AND audio refs BUT they're mutually exclusive (start/end
>   cannot mix with reference media; audio refs need an image/video
>   ref) — so a dialogue shot can have frame control OR cast voices,
>   never both. Seedance remains the only model that runs our recipe.
> - Wall-clock through Higgsfield (8s clip, incl. queue): Gemini ~60s,
>   Seedance 2.0-fast ~110s, MiniMax H3 ~270s despite its "15s per 5s
>   clip" pure-inference claim — 2K pipeline + queue dominate. Gemini's
>   nsfw filter is FLAKY, not deterministic like Seedance's: it refused
>   the innocuous bridge-climber prompt once, then passed the identical
>   retry. Retries are worth it on Gemini refusals.
> - Higgsfield pricing vs direct APIs (at 21 cr/$): consistent ~40-50%
>   markup (gemini 720p $8.57/min vs $6 direct; H3 $11.43 vs $7.80;
>   seedance std 720p $12.86 vs $9.07). House 480p-fast at $4.29/min
>   stays cheaper than anything on AA's price sheet. Seedance std
>   upressed: 1080p 72 cr, 4k 176 cr per 8s.
> - Seedance 2.5 video_extension WORKS as a take-rescuer: extended
>   b12_firecat (tk) and b01_trudge (goddess) +8s each, 16 cr per
>   extension at 480p (CHEAPER than t2v). Returns ONLY the new seconds
>   at a quirky 844x484 — scale and concat with the source; ByteDance
>   docs say a shot can be extended twice (~30s ceiling). Seam quality
>   unjudged (director hasn't reviewed).
> - CHAMPIONS VERDICT (director scored A/B/C triples, key unsealed):
>   **MiniMax H3 3 firsts (one tepid), Seedance 2.0-fast 2 (both
>   emphatic — "hilarious" climber, epic pig jump), Gemini Omni Flash
>   ZERO — last in 3 of 5 rows despite being arena #1.** Points ~13 /
>   10.5 / 6.5. So: (1) H3's Elo survives 480p normalization — its
>   quality is real, not a 2K sharpness subsidy; (2) arena crowd
>   preference does not predict this director's comedy-first taste;
>   (3) s20's one collapse (glitchy plates take) looks like seed luck,
>   not a model gap. Policy: Seedance 2.0-fast keeps the house crown
>   (3x cheaper than H3, and H3 can't run the frames+voices recipe);
>   H3 is now the blind-tested option for one-off no-dialogue
>   spectacle/establishing shots at 32 cr.
> - ROUND 2 VERDICT (2.5 vs 2.0-fast): **2.0-fast 4-1 again. Combined
>   8-2 over both rounds (one-sided p≈0.055) — the 2x-price successor
>   loses decisively.** 2.5's only wins in ten pairs both came from 2.0
>   body-physics flubs (round 1 handfoot realism; round 2 climber's
>   ten-foot legs) — never adherence, never comedy. 2.5 ALSO inherits
>   the unprompted slow-mo habit (whole-clip slow-mo lost it the
>   pigrace pair), so the anti-slow-mo prompt language stays mandatory
>   on 2.5. All director-loved comedy inventions (mom-and-aunt
>   skydive, helmetless bored son, tiny-goat dad) were 2.0 takes.
> - RESOLUTION VERDICT (blind, both delivered 480p): **480p won 3-2 —
>   a coin flip. Generation resolution does NOT systematically improve
>   content.** Every observed difference was content-level (720p
>   invented a cliff in lakerain, went "weirdly futuristic" on the
>   1880s kids, different cut structure in moletown) — confirming
>   higher res is a DIFFERENT GENERATION, not an upscale, but the
>   differences are seed luck with no quality direction. Note: BOTH
>   many-face prompts (zombies crowd, kids huddle) went to 480p, so
>   the face-budget "720p for the shot" rescue did not show up as a
>   default advantage — it stays a targeted fix (I Am Peace evidence),
>   not a reason to pay 28 cr over 12 by default. One directorial
>   split: boxers (Dawn 720p on punch-count logic, Alexis 480p on
>   connection physics). Policy unchanged and now blind-validated from
>   yet another angle: generate at 480p-fast; escalate resolution only
>   for the documented face-count failure mode. res_native.html
>   (sharpness half) still unviewed.

> Addendum (2026-08-10 — Seedance 2.5 lands on the CLI; blind round vs 2.0
> fast built, votes pending):
> - seedance_2_5 is live via the Higgsfield CLI (still absent from the web
>   pricing table / "coming soon" page — CLI-first again, as with 2.0).
>   Costs exactly 2x 2.0-fast: 24 cr @480p/8s, 52 cr @720p/8s (2.0-fast
>   12, 2.0-std 36). Resolutions 480p/720p ONLY — no 1080p, so a 2.5
>   master would need an upscale step. No fast/std distinction: its
>   `mode` enum is t2v / omni_reference / video_edit / video_extension,
>   so gen.py must pass --std to suppress the auto `--mode fast` (gen.py
>   --model choices now include seedance_2_5). New machinery: up to 50
>   reference assets (30 images), start+end images under omni_reference,
>   region-level video_edit, and video_extension (backward/forward) —
>   potentially a take-rescuer instead of a reroll.
> - Blind round (veo3_compare/run_seedance25_blind.py →
>   blind_seedance25.html): 2.5 default-t2v vs house 2.0-fast, five fresh
>   veo3 prompts, 8s, audio on, identical 480p re-encodes. VERDICT:
>   **2.0-FAST WON 4-1** — the 2x-price successor lost on the very axes
>   its marketing claims (prompt adherence: 2.0 nailed "the same
>   keyboard", 2.5 didn't; physics: 2.5's yogurt congealed to foam where
>   2.0's squirted, 2.5's panda walked on hind legs). 2.5's one win was
>   raw realism (hand-vs-foot fight; 2.0's "doesn't even look close to
>   realistic"). The comedy invention the director loved — dad riding a
>   tiny goat in the victorians pair — was 2.0. Third straight blind
>   where the cheaper/incumbent Seedance config beats the premium
>   challenger (std, Kling 3.0, now 2.5). POLICY: stay on 2.0-fast for
>   raw t2v; 2.5 unjudged on its actual new machinery — omni_reference,
>   video_edit, video_extension, lip-sync — test those pipeline-style
>   (start frame + audio refs) before writing it off entirely.
> - Neither model landed the implicit Bear Grylls joke (australian
>   bottle prompt) that veo3 once nailed — cultural-reference humor must
>   be spelled out for Seedance, both generations. 2.0 also misread
>   "baking out in the wilderness" as baking-food (oil-looking bottle)
>   and STILL won the pair on looks.
> - Blind-methodology lessons, both caught pre-vote: (1) a fixed shuffle
>   seed can deal every pair same-side (1810 put 2.0 on L all five times,
>   1 in 16) — simulate the deal and pick a mixed seed before shipping a
>   round. (2) Source duration is a model fingerprint that SURVIVES
>   re-encoding (2.0 emits 8.080s, 2.5 8.064s) — clamp with `-t 8`.
> - The belly-drum prompt is still nsfw-refused in 2026-08 (both 2.0 and
>   2.5, three retries each) — the 07-26 filter observation holds; don't
>   spend retries on it.

> Addendum (2026-08-09c — Planet Spaniel v3 reshoot round, pre-r/aivideo):
> Nine shots fixed in one evening pass (~250 credits fast). Three
> lessons. (1) CHARACTER-EXIT DISSOLVE: a07's mother delivered the
> biscuits and then DEMATERIALIZED mid-clip — when a prompt gives a
> character no business after their action completes, the model
> writes them out by fading them. The duration-clause fix from the
> face-fall family generalizes: "stays standing on the rim from first
> frame to last, never fades, never dissolves" fixed it in 3/3
> candidates. Give every character an explicit through-line to the
> last frame (or an explicit on-foot exit). (2) MARKING DRIFT, the
> real mechanism: Cuddlepup's crown spot kept re-rendering LOW on the
> blaze (reads as a second marking) even though the anchor's
> placement is fine — frame gens regress toward the breed-typical
> mid-crown lozenge, so a marking's POSITION needs the same per-shot
> vigilance as wardrobe. Director's actual objection was placement,
> not existence ("the spot is okay, just not low"): Nano Banana
> reposition edits ("sits at the very back of the crown, right
> between the ear bases, slightly smaller") fixed 5 frames; one
> (upside-down head) needed a geometry-aware rewrite naming where
> "back of crown" is in that pose. Ask WHICH property offends before
> deleting a feature — first instinct was removal, wrong policy.
> (3) The c03 "parachuting on ears" frame had prop-ified into literal
> fabric parachutes with cords (playbook's prop-ification family);
> an EDIT ("remove every canopy and cord; the ears alone catch the
> air, arched like open canopies") preserved the beloved composition
> where a regen would have gambled it. Also: colour diversity is a
> FRAME property — c08's "line of cavaliers" rendered all-Blenheim
> until the frame prompt named the four colours dog-by-dog; recolour
> edits on the existing frame kept the staging. All 9 shots rolled
> 2-3 candidates via a split batch (ready frames shot while edits
> rendered); every old take archived to rejects/, candidates_aug9.html
> gives the director per-shot swaps. REVIEW OUTCOME (same night):
> director kept the ORIGINAL take in 4 of 9 shots — including two
> whose flaws she'd flagged herself (e04 spot placement, c08
> all-Blenheim) — because the retakes lost unrepeatable charm the
> originals had: a silent bark and wobbly stance (b03), harder
> tail/ear flapping in the sunset (e04), a tracking camera + visibly
> exhausted dogs + background lightning in the storm (c08). "Things
> are pretty subtle to be fair." Retakes-regress-randomly, measured:
> even with 2-3 candidates per shot and QC on every one, the retake
> round beat a decent original only ~55% of the time. Two process
> rules from this: candidate pages must lead with the old take as a
> live CONTENDER, not a baseline exhibit — a flagged flaw is a
> preference, not a veto, once the director sees what the fix costs;
> and when a director picks by position ("the third one"), confirm
> whether the old take counts as #1 before installing — an
> AskUserQuestion pass caught four would-be misinstalls (her "third
> of four" did include the old take).

> Addendum (2026-08-09b — Rabbit Hole blocking review: the PORTRAIT
> PRIOR): Director audited 8 dialogue/group frames for stage-y
> blocking. Root cause across all of them: image models are trained on
> portraits, so their prior is "subjects face the lens" — and ONE
> profile clause loses to it (o2_riyadh literally said "standing in
> PROFILE facing the enthroned king ... the two men squarely face each
> other" and still came back angled to camera, with the courtiers
> grinning at the lens). What was missing every time was the explicit
> ANTI-LENS clause. Working formula for any shot where people talk to
> people, stated like the playbook's inversion-proof geometry (three
> ways + a negative): (1) camera position ("seen from the side", "over
> X's shoulder"), (2) each subject's body facing ("three-quarters
> toward camera, face turned to Y"), (3) every GAZE target by name
> ("her eyes on his face"), plus (4) "nobody looks at the camera."
> Group scenes have a second prior on top — the POLICE LINEUP: "a
> loose circle" renders as a line abreast facing the lens (a5d_council,
> a6d_circle). Fix is DEPTH staggering: shoot INTO the circle with two
> members' backs in the near foreground framing the shot — if nobody's
> back is to camera, it isn't a circle. Related dial: full-frontal =
> album cover, but full 90° profile reads flat too (a7e_blue_black) —
> film lives at three-quarter ("cheated" toward camera, face to
> partner). And b3b_moons re-confirmed summoning: a pure vista prompt
> grew two astronauts because the STYLE line contains "each
> CHARACTER's signature color" — people-words in style lines cast, so
> empty shots need them stripped. Promote the anti-lens formula to
> MOVIE_LESSONS prompting section once it survives a second project.

> Addendum (2026-08-09 — Eye of Argon animatic: the painterly default
> strikes again): Director's note on the v1 frames, verbatim register:
> the art was in "the bad painterly style AGAIN" — make it live action.
> I'd chosen 1970s-paperback-cover oil-painting style deliberately
> (period-appropriate to the 1970 fanzine source, forgiving on gore and
> faces), and it was still the wrong call: for deadpan comedy the frame
> must look like an expensive SERIOUS film, because a painting is
> already stylized and gives the absurdity no height to fall from. And
> the "painterly is forgiving on faces" half of the rationale is simply
> OBSOLETE (director, same day): Seedance 2.0 faces are basically
> flawless now — the one exception is small faces at low resolution
> (too few pixels), which is already the face-pixels law, and its fix
> is framing/resolution, never art style. This
> is at least the second cross-project painterly correction — treat
> live-action photorealistic as the house default STYLE line and go
> stylized only on explicit direction (memory: live-action-default;
> promote to MOVIE_LESSONS.md prompting section if it recurs).
> Supporting finds this session: (1) Nano Banana paints the character's
> NAME as cover-art lettering on 2:3 "character portrait" prompts — and
> invented "THE EMPTY FLAGON by R.E. HOWARD" on a tavern plate; anchor
> prompts need the no-text clause too, not just frames (crop rescued
> the painterly round; clause fixed the live-action round). (2)
> ElevenLabs voice-design rejects audition text under ~100 chars with a
> bare HTTP 422 — pad short lines with a second script quote. (3)
> Gemini listen.py confidently RANKED SIX TAKES on a zero-byte mp3
> (failed ffmpeg concat) — the pattern-completion law again; check the
> artifact exists before believing any listening verdict. (4) Local PIL
> typewriter cards (purple ditto ink, per-char jitter) beat generative
> text for chapter cards: free, exact typos, zero garble risk.

> Addendum (2026-08-08d — TK audio-QC audit: the ad-libs that one-way
> matching can't see): Director heard "bizarre dialogue" in the parlor
> scene; the audit found nine defective performed-audio clips across
> the film. Confession first: the batch ran with the MINIMAL qc_hook
> (motion+duration only) — the whisper cascade was never wired in, and
> pool_run passes (name, path) while the minimal hook read argv[1] as
> the path, so even that was misfiring. But the bigger finding: the
> standard cascade WOULDN'T have caught most of these. The word-match
> was one-way (scripted words present?), and Seedance's failure mode is
> ADDITION — invented lines ("Is this Florentine? I am Jrail Time of
> Qusmans"), doubled lines (Tom stuttering his own sentence twice),
> extra endearments (Nel ad-libbing "Dearest, we've been waiting...
> we're like peas"). A clip with a gibberish ad-lib scored 100%. Fixes,
> now in tk/qc_hook.py and the template: (1) TWO-WAY match — coverage
> of scripted words AND count of heard-but-unscripted words; (2)
> whisper hallucinates over silence (director's catch), so energy-gate:
> keep only transcript segments whose actual audio RMS > −45 dBFS, and
> set condition_on_previous_text=False. (3) "Tk" spoken by Seedance
> comes out "tea cake" / "Tee-Kay-Tee-Ha-Gale" — the TTS path had the
> Tee-Kay substitution but the CLIP emitter shipped raw "Tk" into
> dialogue prompts; phoneticize names in EVERY channel that reaches a
> voice model, and apply it to the whole prompt (names leak from action
> text into speech). (4) Wrong-speaker defects (a man performing the
> neighbor woman's Vegas dream-baby line) are INVISIBLE to any
> transcript matcher — word-perfect, wrong mouth; only the pointed
> Gemini listen catches those, so transcript QC never retires the ear
> pass. (5) Two MUTE pilot clips (b02, b12) had their narration lines
> table-marked as performed — the assembler used the mute clips' native
> audio and the lines (including the thematic keystone "What goes UP is
> beautiful") silently VANISHED from the finished film; when a pilot is
> prompted MUTE its lines must be VOICE_MODE "vo", and any QC sweep
> keyed on voice modes must not skip mode-None shots (mine did, which
> is why the hole hid). Also: b02's brother was off-model (twin of Tk)
> because the FRAME prompt said only "the two boys" — character
> descriptions must be restated in every frame prompt that shows the
> character, same law as wardrobe locks in clips. Whisper cascade
> verdict from 66 clips: base catches what small catches at ~11x the
> speed (escalations almost never flipped a verdict); detection quality
> lives in the matcher and the ear-check, not the model size.

> Addendum (2026-08-08c — TK film_v2: the 1.2-second sync drift and the
> 41 freezes): Director note said "voice sync a little off, maybe
> systematically one second." Measurement said progressively:
> −469 ms at seg 32, −1207 ms at seg 99 — drift GROWING with segment
> index is a concat-accumulation signature, never a single offset. Two
> wrong theories died by measurement: AAC priming (switching segments
> to PCM-in-MOV inverted but didn't kill the drift) and then the meter
> itself (audio was measured against *predicted* offsets; had to
> measure film-video and film-audio positions independently — video
> matched prediction to the frame, audio ran early). Root cause: any
> segment whose audio stream is even 20–90 ms SHORTER than its video
> leaves a timestamp gap in stream-copy concat, and the gaps COLLAPSE
> when the mix stage decodes the track to WAV — 102 segments of tiny
> shortfalls summed to 1.2 s. The cumulative per-segment shortfall
> table matched the measured drift to within 5 ms — that's what
> root-cause confirmation looks like. Fix: `align_av()` pass —
> apad/atrim every segment's audio to exactly its video duration
> before concat; residual skew ≤4 ms at every probe. Freezes: 41
> stretches ≥2.5 s in v1 → 0 in v2 via (a) setpts stretch ≤1.3x before
> tpad, (b) Ken Burns on all card stills, (c) slow push-in on VO
> segments whose clone-hold pad exceeds 1.5 s — a moving hold reads as
> a beat, a static one reads as a glitch. Verification kit that made
> this tractable: numpy cross-correlation of segment audio inside the
> film + downscaled-frame matching for video position + freezedetect
> counts. Don't ship an assembly on eyeball QC; the meter found what
> a full watch only vaguely felt.

> Addendum (2026-08-08b — TK full batch, 81/102 first pass): the 21
> misses were ONE emitter bug, the frame-path-drift law in a new coat:
> split-chunk names (_b/_c) were string-surgeried back to the parent
> shot with `split("_a")` — which only strips "_a" — so every
> continuation chunk requested a nonexistent start image and died with
> bare server "failed". Deterministic across two retry passes before
> the line was actually READ (grep the emitted gen line's
> --start-image, don't theorize about durations and filters first —
> twenty minutes of pattern hunting vs one `rev | cut`). Fix: carry
> the parent shot as DATA through the emitter, never re-derive it from
> the clip name. Also: json.dumps with default ensure_ascii ships
> literal \\u2014 into prompts — harmless to the model apparently, but
> use ensure_ascii=False in emitters. And a filter isolation, five
> rolls of evidence: BABY + BATHTUB is a hard Seedance block in any
> staging (rim-hides-everything included, dialogue removed included),
> while baby-alone passes (the train pilot) — the fix that worked was
> baby fully out of frame, implied below the tub rim. Test the pairing,
> not the elements.

> Addendum (2026-08-08 — TK pilots, all five first-roll passes):
> (1) **Seedance REWINDS a climax-painted start frame**: b12's start
> image had the fire-cat mid-leap; the clip's literal frame zero kept
> the composition (bridge, boy, lanterns) but reset the fire to sparks
> and PERFORMED the cat's formation and leap mid-clip. Under strong
> action prompts, start-image adherence is compositional, not literal
> — the model applies the moment-before law itself. Feed calm frames
> where literal continuity matters; climax frames get restaged, not
> obeyed. Dialogue clips (std, audio refs) adhered to frame zero.
> (2) **Native toddler voice works**: a no-audio-ref shot prompted for
> "a genuine toddler's voice, absolutely not an adult voice" produced
> exactly that (transcription-QC confirmed, no narrator leak) — the
> child-voice gap in ElevenLabs voice design has a Seedance-side
> workaround for on-screen child speech.

> Addendum (2026-08-08 — SKYLIGHT v5+v6: the singing arc and the
> office-attire pivot): Two rounds in a day. v5 added the director's
> singing device — the mania's crystalline voice is an IDEALIZED
> ElevenLabs sound-gen voice (deliberately not her TTS voice: the
> mania's edit of reality), while the crash replay and the karaoke
> both use her actual TTS actor la-la-ing (Gemini confirmed it reads
> as charming amateur singing) — same take, first heard with shame,
> then cheered ("That is exactly the right amount of notes!"). Plus
> sundress at mania peak, the change-back-into-uniform beat that
> announces "I need to go back" before the line, a glass-pendant
> keepsake, and an epilogue ending on sleep returning + the sun
> poster gone sincere. v6: the director asked what to do about the
> "stifling" coveralls; I generated ONE office-attire comparison
> frame (identical pale grey-blue button-ups + lanyards on everyone)
> instead of arguing in prose, and she approved on sight. The
> reasoning that sold it: coveralls carry prison coding that fights
> "the procedure must never read as punishment"; sameness IS the
> dehumanization; and under programmatic grading the shirt's blue is
> invisible in phase A and quietly returns in phase G — the uniform
> enacts the thesis. She keeps the lanyard on in the city (out-of-
> place with less costume). 42-frame repass, anchor re-seeded from
> the old anchor to preserve the approved face. Recurring fight: the
> model KEEPS building walls/fences at the perimeter (three
> violations across g02/d05 rolls) — the premise is "no wall, the
> line is the wall," and every perimeter prompt now needs NO-wall
> stated three ways. Decision-materials-over-prose is becoming the
> house style with this director: one 2-credit comparison frame
> settles what three paragraphs wouldn't.

> Addendum (2026-08-08 — README reel: ffmpeg eats stdin inside shell
> loops): Cutting a highlight GIF from the Long Game festival v20 with
> per-line `ffmpeg -ss` extractions driven by `while read t d; do …
> done <<EOF`, four of eleven clips came out silently wrong — right
> file count, wrong content, no error. Cause: ffmpeg reads stdin for
> its interactive commands, so each invocation ate the leading
> digit(s) of the *next* heredoc line before `read` got it: 249.3
> became 49.3, 369.3 → 69.3, 549.3 → 49.3. The signature is seek
> times that look like the requested time with the head bitten off.
> Fix: `-nostdin` on every ffmpeg inside a loop that reads stdin
> (`< /dev/null` also works). Promoted to the playbook. Bonus
> gotcha from the same session: don't trust burned-in `drawtext`
> pts labels on `fps=1/N` thumbnail passes for picking cut points —
> the fps filter renumbers pts, so labels drift ~one sample off;
> verify times with direct `-ss <t>` single-frame seeks instead.
> The director arrived with a numbered list (and kept adding to it
> mid-build — three notes landed while frames were generating; the
> spec's single-source-of-truth structure absorbed them without
> re-planning). Standouts: a Severance-nod establishing shot (three
> doors: MACRODATA / MICRODATA / MESODATA REFINEMENT — Nano Banana
> rendered all three signs legibly in ONE frame), the poster gag
> ("We've seen the sun. There's one right over there."), the threshold
> restructure (sneak-out → heartbeat + suspense cue at the line → ALL
> sound cut dead on the grass for an anticlimactic "you could always do
> that" beat → giddy run), and a name arc: the mania hands out
> escalating self-names (Luminara, title page "Luminara Seraphina
> Vesperlight") that resolves in the coda with a nervous "call me Lucy"
> — Luminara and Lucy both from lux; the director noticed her own name
> is light-themed and vetoed my accidental "Dawnstar." Sound: hostile
> return-hum derived as hum + itself detuned 3% (-6dB) + sub-octave —
> slow beating dissonance, "same hum, wrong" — for the sleep-starved
> return (director: mania's sensory overload turns irritating). Craft
> notes: (1) I REPEATED the dict-key splice corruption from 08-05
> (anchoring inserts on keys that exist in PHASE_OF/LINES first) —
> the excise-and-reinsert repair works, but the real rule is anchor
> ONLY on two-line strings that include the entry's body text.
> (2) A "stitched compound badge" prompt invented a fictional mining-
> company logo; exact-text badge wording ("G-1483") fixed it and gave
> a better shot (both names visible for M-201's pause). (3) Director
> guidance now on record: comedy carries her films; never imply
> characters slept together; cast lead voices by her ear.

> Addendum (2026-08-06c — TK animatic v2: the narration trap has a VO
> form, and I fell in it hours after logging the clip form): The v1
> script converted the novel's prose into a NARRATOR — 50% of chars in
> one voice describing scenes while characters stood silent (director:
> "it shouldn't be a narrator's voiceover while he sobs completely
> silently"). Same disease as talking-heads, different organ: the
> failure isn't where the words are SPOKEN (Seedance vs VO track), it's
> that prose-shaped source reconstitutes as prose-shaped telling unless
> a formal rule blocks it. The rule that fixed it (now in the playbook):
> **narration may only play over intertitles/documents and the
> narrator's own solo shots; anyone visible on screen speaks for
> themselves.** Mechanical conversions that fell out of it: narrator
> facts become on-camera dialogue with a diegetic listener (the memoir
> dictation scene absorbed six orphaned facts); a described interior
> thought becomes the character saying it small and aloud (Hinky Dink's
> "Will they remember me when I'm gone?", Tk's "You can't see me" in
> the grass); a described reaction becomes a bystander's line (the
> crowd, not the narrator, tells you Peach is ruined). flo_old 50%→24%
> of chars, and the remainder is on-camera or self-narration. Also:
> TTS reads "Tk" unstably ("tick", "tuck") — pronunciation-substitute
> at TTS time (\bTk\b → "Tee-Kay"), never in the script text.
> director's solo session): New project `tk/` adapts Robert Drain's
> unpublished novel *The Great Work in the United States* (Dawn's
> father; gitignored per the copyrighted-source rule). Maximalist
> treatment at tk/TREATMENT.md — deliberately 3x overlength, prune
> later; Florence-POV provisional pending the author's read at ~v3.
> Secondhand lessons from Robert's own earlier session (Claude desktop
> app, Opus 5, different workspace — his files never landed in this
> repo): (1) He loved seeing his characters in Nano Banana frames,
> then was disappointed when the movie pass came out as talking heads +
> wall-to-wall voiceover narration. That IS the model's default when
> handed novelistic prose: narration-shaped input begets narration-
> shaped film. The pipeline's fix already exists (animatic-first,
> voice-lock's "no narrator" clause) but arrives too late if nobody
> converts the SCRIPT from telling to showing — so the conversion has
> to happen at treatment time, and Claude should pitch visual stagings
> proactively rather than transcribing the director's prose into
> shots. Promoted a line to the playbook's new-director section.
> (2) He burned a session iterating ~10x on background flags in one
> office frame. New-director expectation-setting belongs in the FIRST
> conversation: mediagen has an irreducible blooper floor, director
> attention is the scarce resource, and it should go to story, casting,
> and pacing — the existing two-rewordings law covers the mechanics,
> but the norm has to be said out loud to a newcomer. (3) Model choice
> matters for direction quality; his session ran Opus 5 rather than
> Fable 5 — nothing actionable in-repo beyond noting it.
> Director notes recast the film: G-1483 is now a woman (Dawn picked the
> look from a comparison frame — the new anchor was SEEDED from a crop
> of that exact frame, which kept the face she liked), Iris became RAY
> (male friend, same function, name still light-themed), and the
> director's core complaint was the VOICE, not the visuals — "extremely
> uncharismatic." Casting lesson: my original briefs described neutral
> sincerity ("sincere earnest resting tone, no irony") and got exactly
> that — flat. The recast pool wrote CHARISMA as the resting state
> ("smiling quality", "leans into words with relish", "a ready laugh
> close under the surface") and the director picked from a 12-candidate
> audition page in one pass (gf_sunlit_2). Ask the director to cast by
> EAR from a page; don't pick voices by pitch stats alone — stats only
> filter (the child-like flag still earned its keep, 3 of 12 flagged).
> Pronoun-swap mechanics: bulk string replace on a spec is how you
> corrupt it (s.index found PHASE_OF's key, not FRAMES', and spliced
> prompts into the phase map — repaired by line surgery). The reliable
> recipe: grep every masculine pronoun with line numbers, build
> line-keyed edits each guarded by a must-contain check, then re-grep
> and audit survivors (all should belong to other characters — that
> audit caught the operator's "There he is."). Also: the "quiet
> science-fiction drama" STYLE line summoned alien coral towers into
> ONE ordinary-park frame (style-genre summoning, playbook law) — an
> "ordinary present-day park, no futuristic architecture" clause fixed
> it first roll. Fastest full turnaround yet: gender swap decided to
> animatic_v3 delivered in one session (~50 frames, 31 lines re-TTS'd,
> ~110 credits).

> Addendum (2026-08-05b — five-film notes round: I Am Peace v4, Steve
> v4, Mother v6, Homo Sapien v3, Honey finale candidates. ~484 cr):
> - I AM PEACE, nine notes in one pass (all re-rolls at 720p fast —
>   this project's 21:9 painterly faces have a 480p-distortion
>   history). The instructive ones:
>   - s03 "does it pan to her?": the gen line passed BOTH anchors into
>     his solo close-up (mv_clips DEFAULT_REFS), and the queen ref
>     summoned her gold curtain/lantern world into the right half of
>     frame + a default pull-out toward it. Summoning law, ref
>     flavor: DEFAULT_REFS is a summoning vector — motion.py now pins
>     s03 to ["conqueror"]. Re-roll: true edge-to-edge extreme close,
>     flames literally burning in his irises on "fire behind his
>     eyes" — lyric-literal beats the metaphor every time.
>   - s05 off-model General: he was baked into the start frame by the
>     "she is TINY beside the General" clause in HER descriptor —
>     the character-constant law strikes via a SIZE COMPARISON. A
>     comparison clause names the other character, and naming
>     summons. Fix: restage him strictly FROM BEHIND (faceless =
>     can't be off-model, per the faceless-extras law); shot an
>     alone-variant too (s05_her_reveal_alt) for the director.
>   - s06 spear gag inverted per director: instead of fighting the
>     phallic misread, lean in — spears leveled AT her, her fingertip
>     flicks each UP to vertical attention. Frame retry #1 (side-on
>     line, "first spear halfway up") staged mushy; retry #2 with a
>     STATE-CONTRAST frame (rank behind her already vertical, rank
>     ahead still leveled) read instantly. For a traveling-wave
>     action, paint both states with her at the boundary — the clip
>     just moves the boundary.
>   - Lyric-sync surgery: split s12's window at 71.4s into
>     s12a_one_kiss (kiss pressed to her own fingertip, laid on his
>     lips, ONE finger up) + s12b_star_reach (real starfield, ribbon
>     of starlight bending into his open palm — "witch-path" lyric
>     licenses magic even in a medieval setting). s14 restaged for
>     "fingers traced a language no page could script": she traces
>     her own collarbone then presses his gauntleted hand to her
>     waist — his FIRST touch of her, moved up from 141s to 90s.
>     Seedance invented a mid-clip cut to his thunderstruck face and
>     it plays as intentional coverage.
>   - s27 "fleet leaves" read as departing for another campaign
>     (black war-sails + storm sky = menace). Peace needs PROPS, not
>     captions: pale linen sails, banners struck, flower garlands on
>     the rigging, calm gold dawn, bird nesting in the retired
>     helmet. First try.
>   - s28 armor: baked in the frame (his wardrobe wasn't in the s28
>     frame prompt at all — the anchor's plate rode in). End-state
>     shots need the wardrobe stated even when the constant doesn't
>     carry it.
> - Face-fall class note (Steve popcorn, Homo Sapien wildflower):
>   "wearing a big SMILE" sets only the START state — the model lets
>   expressions decay over ~4s. The working lock is a DURATION
>   clause: "keeps the grin from first frame to last, never fades,
>   never goes blank". Both shots re-rolled clean on the first try
>   with it (2 takes each; both takes held in both cases).
> - Mother: Ember's closet wardrobe-bleed traced to her constant
>   having NO clothing lock at all (dress existed only in her anchor
>   image) + a scene full of hanging coats; constant now carries the
>   amber dress (non-arcing, so safe). Busker glitch fixed by 3
>   candidate rolls, picked by 1fps contact-grid continuity (tk4).
> - mv_storyboard.py now renders an optional frames_spec.CAST header
>   (name + anchor portrait + blurb) — added for mother and
>   i_am_peace2; directors kept asking who was who.
> - Honey finale: "goo too sticky" is a MOTION-TEXT problem (seeps/
>   beads/honey-soaking words), not a frame problem. Three dry
>   crystalline alternates staged as candidates (rain-through-glass,
>   caustics-on-forearm, light-fill), none installed — director
>   picks. The light-fill one over-advanced up the hand: "boundary
>   pauses at the knuckles" survives rain/caustics staging but loses
>   to "amber rises like dawn light" — a filling metaphor implies
>   completion.
> - Ops: a `( cmd & )` detached inside a Bash call died with the
>   2-min tool timeout (SIGTERM hits the process group; ffmpeg
>   "finalizes" a truncated-but-valid mp4 — steve movie_v4 came out
>   14s long and LOOKED done). Long encodes go through run_in_
>   background, never subshell-&.

> Addendum (2026-08-05 — Rabbit Hole nit rounds, three new failure
> classes named):
> - IDENTITY ANCHORS OVERRIDE AGED FRAMES: close-up shots of aged
>   characters kept de-aging (Pink's silver hair going chestnut)
>   because the gen line passes the YOUNG identity anchor as --image
>   ref, which beats the aged start frame at close range. Fix: blank
>   the anchor refs on aged-character shots — the start frame alone
>   carries identity. (c2b_hands, 3 takes to diagnose.)
> - FRAME_COPIES are derivatives too: shots that copy another shot's
>   frame (a3bb/a3d copying a3_grey_recruit) keep the OLD image after
>   the source regenerates. Refresh copies whenever the source
>   changes; same disease as the frames720 staleness.
> - The content filter reads "cloaked figure lying in bed + sheet
>   pulled up" as a corpse (NSFW reject ×3). Fix by staging life:
>   "chest rising and falling", "resting peacefully", blanket drawn
>   "around the shoulders" — the euphemistic sheet-over-face is the
>   trigger, not the ward itself.
> - Also: air-kiss prompts render as "spitting air at each other" —
>   a blown kiss off the fingertips + theatrical catch reads far
>   better and keeps the no-touch rule visible. And the g3b VO line
>   was missing since day one (slice_vo mis-cut had filed g3's tail
>   under g3b's name; the real line was never rendered) — whisper the
>   per-shot vo/ files against LINES when a narration beat feels
>   absent.
> Addendum (2026-08-05 — SKYLIGHT animatic v1, same-day build):
> Dawn's bipolar sci-fi scriptment to a 9.5-min 56-shot animatic in one
> day. The big design call: the script's color-grade roadmap (phases
> A–G, "his regulator, not the world") is applied PROGRAMMATICALLY at
> assembly — spec.PHASES → eq/colorbalance in make_animatic.grade_vf —
> with frames generated in one neutral look. Payoffs: the drift is
> continuous, the phase-F undershoot is exact, and the scene-14 plaza
> replay is literally b10_plaza's frame under the phase-D grade
> (FRAME_ALIAS mechanism). Verified side by side: the same sunlit frame
> goes from charming to evidence. Keep this for the film pass — grade
> clips on the timeline, not in prompts. New mechanics learned:
> (1) ElevenLabs create-previews 422s on audition text under ~100
> chars — pad minor-role lines. (2) Write preview_ids.json INSIDE the
> design loop; a later brief's crash loses every earlier brief's
> adoptable ids (cost one re-roll of 4 briefs). (3) The quiet-word
> ambience law struck twice more (park, apartment — both prompts full
> of "gentle/faint/soft", both ~-45 to -60 LUFS); rewording to what the
> room actively DOES (dawn chorus, compressor + clock + traffic) fixed
> both first try. (4) "No response received" submission failures hit
> 2k anchor refs even SERIALLY, not just under concurrency — six tail
> frames failed repeatedly until 1024px anchors_sub copies fixed all
> six on the first retry. Downscale refs before ANY batch, serial
> included. (5) Measured: nano_banana_pro 2k frame with refs = 2
> credits (the "frames are noise" rule holds). Unexplained: ~2,600
> credits left the workspace balance today that Skylight's ~110 can't
> account for — check whether another session's batch was running
> before assuming pricing changed. Synthesized-sound wins: the eeee-onk
> squeak (ElevenLabs SFX) passed Gemini fault-check; the procedure
> chime is two ffmpeg sines; humwarm is the hum + itself pitch-shifted
> a fifth at -20dB (harmonically locked by construction). Voice cast is
> six designed voices, provisional, unheard by the director as of the
> build.

> Addendum (2026-08-04 — the stale-derivative disaster, Rabbit Hole):
> 15 of 16 frame restagings from the director-notes round silently did
> NOTHING: rabbit_hole clips generate from frames720/ (downscaled
> derivatives), and I regenerated frames/ without refreshing the 720
> copies — every "fixed" clip rolled from the July-28 start frame. The
> director caught it ("basically none of the start-frame fixes seem to
> be fixed"). Root cause: each project has a different start-image
> convention (dognapped frames_sub/, rabbit_hole frames720/, goddess
> and planet_spaniel raw frames/) and I verified the regenerated ART
> instead of the generator's actual INPUT. Two fixes: (1)
> rabbit_hole/make_images.py now writes the frames720 derivative
> itself on every frame; (2) new checklist step — after any frame
> regen, `grep start-image videos_*.sh` and stat-compare mtimes of the
> exact path the gen line uses before rolling. Also from this round:
> VO edits that lengthen a line (added pause, added overlay shout)
> push the segment window past the clip and freeze the tail — the
> dognapped push-in treatment is now in make_movie.py too (pad > 1s).
> Addendum (2026-08-03b — DOGNAPPED notes round + Rabbit Hole notes
> round, the "fix the FRAME, not the prompt" session):
> - Three stubborn DOGNAPPED defects all traced to START FRAMES, not
>   prompts: b13's graffiti walls + backwards phone were baked into its
>   frame (two prompt rewordings failed before anyone looked); b12's
>   Moz pop-in happened because Moz wasn't in the frame at all but had
>   a performed line; b14's puppy-eyes were aimed at camera because the
>   frame put the men BEHIND the dog. When a shot fails the same way
>   twice, pull up frames_sub/<shot>.png before rewording anything —
>   start frame overrides prompt (existing law, new corollary).
> - Phone-orientation lesson: models render phones face-out roughly
>   always. Restaging to SPEAKERPHONE flat on the table killed the
>   problem instantly and read better on screen. Change what happens.
> - Overlay lines that outlast the 15s clip cap (b23's "Obviously"
>   beat) freeze the tail no matter the take. Fix in the assembler: a
>   slow whole-segment perspective push-in (goddess kenburns math)
>   makes the hold read as an intentional beat. Applied automatically
>   for speech pads > 1s in dognapped/make_film.py.
> - Rabbit Hole VO surgery: spec.LINES holds the POST-slice texts, so
>   a changed line just needs its own mp3 re-TTS'd — no slicing. (I
>   re-derived this the hard way; SLICE_PLAN is historical.) When a
>   slice IS needed, cut at whisper word-timestamps, not char-fraction
>   silences. And division of labor for audio QC: whisper for verbatim
>   words, Gemini for accent/pronunciation judgments, ffmpeg
>   band-energy for FX claims — Gemini hallucinated on two of three
>   verbatim checks today.
> - The "BAY-tuh" TTS_SUBS hack was the CAUSE of Red's weird beta
>   pronunciation (renders as "bite-a"); plain "beta" reads correctly
>   on eleven_multilingual_v2. Suspect old phonetic-respell hacks
>   whenever a pronunciation is "close but weird" — re-audition plain
>   spelling first (5-take carrier-phrase audition, ~0 cost).
> - Signature-color grammar cuts both ways: a model-invented red scarf
>   on a background survivor read as a CHARACTER to the director. In
>   color-coded films, negative-prompt the signature colors on extras.
> - Scale illusion: person-sized lit windows made the vast station
>   read tiny. Scale cues (window size vs hull) matter more than any
>   "colossal/vast" adjective; and a stray human figure in a window
>   destroys both scale AND reads as a mystery character.

> Addendum (2026-08-03 — friends_live full shoot + goddess film pass,
> first 3 minutes):
> - friends_live: the 17 remaining shots (of 22; 5 pilot keepers from
>   July reused) all landed first try, 7 workers fast, zero failures.
>   The liminal locked-off style reads 18/22 "near-static" on the
>   motion meter BY DESIGN — for this project the meter's static column
>   is nearly useless and the SPIKE column is the whole QC. Two spikes
>   verified by eye: s09 had a real mid-clip camera jolt on a locked-off
>   shot (re-rolled clean), s22 had a letterbox/aspect snap right after
>   the start frame — Seedance re-framing away from the start image,
>   spike prints at ~0.0s. s22's re-roll ALSO spiked at 0.0s but for a
>   benign reason: the start image's heavy film grain dissolves over the
>   first frames. Same timestamp, opposite verdicts — scrub before
>   re-rolling a 0.0s spike. movie_v2 assembled; rejects archived.
> - goddess film pass (a01–c01, 3:10): reused the 1.2x animatic timeline
>   WHOLESALE — each film segment takes its audio (narration + pads)
>   straight from the cached animatic segment and only swaps the video
>   for a fitted clip (trim if long, setpts up to 1.35x then clone-pad).
>   Zero new TTS, bed mix graph reused with spans clamped to the
>   excerpt. This is the cheapest animatic→film upgrade path we've
>   found; template-worthy if it survives director review.
> - Long narration segments (b05 25s, b06 31s) split into A/B half-clips
>   from the SAME start frame with different action beats, butted
>   mid-segment. The b06 join reads as a natural beat change.
> - Painterly under-read confirmed again: 9/12 clips below 1.5 on the
>   meter, all five worst perform their scripted action on frame
>   triptychs. b04 dolphins re-roll fixed the 2.9s glitch cut the
>   director caught (spike meter now clean on the new take).
> - showcase.html is now GENERATED: repo-root make_showcase.py holds the
>   VIDEOS manifest (one dict per card, storyboard links, stable anchor
>   ids for giving notes); it errors on missing files. Edit the
>   manifest, rerun, never hand-edit the HTML.

> Addendum (2026-08-02b, infrastructure — pipelined QC + fix loop, built
> after the DOGNAPPED postmortem showed 35 min of generation inside 5.5
> hours of wall-clock):
> - pool_run now fires an optional per-project qc_hook.py on each clip
>   at download time (detached; never holds a worker slot). Hook =
>   motion + spike + faster-whisper cascade; report.txt accumulates
>   verdicts DURING the batch.
> - faster-whisper install on this machine was a fight: pip resolves an
>   `av` that won't build — `pip install --only-binary av av`, then
>   `pip install --no-deps faster-whisper`, then ctranslate2/tokenizers
>   by hand; and conda's OpenMP clashes with ctranslate2's
>   (KMP_DUPLICATE_LIB_OK=TRUE required). base-int8 does a 15s dialogue
>   clip in 4.4s with a transcript as good as whisper-small CLI's 50s.
> - fix.py one-shot loop validated end-to-end on b10_rug (roll ->
>   cascade QC -> candidates.html in --review; --install archives the
>   old take, rebuilds the segment, reassembles film_vNEXT in the
>   background). Director's design constraint, worth keeping: assembly
>   NEVER blocks on human review — auto-pick installs best-by-QC and
>   the human reviews the assembled film, swapping takes after the
>   fact (takes are all archived, so a swap is fix.py --install).
> - Director timing question answered with measured numbers: fast
>   clips median 2.3 min, std 3.7; 7-worker throughput ~1 clip/50s;
>   34-clip batch = 29 min wall. The QC hook should collapse the next
>   film's QC phase into the render window.

> Correction (2026-08-02, director review of the goddess pilot claims):
> the 2026-07-31 note "b04 dolphins stayed static even with the token
> gone (0.69)" is WRONG — the dolphins move on playback; the meter
> under-read them (small/low-contrast movers). The clip's real defect is
> a hard discontinuity at ~2.9s. Consequences: (a) sub-1.0 motion scores
> are suspects only — the playbook camera rule now says so; (b)
> motion_score.py grew a SPIKE column (max/median frame difference) that
> catches exactly this cut class (6.5x at 2.9s on the dolphins);
> verified causes of spikes so far: glitch cuts, intentional Seedance
> coverage cuts (b04_pee cuts to Voss's close-up ON his line — kept),
> and motion-smear of very fast subjects (b01 sprint pass). Leads, not
> verdicts, in both columns.

> Addendum (2026-08-02, dognapped — full shoot + assembly; 44 clips + 7
> re-rolls, film_v1.mp4 6.1 min, ~1,240 cr total for the film pass):
> - Recovering "failed" jobs from `generate list` by prompt-substring is
>   a FOOTGUN: two shots shared the phrase "plush hedgehog" and the
>   download grabbed the wrong job's clip (c04's wide landed as
>   b06_receipt — caught only because whisper heard silence where lines
>   should be). Match on a phrase unique to the shot, and sanity-check
>   the downloaded clip's DURATION against the requested one.
> - Whisper-vs-script word-bag matching over-flags heavily on a
>   Cockney cast (11 flagged, only 3 real): numerals ("60"), elisions
>   ("jewl'ry place"), homophones ("unsurprised") are false alarms.
>   Pipeline that worked: word-bag flag -> read transcript side by side
>   -> pointed Gemini yes/no on the disputed WORD -> re-roll only
>   confirmed flubs. Real flubs repeat across seeds when the word is
>   the problem ("besotted" garbled twice, wait— roll 2 was CLEAN per
>   Gemini; whisper misheard the same rare word twice). Trust the
>   pointed ear-check over whisper on rare words.
> - "This is a kidnapping" came out "kidnap him" on two seeds with two
>   ears agreeing — accepted as in-character elision rather than
>   burning roll 3 (95%-there law). Directors can order a dub later.
> - Phone-EQ verification: Gemini declared the filter "completely
>   absent"; volumedetect band-split measured a 15dB HF cut exactly as
>   designed. Audibility questions are MEASUREMENTS (the law holds).
> - Speech-clip loudnorm at anchor+2dB, overlays on scripted offsets,
>   and the phone lines landing in the staged listening beats all
>   worked first assembly; total re-roll rate for the whole film: 7/44
>   with zero retake regressions caught after the fact.

> Addendum (2026-08-01b, dognapped — film-pass pilot round; 6 pilots + 3
> re-rolls, all fast-upgraded-to-std for audio refs, ~170 cr):
> - START-FRAME fidelity cuts both ways: both "failed" pilots were clips
>   FAITHFULLY following start frames that contradicted the clip prompt.
>   b01's frame painted the dog mid-sprint ON the conference table (two
>   floor-level prompt rewrites lost to it — the model resolves prompt-
>   vs-frame conflicts in the frame's favor); b04's frame had graffiti
>   baked in from the animatic, so "no graffiti" fought the start image.
>   Before re-rolling a "wrong" clip, diff it against its START FRAME:
>   if the frame stages it, fix the frame — or embrace it (we rewrote
>   the zoomies gag as a table sprint; funnier than the script).
> - "No extra dialogue beyond the quoted lines; nobody mutters, hums or
>   ad-libs" killed a spurious mumbled line first try (whisper caught
>   it: "I just want it fluckin'" inserted between scripted lines).
> - Three speakers + three --audio refs at the 15s cap: word-perfect,
>   right voices, right order (b04 roll 2). The multi-ref recipe holds
>   even with the pads squeezed.
> - Designed-voice adoption after preview expiry: moz_wiry previews
>   predated preview_ids.json tracking, so the winner was unadoptable.
>   Re-running design with the SAME approved brief + Gemini rank of the
>   fresh previews + save worked; new voice passed accent/artifact QC.
>   Per-character LUFS after any recast: new Moz ran 6.6dB over MrsF —
>   in-file gains to a common -19.5 before any mixing.
> - Dialogue-film motion floor: performing clips with one dog-sized
>   mover in a wide lair sit at 0.87-1.2 on the meter (small-area law,
>   again). Frame-strip verification, not re-rolls.

> Addendum (2026-08-01, whispering_earring — full 18-clip batch, fast
> 480p, ~280 credits, director skipped the pilot round on a small film):
> - motion_score's 1.5 "still" threshold is calibrated on photoreal
>   footage and UNDER-READS painterly films: all 18 clips scored
>   0.25–1.15 ("18/18 near-static") while frame-pair inspection showed
>   every one performing its staging — a door swinging fully shut scored
>   0.60, a hand burying the earring 1.15. Dark palettes, locked-off
>   cameras, and flat brushwork regions all shrink mean luma diffs. On
>   stylized films, verify low scores with first/mid/last frame pairs
>   (hstack contact pairs are enough) before re-rolling anything; only
>   scores at the very bottom of the FILM'S OWN distribution on shots
>   whose staging demands action are suspects.
> - The mute-clip recipe held up: all audio (narration, whispers, music,
>   beds) lives on the assembler timeline; clips prompted as "a
>   completely silent film" produced no spontaneous narrators and no
>   garble. The one staged-speech shot (Kadmi questioning the earring,
>   lips moving, prompt variant without the no-lips clause) read
>   correctly under narration.
> - Seedance's 15s cap vs long narration holds (16.5s, 19.6s): generate
>   15s and setpts-stretch to fit at assembly — ≤1.35x is invisible on
>   painterly ambient motion (candle flicker, fluid trembling).
> - CLIPS=1 mode in make_animatic.py (prefer outputs/video1/<shot>.mp4,
>   separate final_segs cache, no slug overlay) turned the animatic
>   builder into the final assembler with the same shot table and audio
>   graph — zero drift by construction, and the animatic → film upgrade
>   was one env var.

> Addendum (2026-07-31, planet_spaniel — full shoot, animatic-to-film in
> one session; 38 clips fast 480p, film_v1.mp4 6.6 min):
> - The ear-flight premise SURVIVES motion: flying-puppy pilots came
>   back genuinely airborne with beating ears (motion 14.3), no
>   slow-mo, identity held. Whimsical-physics premises don't need
>   special prompt language beyond the start frame + active verbs.
> - motion_score under-reads SMALL-AREA events: the egg-hatch scored
>   0.8 while visibly performing (crack->burst->head out) because the
>   surrounding nest is static. Below ~1.0, spot-check start/mid/end
>   frames before re-rolling — five of seven sub-1.0 clips here were
>   actually performing their (quiet) staging.
> - A batch tail of rate_limit_reached is CONTENTION, not credits —
>   another session was shooting on the same workspace; pool_run's two
>   attempts both hit the 8-job cap. A 2-min cooldown + re-run (fewer
>   workers) cleared all 8. Balance check still first — this time the
>   balance HAD also dropped ~3k the same day, from outside the
>   session. At <500 cr, no re-rolls without director sign-off.
> - ElevenLabs quota upgraded to 600k chars mid-project; all
>   seed_audio clone lines re-TTS'd with real Brian (v3, 6.6 min — the
>   clone's slow reads had inflated v2 to 7.2). Tier bump also freed
>   voice slots: the designed narrator winner is now adopted
>   (wdoTgzLEb6GkuKqbzTJW) and parked for a director A/B.
> - make_film.py pattern worked first try: reuse the animatic's exact
>   per-shot timing and mix graph, swap stills for clips (trim long /
>   tpad-clone short past Seedance's 15s cap). Zero timing drift
>   between animatic and film by construction.

> Addendum (2026-07-31, goddess pilot pass — "static" is a stillness
> token, and a pace A/B rig):
> - Director wanted faster narration; stills-only animatics overstate
>   slowness, so we built compare_speeds.mp4: the same 5-shot pilot
>   stretch (real Seedance clips under the VO) at 1.0x/1.2x/1.5x
>   speech, labeled, in one 2-min file. make_compare.py in goddess/.
>   Speech speed is a mix-time knob (rubberband on the VO only; music,
>   beds and title holds untouched) — atempo warbles at 1.75x,
>   rubberband is clean at 1.5x; >1.5x wants a re-TTS, not a stretch.
> - THE FIND: "Locked-off static camera." in a clip prompt reads as a
>   whole-scene stillness token, exactly like "slow". Controlled A/B on
>   b01 (same prompt, token removed): motion score 0.88 -> 4.02. All
>   three pilot clips carrying the phrase scored under 1.0 across TWO
>   prompt rewrites with aggressive action language; the two clips
>   without it scored 4.6/5.5 on round one. Camera stillness must be
>   phrased motion-neutrally ("the camera does not move") or left out.
>   Playbook rule rewritten in place.
> - b04 (dolphins) stayed static even with the token gone (0.69): its
>   START FRAME paints the dolphins already mid-leap — the frozen-climax
>   trap again, now confirmed on animals. Restage the frame (dolphins as
>   shadows under the surface) before the real shoot.
> - Two infra notes: pool_run's shlex dies on any apostrophe inside the
>   single-quoted prompt (oak's, vision's — cost one failed submission
>   and one parse crash; sweep prompts for apostrophes before running),
>   and make_animatic's skip-existing cache trusted a 0-byte segment
>   left by an interrupted run — v5 crashed twice on it; the builder now
>   unlinks unreadable cached segments and rebuilds (fix is in
>   goddess/make_animatic.py, worth porting to the template).
> - Concurrency: two pilot submissions bounced off the 8-job workspace
>   cap mid-batch (another project shooting simultaneously); pool_run
>   re-run = clean retry, nothing billed.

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

