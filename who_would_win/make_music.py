#!/usr/bin/env python3
"""Sonilo score cues for slate v2 (register v2: continuous sincere score —
the music plays it straight, nature-doc/sports-doc, never comedic).
Skips existing; re-run = retry."""
import re
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).parent
MUS = HERE / "music"

CUES = {
    "acacia_score": (55, "Sweeping African savanna nature-documentary "
        "underscore: warm strings and woodwinds over gentle percussion, "
        "gathering tension into one urgent dramatic swell, then settling "
        "into calm, reverent resolution. Instrumental only, no vocals."),
    "gray_whales_score": (55, "Vast open-ocean nature-documentary "
        "underscore: low cello drone and slow French horn swells, awe "
        "with an undercurrent of menace, rising to a mighty crest and "
        "receding like a tide. Instrumental only, no vocals."),
    "duck_horses_score": (50, "Earnest dramatic sports-documentary "
        "orchestral underscore: driving strings, bold timpani and noble "
        "brass, the gravity of a championship final, building steadily "
        "to a decisive climax. Instrumental only, no vocals."),
    "persistence_score": (50, "Full slasher-film horror score: shrieking "
        "high violin stabs and sudden orchestral stingers over a low "
        "relentless heartbeat pulse and groaning basses, terror "
        "escalating in waves, the dread of something that will not stop "
        "coming. Purely instrumental, absolutely no vocals, no choir, "
        "no humming."),
    "gorilla_score": (50, "Epic dramatic fight-night orchestral "
        "underscore: tense driving strings, huge cinematic percussion "
        "hits and low brass, the gravity of a heavyweight title bout, "
        "building relentlessly. Instrumental only, no vocals."),
    "dash_score": (50, "Urgent television sports-broadcast theme: "
        "driving brass fanfares, pulsing synth bass and tight snare, "
        "breaking-news gravity, network olympics energy, building to a "
        "triumphant finish. Instrumental only, no vocals."),
    "polar_score": (50, "Stately arctic nature-documentary underscore: "
        "cold shimmering strings, distant French horns, patient and "
        "vast, a hint of dry wit in a plodding pizzicato passage. "
        "Instrumental only, no vocals."),
    "puppies_score": (45, "Huge heroic battle-trailer orchestral score "
        "that melts midway into warm tender lullaby strings and soft "
        "piano, epic to adorable. Instrumental only, no vocals."),
    "snail_score": (50, "Slow-burn psychological-thriller underscore: "
        "a low patient drone, sparse cold piano notes, creeping string "
        "tension that never resolves, inevitability. Purely "
        "instrumental, absolutely no vocals."),
    "walmart_muzak": (60, "Cheerful generic supermarket elevator "
        "muzak: light easy-listening with soft vibraphone, muted "
        "trumpet and brushed drums, endlessly and obliviously "
        "pleasant, smooth loop. Instrumental only, no vocals."),
    "football_score": (50, "Inspirational underdog sports-movie "
        "orchestral score: soft noble piano and strings building to "
        "soaring brass and thundering drums, Friday night lights, "
        "triumph against the odds. Instrumental only, no vocals."),
    "kangaroo_score": (45, "Tense big-fight boxing-arena underscore: "
        "taut driving strings, punchy brass stabs and tight percussion, "
        "championship-bout gravity. Instrumental only, no vocals."),
    "romans_score": (55, "Sword-and-sandal historical epic score: "
        "massive Roman brass fanfares, pounding war drums and striding "
        "low strings, imperial and grand. Purely instrumental, no "
        "vocals, no choir, no chanting."),
    "emu_score": (50, "Solemn military-history documentary underscore: "
        "muffled snare drum cadence, elegiac solo trumpet and low "
        "strings, dignified and mournful, a nation remembering a war. "
        "Instrumental only, no vocals."),
    # ---- round 4 genre cues (2026-08-28) ----
    "emu_kb_score": (70, "A lone mournful solo violin over soft parlor "
        "guitar and distant piano, slow rural American waltz, Ken Burns "
        "Civil War documentary elegy, wistful, grave and beautiful. "
        "Instrumental only, no vocals."),
    "fightnight_score": (55, "Big pay-per-view boxing broadcast theme: "
        "swaggering brass fanfares, Hammond organ stabs, driving snare "
        "and timpani, championship-night arena hype, bold and serious. "
        "Instrumental only, no vocals."),
    "deadliest_score": (50, "Aggressive basic-cable weapons-documentary "
        "score: chugging low electric guitar riffs, industrial metallic "
        "percussion hits, tense pulsing synth bass, testosterone-heavy "
        "history-channel menace. Instrumental only, no vocals."),
    # round 5: gary_football announcer-free rebuild — the score IS the
    # straight man now, wall-to-wall sincere sports drama
    "gary_score": (75, "Sincere inspirational high-school sports-movie "
        "orchestral score: quiet hopeful piano and strings opening, "
        "building steadily through soaring French horns to a swelling "
        "triumphant full-orchestra finale, completely earnest, no "
        "irony. Instrumental only, no vocals."),
}


def gen(name: str, dur: int, prompt: str) -> str:
    out = MUS / f"{name}.m4a"
    if out.exists():
        return f"skip {name}"
    r = subprocess.run(
        ["higgsfield", "generate", "create", "sonilo_music",
         "--prompt", prompt, "--duration", str(dur), "--wait",
         "--wait-timeout", "15m"],
        capture_output=True, text=True)
    urls = re.findall(r"https://\S+", r.stdout + r.stderr)
    if not urls:
        return f"FAIL {name}: {(r.stderr or r.stdout)[-200:]}"
    raw = MUS / f"{name}_raw"
    subprocess.run(["curl", "-sL", "-o", str(raw), urls[-1]], check=True)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(raw),
                    "-vn", "-c:a", "aac", "-b:a", "192k", str(out)],
                   check=True)
    raw.unlink()
    return f"OK   {name}"


if __name__ == "__main__":
    MUS.mkdir(exist_ok=True)
    with ThreadPoolExecutor(max_workers=3) as pool:
        for res in pool.map(lambda kv: gen(kv[0], *kv[1]), CUES.items()):
            print(res, flush=True)
