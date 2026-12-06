#!/usr/bin/env python3
"""A shareable prompt pack for a chapter's current cut: every shot's clip prompt, start image and original take, so anyone can run
another video model on the same inputs.

    python3 prompt_pack.py sub_055 sub_weneedtotalk        -> share/prompt_pack/<sub>/{prompts.json, index.html, start/, refs/, takes/}

Reads the built review page (<sub>/outputs/page/index.html) for the shot list and the still lineage, and each take's generation record
(<clip>.prompt.txt or <clip>.json) for the clip prompt. A processed take (d02_dehum.mp4) uses the record of the take it came from (d02)."""
import html
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "share" / "prompt_pack"
IMG_KEYS = ("--start-image", "--image", "--image-references", "--end-image")


def record(path):
    """(record file, model, prompt, {flag: value}, [(kind, image)]) of a generated file, or None."""
    sc, js = path.with_suffix(".prompt.txt"), path.with_suffix(".json")
    if sc.exists():
        lines = sc.read_text().strip().split("\n")
        model = lines[0][6:].strip() if lines[0].lower().startswith("model:") else "?"
        body = "\n".join(lines[1:] if model != "?" else lines)
        prompt, _, rest = body.partition("\ninputs:")
        ins = []
        m = re.search(r"(\{.*\})", rest, re.S)
        if m:
            try:
                d = json.loads(m.group(1))
                ins = [(k, v) for k in IMG_KEYS for v in d.get(k, []) or []]
            except Exception:
                pass
        return sc, model, prompt.strip(), {}, ins
    if js.exists():
        try:
            cmd = json.loads(js.read_text()).get("cmd") or []
        except Exception:
            return None
        if "--prompt" not in cmd:
            return None
        flags, ins = {}, []
        for i, x in enumerate(cmd[:-1]):
            if x in IMG_KEYS:
                ins.append((x, cmd[i + 1]))
            elif x.startswith("--") and x != "--prompt":
                flags[x.strip("-")] = Path(cmd[i + 1]).name if cmd[i + 1].startswith("/") else cmd[i + 1]   # file inputs by name only
        return js, (cmd[3] if len(cmd) > 3 else "?"), cmd[cmd.index("--prompt") + 1].strip(), flags, ins
    return None


def find_record(src):
    """the take's own record, else the record of the take it was processed from (longest name that prefixes it)."""
    r = record(src)
    if r:
        return r, None
    stem = src.stem
    while "_" in stem:
        stem = stem.rsplit("_", 1)[0]
        r = record(src.with_name(stem + src.suffix))
        if r:
            return r, stem
    return None, None


def resolve(sub, p):
    p = Path(p)
    if "/antimemetics/" in str(p) and not p.exists():       # recorded on another machine
        p = ROOT / str(p).split("/antimemetics/", 1)[1]
    if not p.is_absolute():
        p = next((b / p for b in (ROOT, ROOT.parent, ROOT / sub) if (b / p).exists()), ROOT / p)
    if p.exists():
        return p
    m = re.match(rf"{sub}_(\w+)_start_\d+\.jpg$", p.name)   # a deleted downscaled copy of a storyboard frame
    if m:
        for c in [ROOT / sub / d / f"{m.group(1)}.png" for d in ("frames", "frames_from_clip")] + sorted(ROOT.glob(f"ep*/frames/*{m.group(1)}.png")):
            if c.exists():
                return c
    return None


def to_jpg(src, dst, width=1280):
    if not dst.exists():
        subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", str(src), "-vf", f"scale='min({width},iw)':-2", "-q:v", "3",
                        str(dst)], check=True)


def to_take(src, dst, ss, t):
    if dst.exists():
        return
    cut = (["-ss", str(ss)] if ss else []) + (["-t", str(t)] if t else [])
    subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", *cut, "-i", str(src), "-vf", "scale=-2:720", "-c:v", "libx264", "-crf", "24",
                    "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", str(dst)],
                   check=True)


