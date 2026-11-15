# 10. Content filters: detail

The measurements, recipes and examples behind section 10 of [MOVIE_LESSONS.md](../MOVIE_LESSONS.md). Most of it is the playbook's full text from before the 2026-10-29 rewrite, kept word for word. When a rule is promoted into the playbook, its detail goes here.

**Don't restage around a filter you haven't hit.** The same film dressed
its entrants and invented a whole replacement image on the theory that
bare skin would be rejected; the source strips them to underwear, and
rebuilt that way every frame passed, as did a fully nude creature frame.
Non-sexual body horror clears image generation. Speculative
self-censorship cost real fidelity — test the actual boundary with one
cheap generation instead.

**Seen 2026-10-17:** Seedance refused a lone suited man walking at the lens on pure black (`ip_detected`: an isolated figure on black reads
as a celebrity) and a pistol fired at someone (`nsfw`); H3 took both, the shots added afterwards as rendered muzzle flashes and a muffled sound.
For a GIANT creature walking, Seedance only sways it in place: Kling 3.0 (pro, 10 s) strides it, Veo 3.1 adds destruction; both are on the
higgsfield CLI (`kling3_0`, `veo3_1`).
To get a giant's SCALE right in a still, frame an extreme wide with the people tiny (anchors waived as `name:tiny`). A close or medium framing
pulls the giant down toward human size: Immemorial's kaiju hand came back about two metres wide even when the prompt said twenty
(her note: "here they're like two feet"). In the extreme wide the palm came out wider than the whole camp (2026-10-24).
In an over-the-shoulder still with two cast refs, Nano Banana can paste one person's HEAD onto the other: Marion's hair knot went onto
Eli's shoulders. Spell out the hair and glasses of the person seen from behind (Eli: loose wet hair, clear glasses).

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
starts getting auto-rejected, so stop resubmitting it and find which input trips the filter. The output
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
