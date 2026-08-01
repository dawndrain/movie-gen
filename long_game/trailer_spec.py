"""The Long Game — festival trailer draft (~70s), cut for laughs and scope.
python3 ../tools/assemble.py trailer_spec.py
Shape: machine -> hubris -> trapped -> montage of eras -> boiler gag ->
"I lived a long time" -> title card. No ending spoiled."""
from pathlib import Path

ROOT = Path(__file__).parent
OUT = "outputs/previews/trailer_v20_draft.mp4"
GRAPH = "outputs/assemble_trailer_graph.txt"
SIZE = (854, 480)
FPS = 24

CUT = [
    (ROOT / "outputs/video14/t0_longgame.mp4", 0, None, False, 'omen'),
    (ROOT / "outputs/video20/a_hard5.mp4", 0, None, False, None),
    (ROOT / "outputs/video11/b1_wake5.mp4", 1.2, 5.0, False, 'silence'),
    (ROOT / "outputs/video3/b10_forty.mp4", 0, 3.5, False, 'bronze'),
    (ROOT / "outputs/video10/w3d.mp4", 0, 4.86, False, None),
    (ROOT / "outputs/video8/b21_party3.mp4", 0, None, False, None),
    (ROOT / "outputs/video7/r2_aq3.mp4", 0, 4.0, False, None),
    (ROOT / "outputs/video3/e3_flood.mp4", 0, None, False, 'ren_b'),
    (ROOT / "outputs/video4/n6_boiler.mp4", 0, None, False, 'boiler'),
    (ROOT / "outputs/video12/q2_shift1.mp4", 0, None, False, 'silence'),
    (ROOT / "outputs/credits_13s.mp4", 1.5, 3.5, False, 'end'),
]

MUS_DIR = "music"
MUSIC = {
    "omen": {"file": "mus_omen.m4a", "vol": 0.35, "fade_in": "span"},
    "bronze": {"file": "mus_bronze.m4a", "vol": 0.09},
    "ren_b": {"file": "mus_ren.m4a", "vol": 0.12},
    "boiler": {"file": "mus_boiler.m4a", "vol": 0.2},
    "end": {"file": "mus_end.m4a", "vol": 0.12},
}
SPAN_MERGES = []
AMB_DIR = "ambience"
AMBIENCE = []
GRADE = {}
AFADE = {}
FREEZE = {}