def pack(sub):
    page = ROOT / sub / "outputs" / "page"
    h = (page / "index.html").read_text()
    data, _ = json.JSONDecoder().raw_decode(h[h.index("const DATA = ") + 13:])
    label = data["label"]
    cf = ROOT / sub / f"clips_{label}.json"
    clips = json.loads((cf if cf.exists() else ROOT / sub / "clips.json").read_text())
    out = OUT / sub
    for d in ("start", "refs", "takes"):
        (out / d).mkdir(parents=True, exist_ok=True)
    title = re.search(r'EP_NO, EP_TITLE, CHAPTERS = "(\d+)", "([^"]+)"', (ROOT / sub / "spec.py").read_text())
    shots = []
    for n, s in enumerate(data["shots"], 1):
        c = clips.get(s["id"]) or {}
        if not c.get("src"):
            continue                                            # title cards and held stills
        src = ROOT.parent / c["src"] if c["src"].startswith("antimemetics/") else ROOT / c["src"]
        lines = [[w, t] for w, t, k in (eval(s["l"]) if isinstance(s["l"], str) else s["l"]) if k != "clip"]
        shot = dict(n=n, id=s["id"], seconds_in_cut=round(s["d"], 2), lines=lines, take=None, clip=None, start_frame=[])
        if src.exists():
            to_take(src, out / "takes" / f"{s['id']}.mp4", None, None)
            shot["take"] = f"takes/{s['id']}.mp4"
            shot["used_from_take"] = dict(start=c.get("ss", 0), seconds=c.get("t"))
        rec, base = find_record(src)
        if rec:
            _, model, prompt, flags, ins = rec
            images = []
            for k, v in ins:
                f = resolve(sub, v)
                name = None
                if f:
                    name = f"start/{s['id']}_{len(images)}.jpg"
                    to_jpg(f, out / name)
                images.append(dict(role=k.strip("-"), file=name, original_name=Path(v).name))
            shot["clip"] = dict(model=model, prompt=prompt, settings=flags, images=images,
                                note=f"the take in the cut is a processed copy of {base}; this is {base}'s record" if base else None)
        for st in (data.get("lineage") or {}).get(s["id"], []):   # how the start frame was made (the image model's prompts)
            if st["kind"] != "still":
                continue
            step = dict(model=st["model"], prompt=st["prompt"], result=None, inputs=[])
            for key, thumb in [("result", st.get("out"))] + [(i, x.get("src")) for i, x in enumerate(st.get("ins") or [])]:
                name = None
                if thumb and (page / thumb).exists():
                    name = f"refs/{Path(thumb).name}"
                    if not (out / name).exists():
                        (out / name).write_bytes((page / thumb).read_bytes())
                if key == "result":
                    step["result"] = name
                else:
                    x = st["ins"][key]
                    step["inputs"].append(dict(role=x.get("k"), file=name, original_name=x.get("name")))
            shot["start_frame"].append(step)
        shots.append(shot)
    meta = dict(film="There Is No Antimemetics Division", episode=title.group(1) if title else "", title=title.group(2) if title else sub,
                cut=label, license="CC BY-SA 3.0 (adaptation of the book by qntm)", shots=shots)
    (out / "prompts.json").write_text(json.dumps(meta, indent=1, ensure_ascii=False))
    write_html(out, meta)
    have = sum(1 for x in shots if x["clip"])
    print(f"{sub} {label}: {len(shots)} clip shots, {have} with a clip prompt, {len(shots) - have} without -> {out}")
    return meta


CSS = """body{font:15px/1.5 -apple-system,Helvetica,Arial,sans-serif;margin:0 auto;max-width:1100px;padding:24px;background:#111;color:#ddd}
h1{font-size:24px}h2{font-size:17px;margin:0 0 8px}a{color:#8bf}.shot{border-top:1px solid #333;padding:22px 0}
.row{display:flex;gap:14px;flex-wrap:wrap;align-items:flex-start}video,img{max-width:100%;border-radius:4px;background:#000}
.row video{width:520px}.row img.start{width:520px}.cap{font-size:12px;color:#999;margin:2px 0 8px}
pre{white-space:pre-wrap;background:#1c1c1c;padding:12px;border-radius:4px;font:13px/1.45 ui-monospace,Menlo,monospace;color:#e6e6e6}
.meta{color:#aaa;font-size:13px}.line{color:#cdb}details{margin:8px 0}summary{cursor:pointer;color:#8bf}.refs img{width:220px}
.none{color:#c96}"""


