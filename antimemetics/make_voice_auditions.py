#!/usr/bin/env python3
"""Voice-design auditions for the Antimemetics film.

One ElevenLabs voice-design prompt per character; each returns 3 previews.
Previews are saved to auditions/<char>_1..3.mp3 with their generated_voice_id
recorded in auditions/voice_previews.json — no voice slots consumed until the
director picks (then create-voice-from-preview promotes the winner).

Usage: python3 make_voice_auditions.py          (skips existing; re-run = retry)
Then:  python3 make_casting_page.py             (builds casting.html)
"""
import base64
import json
import time
import urllib.request
from pathlib import Path

HERE = Path(__file__).parent
OUT = HERE / "auditions"
KEY = (Path.home() / ".elevenlabs_key").read_text().strip()

# char -> (voice_description, audition_line)
# Laws: brief the RESTING state; differentiate same-demographic voices by
# pitch/tempo, not adjectives; always "clean close-mic studio recording";
# age-neutral wording where age+pitch could trip the filter; natural lines,
# no scripted ellipses.
DESIGNS = {
    "marion": (
        "A woman around fifty, American. Low, dry, level voice, measured "
        "tempo, the quiet authority of a career intelligence officer "
        "delivering a briefing. Plain and unsentimental. Clean close-mic "
        "studio recording.",
        "There is no time for you to acclimatise to this, so I'll say it "
        "plainly. There are things in this building that eat memories, and "
        "one of them is standing behind you right now. Don't turn around."),
    "adam": (
        "A British man of fifty from the English Midlands, educated, close "
        "to received pronunciation. Warm light baritone, precise diction, "
        "gentle understated wit. Relaxed. Clean close-mic studio recording.",
        "I broke into my own house this evening, because my wife of "
        "seventeen years forgot that I exist. I would very much like "
        "somebody to tell me that this is the strangest thing that happened "
        "here today."),
    "kim": (
        "A young man from New York with a light quick tenor, noticeably "
        "faster than his colleagues, articulate and precise. Earnest and "
        "ordinary. Clean close-mic studio recording.",
        "Okay. New rule. If I find a note to myself in my own handwriting, "
        "and I don't remember writing it, I follow the instructions in the "
        "note. That's the whole system. That's how we stay alive down here."),
    "hughes": (
        "A man with a boyish, reedy, energetic voice, quick tempo, American, "
        "the cadence of a brilliant engineer thinking out loud. Blunt and "
        "matter-of-fact. Clean close-mic studio recording.",
        "The containment procedure is simple. We build a mind so big that "
        "the idea can't fit inside it, and then we let the idea try. I "
        "didn't say it was safe. I said it was simple. Those are different "
        "words."),
    "o5_8": (
        "A man with a smooth, unhurried, resonant mid-baritone, neutral "
        "American accent, perfectly controlled executive polish, measured "
        "and level. Clean close-mic studio recording.",
        "I have been briefed on this eleven times. I know, because there "
        "are eleven signatures on this page, and every one of them is mine. "
        "Sit down, chief. Convince me for the twelfth time."),
    "gauss": (
        "An American man with a gravelly, compact, low rough baritone, "
        "unhurried plainspoken delivery of a career soldier. Clean "
        "close-mic studio recording.",
        "Speaking from field experience, anything can happen twice. So we "
        "drill it until your hands know it without you. When the day comes, "
        "you won't remember why. Your hands will."),
    "moreno": (
        "A young woman with a bright alto, rapid tempo, the run-on cadence "
        "of a brilliant graduate student who thinks faster than she talks. "
        "Clean close-mic studio recording.",
        "So the reception is cold, and the sign on my door is wrong, and "
        "nobody at this site was expecting me. Which means the paperwork "
        "was eaten. Which means, and I want to be wrong about this, the "
        "war is still on."),
    "barsin": (
        "A very large man with a deep, gentle bass-baritone, calm and kind, "
        "unhurried, neutral American accent. Clean close-mic studio "
        "recording.",
        "Nobody joins a cult on their worst day because they're stupid. "
        "They join because somebody finally opened a door. I knock on doors "
        "for a living, son. Let's just talk for a while."),
    "hostile": (
        "A young man's thin, scraped-out voice, American, flat contempt, "
        "slack careless articulation, quiet. Clean close-mic studio "
        "recording.",
        "You walked a long way to die tired, little man. Nobody is coming. "
        "Nobody remembers your name. You should sit down in the dirt and "
        "give me the last thing you're carrying."),
    "ulrich": (
        "A woman around forty, American, crisp, quick, clipped operational "
        "delivery like a mission controller, warm underneath. Clean "
        "close-mic studio recording.",
        "Listen carefully, because this phone line is the only thing "
        "keeping you alive. Do not go back inside the school. Walk north, "
        "count your fingers every hundred paces, and do not trust the sun."),
    "marness": (
        "A commanding deep American voice, rolling and nostalgic, the "
        "timbre of an old general telling war stories, measured tempo. "
        "Clean close-mic studio recording.",
        "We founded the Division with nine people, and a rule. Write "
        "everything down, because tomorrow morning you will not remember "
        "why you were afraid. God, I have missed shop talk."),
    "grey": (
        "A man's bland corporate executive voice, American, pleasant and "
        "salesman-smooth, even tempo, nothing behind it. Clean close-mic "
        "studio recording.",
        "Hell of a first day. You seem like exactly the sort of person "
        "this place needs. Walk with me a moment, would you? This won't "
        "take long. It never takes long."),
}

