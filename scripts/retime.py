"""Moves every timed event of the beats onto the recorded narration.

    python3 scripts/retime.py <timing.json>

data/*.json keeps the original times. This writes data/timed/*.json, which is what gets rendered.
PLAN pairs an original second with the moment it should land: a number (seconds into the beat) or
"n:words", the point in sentence n where those words begin. Times between two pairs are spread evenly.
Word times are estimated from the letters before the word, so expect an error of a few tenths.
"""
import json
import re
import sys
from pathlib import Path

FPS = 30
MAIN = {
    1: [(1.3, 2.0), (3.34, 3.3), (3.5, "3:Five")],
    2: [(.8, "1:Madagascar"), (3.4, "2:Rapa"), (7.2, "3:Sail"), (12.4, "3:globe"), (16.5, "5:both")],
    3: [(1.6, "2:Its"), (2.0, "2:eastern"), (3.2, "2:more than five"), (3.8, "2:islands"), (4.6, "2:scattered"), (7.4, "2:North")],
    4: [(.4, "1:canoe"), (2.6, "1:nothing"), (5.4, "2:accurate"), (7.4, "2:impossible"), (11.0, "3:Pacific")],
    5: [(.8, .8), (2.6, 2.7), (3.9, 4.0), (4.1, "2:Taiwan"), (7.4, "3:family")],
    6: [(2.0, "2:four"), (3.3, 4.6), (5.8, 6.5), (6.2, "3:pointed"), (7.0, "3:Taiwan")],
    7: [(1.2, 2.5), (1.4, "2:Pottery"), (2.0, 3.0), (3.0, "2:stone"), (3.8, 4.6), (8.6, 8.5)],
    8: [(1.6, 1.6), (5.0, 6.1), (5.4, 6.2), (9.2, "3:close"), (11.1, "3:Taiwan"), (12.4, "3:Kankanaey"), (14.0, "3:Philippines")],
    9: [(.6, .7), (2.2, "2:Many"), (5.4, "3:Some"), (6.0, "3:large"), (6.9, 8.2), (8.0, "4:Others"), (8.6, "4:small"), (9.4, "4:language"), (11.8, "4:took")],
    10: [(1.0, "1:never"), (3.0, "2:The"), (6.4, "2:sailing"), (8.8, "3:follow")],
    11: [(4.6, 4.6), (4.9, "3:outrigger"), (7.4, "4:Or"), (8.2, "4:two"), (9.0, 8.5), (9.4, "4:deck"), (10.2, "5:double"), (10.6, "5:with room"), (12.0, "5:food"), (12.7, "5:animals"), (13.4, "5:seedlings")],
    14: [(.4, .4), (2.4, 2.9), (2.6, 3.05), (2.8, 3.15), (3.0, 3.25), (6.6, 6.6), (6.7, 6.7), (6.9, "3:In"), (10.0, 9.1), (10.4, "4:Clouds"), (11.6, "4:before")],
    15: [(1.8, "2:Taro"), (2.4, "3:Yams"), (3.0, "4:Bananas"), (3.4, 5.1), (3.9, "5:Pigs"), (4.4, "5:dogs"), (4.9, "5:chickens"), (5.2, 7.2), (6.2, "6:Young"), (7.2, "6:hung")],
    16: [(4.0, "3:nineteen"), (5.4, "3:sailed"), (10.0, 12.2), (10.2, 12.3), (10.4, "4:Mau")],
    17: [(.9, .9), (1.2, "1:four"), (2.6, "1:eight"), (6.9, 7.2), (7.0, "3:One")],
    18: [(1.2, "1:first"), (1.6, "1:fresh"), (4.0, "2:dried"), (5.0, "2:fermented"), (8.0, 9.4), (8.2, "4:Rain"), (8.8, "4:off"), (12.4, 12.5), (13.0, "5:fishing")],
    19: [(1.4, "1:waiting")],
    20: [(.4, .8), (2.4, "2:Madagascar"), (2.6, 3.4), (5.0, "3:Southern"), (5.4, 6.1), (6.4, "3:more"), (8.6, "4:that"), (11.0, "4:closest")],
    21: [(.4, .4), (3.2, "2:language"), (4.8, 6.0), (5.0, "2:Ma"), (7.6, "3:DNA"), (9.2, 10.0), (9.4, "3:Banjar"), (11.6, "3:mostly")],
    22: [(.8, .8), (2.4, 3.2), (13.0, "4:route")],
    23: [(1.2, 1.2), (3.6, 3.8), (6.0, "3:rice"), (6.6, "3:mung"), (7.2, "3:Comoros"), (10.1, "4:itself"), (10.6, "4:dated"), (13.6, "5:before"), (14.2, "5:debated"), (16.1, "6:Today"), (16.5, "6:people"), (18.0, "6:African")],
    24: [(1.0, 1.0), (2.6, "2:long"), (5.0, "2:canoes"), (6.8, 7.2), (7.2, 7.4), (7.4, "3:suggests"), (10.4, 10.4)],
    25: [(4.6, "2:Ancient"), (6.6, 8.2), (6.8, "2:from contact"), (7.4, "2:before")],
    26: [(4.6, "2:lima"), (6.6, "3:lima"), (8.4, "4:dimy"), (10.6, "5:rima"), (16.4, "7:five")],
    27: [(2.4, 1.9), (3.2, 3.2), (3.5, 3.5), (3.7, 3.7), (8.9, "3:use"), (9.0, "4:count"), (10.8, 10.3)],
}
# parts that follow their own times: beat, pattern on the layer or label id, pairs
OWN = [
    (8, r"light_\d", [(1.3, "2:four"), (4.3, "2:Tonga")]),
    (10, r"opp", [(6.2, "2:opposite")]),
    (22, r"o", [(8.6, "3:crew")]),
    (23, r"c0?", [(5.65, "3:Comoros"), (5.7, "3:from"), (16.1, "6:Today")]),
    (23, r"m0?|", [(10.05, "4:later"), (10.1, "4:later"), (16.1, "6:Today")]),
    (26, r"place_taiwan", [(4.6, "2:Taiwan")]), (26, r"place_malay", [(6.6, "3:Malay")]),
    (26, r"place_madagascar", [(8.4, "4:Malagasy")]), (26, r"place_rapa_nui", [(10.6, "5:Rapa")]),
]
ROUTE_16 = [(.3, .7), (.7, 1.2), (.9, 1.2), (3.7, 2.7)]      # seconds after the map appears
PAIRS = (("in", "out"), ("start", "end"))
SHORT = .6                                         # quick moves keep their length; only their start moves