def write_html(out, meta):
    e = html.escape
    b = [f"<!doctype html><meta charset=utf-8><title>{e(meta['title'])}: prompts</title><style>{CSS}</style>",
         f"<h1>{e(meta['film'])} · Episode {e(meta['episode'])}: {e(meta['title'])}</h1>",
         f"<p class=meta>Cut {e(meta['cut'])}. Every video clip in the cut, in order: the prompt and start image that made it, and the "
         f"take that came back. To test another model, give it the same start image and prompt. Machine-readable copy: "
         f"<a href=prompts.json>prompts.json</a>. {e(meta['license'])}.</p>"]
    for s in meta["shots"]:
        b.append(f"<div class=shot id={e(s['id'])}><h2>{s['n']}. {e(s['id'])} <span class=meta>· {s['seconds_in_cut']}s in the cut</span></h2>")
        for w, t in s["lines"]:
            b.append(f"<div class=line><b>{e(w)}</b> {e(t)}</div>")
        b.append("<div class=row>")
        c = s["clip"]
        for im in (c or {}).get("images", []):
            if im["file"]:
                b.append(f"<div><img class=start src='{e(im['file'])}' loading=lazy><div class=cap>{e(im['role'])} · {e(im['original_name'])}</div></div>")
        if s["take"]:
            b.append(f"<div><video src='{e(s['take'])}' controls preload=none></video><div class=cap>original take</div></div>")
        b.append("</div>")
        if c:
            st = " · ".join(f"{k} {v}" for k, v in c["settings"].items())
            b.append(f"<div class=meta>Clip model: <b>{e(c['model'])}</b>{' · ' + e(st) if st else ''}</div>")
            if c["note"]:
                b.append(f"<div class=meta>{e(c['note'])}</div>")
            b.append(f"<pre>{e(c['prompt'])}</pre>")
        else:
            b.append("<div class=none>No clip prompt was saved for this take.</div>")
        if s["start_frame"]:
            b.append(f"<details><summary>how the start frame was made · {len(s['start_frame'])} step(s)</summary>")
            for st in s["start_frame"]:
                b.append(f"<div class=meta>Image model: <b>{e(st['model'] or 'none')}</b></div><div class='row refs'>")
                for i in st["inputs"]:
                    if i["file"]:
                        b.append(f"<div><img src='{e(i['file'])}' loading=lazy><div class=cap>input · {e(i['role'] or '')}</div></div>")
                if st["result"]:
                    b.append(f"<div><img src='{e(st['result'])}' loading=lazy><div class=cap>result</div></div>")
                b.append(f"</div><pre>{e(st['prompt'])}</pre>")
            b.append("</details>")
        b.append("</div>")
    (out / "index.html").write_text("\n".join(b))


README = """# There Is No Antimemetics Division: prompt pack

The prompts behind the video clips of these episodes, for trying the same shots on another video model.

Each episode folder holds:

- `index.html`: open it in a browser. Every clip in the cut, in order, with its start image, prompt and the original take.
- `prompts.json`: the same, machine-readable. Per shot: `clip.model`, `clip.prompt`, `clip.settings` (duration, aspect ratio),
  `clip.images` (the start image), `lines` (the dialogue), `take` (the original clip) and `start_frame` (the image-model prompts
  and inputs that made the start image).
- `start/`: start images, 1280 px wide. `takes/`: the original takes at 720p. `refs/`: small pictures of the start frames' inputs.

To test a model: give it `start/<shot>_0.jpg` as the first frame and `clip.prompt` as the prompt, at `clip.settings.duration` seconds.
Shots marked as having no saved clip prompt come with the take and the start-frame steps only.

Episodes:
{episodes}

An adaptation of "There Is No Antimemetics Division" by qntm (Sam Hughes), from the SCP Foundation Wiki.
Released under Creative Commons Attribution-ShareAlike 3.0 Unported: https://creativecommons.org/licenses/by-sa/3.0/
"""

if __name__ == "__main__":
    metas = [(sub, pack(sub)) for sub in sys.argv[1:]]
    eps = "\n".join(f"- `{sub}/`: Episode {m['episode']}, {m['title']} ({len(m['shots'])} clips, "
                    f"{sum(1 for x in m['shots'] if x['clip'])} with a clip prompt)" for sub, m in metas)
    (OUT / "README.md").write_text(README.format(episodes=eps))