# Characters cast from the library only (added after voice design was
# dropped) — audition line, no design brief. Lines are canon dialogue,
# lightly stitched.
LIBRARY_LINES = {
    "clay": "We don't have an Antimemetics Division. And there is no S.C.P. "
            "fifty-five. S.C.P. numbers aren't assigned sequentially. There "
            "are gaps. That number hasn't been assigned. Uh, should I be "
            "taking those?",
    "li": "The construction crew have been amnesticized and dismissed. We "
          "have your cover story prepped. We're faking your death. It's "
          "time. Name somebody else. Being serious. Who in the world, other "
          "than you, stands a credible chance of solving this problem? It's "
          "just you. That's good enough for me.",
    "marness_old": "Marion. Hutchinson. Yes. Yes, I remember. Doctor Lyn "
                   "Patrick Marness, of the Foundation. Antimemetics "
                   "Division founder.",
    "sanchez": "Keep pushing her. At least once per shift. Thirty-one "
               "twenty-five is coming, and there is nothing left which can "
               "stop it. This is our sole remaining lead. I know you admire "
               "Wheeler more than anyone.",
    "lujan": "From the top of the second movement, please. Strings, watch "
             "me, not the page. Again. Their eyes need fixing.",
    "bochner": "This way, please. They went in almost an hour ago. Open "
               "your mouth, please. Any psychic intrusions? How many digits "
               "do you have? Tilt your head back and look at the ceiling, "
               "please. Eyes wide open.",
}
LINES = {**{c: d[1] for c, d in DESIGNS.items()}, **LIBRARY_LINES}


def design(char: str, desc: str, line: str, registry: dict) -> str:
    done = [OUT / f"{char}_{i}.mp3" for i in (1, 2, 3)]
    if all(p.exists() for p in done) and char in registry:
        return f"skip {char}"
    req = urllib.request.Request(
        "https://api.elevenlabs.io/v1/text-to-voice/create-previews",
        data=json.dumps({"voice_description": desc, "text": line}).encode(),
        headers={"xi-api-key": KEY, "Content-Type": "application/json"})
    err = ""
    for attempt in (1, 2, 3):
        try:
            with urllib.request.urlopen(req, timeout=180) as r:
                previews = json.load(r)["previews"]
            registry[char] = []
            for i, p in enumerate(previews[:3], 1):
                (OUT / f"{char}_{i}.mp3").write_bytes(
                    base64.b64decode(p["audio_base_64"]))
                registry[char].append(p["generated_voice_id"])
            return f"OK   {char} ({len(previews)} previews)"
        except Exception as e:
            err = str(e)[:200]
            time.sleep(3 * attempt)
    return f"FAIL {char}: {err}"


def main():
    OUT.mkdir(exist_ok=True)
    reg_path = OUT / "voice_previews.json"
    registry = json.loads(reg_path.read_text()) if reg_path.exists() else {}
    # serial: voice design jobs are heavy and the API rate-limits bursts
    for char, (desc, line) in DESIGNS.items():
        print(design(char, desc, line, registry), flush=True)
        reg_path.write_text(json.dumps(registry, indent=1))
    print(f"registry: {len(registry)}/{len(DESIGNS)} characters")


if __name__ == "__main__":
    main()