def main(path):
    t = json.load(open(path))
    beats = {b["beat"]: b for b in t["beats"]}
    frame = lambda s: round(s * FPS)
    length = {n: (frame(b["scene_end"]) - frame(b["scene_start"])) / FPS for n, b in beats.items()}

    def when(n, spot):
        if not isinstance(spot, str):
            return spot
        i, words = spot.split(":")
        s = beats[n]["sentences"][int(i) - 1]
        text = s["text"]
        at = text.find(words)
        assert at >= 0, (n, spot, text)
        return s["start"] - beats[n]["scene_start"] + (s["end"] - s["start"]) * at / len(text)

    def warp(n, pairs):
        p = sorted([(0, 0)] + [(a, when(n, b)) for a, b in pairs] + [(beats[n]["draft4_seconds"], length[n])])
        for (a, b), (c, d) in zip(p, p[1:]):
            assert d >= b - .001, f"beat {n}: {c} would land before {a} ({d:.2f} < {b:.2f})"

        def f(x):
            if x <= 0 or x >= p[-1][0]:
                return x if x <= 0 else x - p[-1][0] + p[-1][1]
            for (a, b), (c, d) in zip(p, p[1:]):
                if a <= x <= c and c > a:
                    return b + (d - b) * (x - a) / (c - a)
        return f

    def move(o, f, n):
        """A copy of o with every time in it moved."""
        if isinstance(o, list):
            return [move(x, f, n) for x in o]
        if not isinstance(o, dict):
            return o
        name = o.get("svg", "").split("/")[-1] or o.get("id") or ""
        for b, pat, pairs in OWN:
            if b == n and name and re.fullmatch(pat, name):
                f = warp(n, pairs)
        q = {k: v if k in ("cels", "bob", "drift") else move(v, f, n) for k, v in o.items()}
        for k in o:
            if k in ("in", "out", "start", "end") or (k.endswith("_sec") and k != "duration_sec"):
                q[k] = round(f(o[k]), 3)
        for a, b in PAIRS:
            if a in o and b in o and o[b] - o[a] <= SHORT:
                q[b] = round(q[a] + o[b] - o[a], 3)
        if "duration_sec" in o:
            q["duration_sec"] = length.get(n, o["duration_sec"])
        return q

    out = Path("data/timed")
    out.mkdir(exist_ok=True)
    scenes = []
    for s in json.load(open("data/beats.json")):
        n = int(re.sub(r"\D", "", s["id"]))
        if s["id"] in ("Beat16", "Beat17"):
            continue
        if n in (12, 13):                          # one shot, worked out from the star times
            scenes.append({**s, **shot(n, when, length)})
            continue
        q = move(s, warp(n, MAIN[n]), n)
        if n == 1:                                 # nothing else happens after the count: a slow push in
            q["camera"] = {"in": 3.6, "out": length[1] + 2, "scale": 1.06, "focus": [970, 640]}
        scenes.append(q)
    json.dump(scenes, open(out / "beats.json", "w"), ensure_ascii=False, indent=1)
    for p in sorted(Path("data").glob("beat*.json")):
        if p.name == "beats.json":
            continue
        n = int(re.search(r"\d+", p.name)[0])
        d = json.load(open(p))
        if n == 16:
            pts = [(0, 0)] + ROUTE_16
            f = lambda x: next((b + (e - b) * (x - a) / (c - a) for (a, b), (c, e) in zip(pts, pts[1:]) if a <= x <= c and c > a), x)
            q = move(d, f, 0)
        else:
            q = move(d, warp(n, MAIN[n]), n)
        json.dump(q, open(out / p.name, "w"), ensure_ascii=False, indent=1)
    json.dump({"fps": FPS, "frames": {n: frame(b["scene_end"]) - frame(b["scene_start"]) for n, b in beats.items()}}, open(out / "frames.json", "w"), indent=1)
    print(sum(frame(b["scene_end"]) - frame(b["scene_start"]) for b in beats.values()), "frames")


def shot(n, when, length):
    """Beats 12 and 13: one continuous view of the canoe, first under stars, then under cloud."""
    import math
    B, LEAN, V, T = "beats/beat12/", math.tan(math.radians(15)), 29, length[12]
    rise = [when(12, "3:rises"), when(12, "4:navigator"), when(12, "4:island"), when(12, "5:the next")]
    w, lag = 2 * math.pi / 6.4, 2 * math.pi * 130 / 960
    r = lambda x: round(x, 3)
    spot = lambda t0, t: (-6 + (V * (t - t0) + 24) * LEAN, 24 - V * (t - t0))      # starts just under the horizon
    slide = lambda t0, a, b: {"from": [round(v, 1) for v in spot(t0, a)], "to": [round(v, 1) for v in spot(t0, b)]}
    bob = lambda t0: {"dy": 26, "rot": 2.5, "period": 6.4, "phase": round((math.pi / 2 + lag + w * t0) % (2 * math.pi), 4), "rotPhase": round((lag + w * t0) % (2 * math.pi), 4), "origin": [830, 740]}
    sea = lambda t0: {"pad": 960, "drift": {"perSec": 150, "every": 960, "from": r(t0 * 150 % 960)}}
    path = {"id": "path", "text": "Star path", "x": 1210, "y": 150, "w": 270, "h": 76, "focal": True}
    if n == 12:
        L = [{"svg": B + "sky"}, {"svg": B + "track", "in": r(when(12, "6:Together"))}]
        for i, t0 in enumerate(rise):
            s = {"slide": {**slide(t0, t0, T), "start": r(t0), "end": r(T)}}
            if i < 3:
                L.append({"svg": B + "star", "in": r(rise[i + 1] + .45), **s})
                s["out"] = r(rise[i + 1] + .6)
            L.append({"svg": B + "star_lit", "in": r(t0), **s})
        L += [{"svg": B + "island"}, {"svg": B + "sea", **sea(0)}, {"svg": B + "canoe", "pad": 160, "bob": bob(0)}]
        return {"duration_sec": T, "layers": L, "labels": [{**path, "in": r(when(12, "6:make"))}]}
    gone = 2.2
    fade = {"out": gone, "fade": .5}
    L = [{"svg": B + "sky"}, {"svg": B + "track", **fade}]
    L += [{"svg": B + ("star" if i < 3 else "star_lit"), "slide": {**slide(t0, T, T + gone), "start": 0, "end": gone}, **fade, "out": gone + i / 1000} for i, t0 in enumerate(rise)]
    L.append({"svg": B + "island", **fade})
    for side, x in (("left", -1200), ("right", 1080)):
        L.append({"svg": f"beats/beat13/clouds_{side}", "pad": 1100, "slide": {"from": [x, 0], "to": [0, 0], "start": .3, "end": 2.4, "ease": True}})
    L += [{"svg": B + "sea", **sea(T)}, {"svg": "beats/beat13/swell", "in": r(when(13, "2:ocean")), **sea(T)}, {"svg": B + "canoe", "pad": 160, "bob": bob(T)}]
    return {"duration_sec": length[13], "layers": L, "labels": [{**path, "out": .4},
            {"id": "swell", "text": "Steady swell", "x": 1340, "y": 930, "w": 370, "h": 76, "in": r(when(13, "2:swell")), "focal": True}]}


if __name__ == "__main__":
    main(sys.argv[1])
