"""Moves the tooth-blackening scenes to the recorded narration.

    python3 illustration/beat_teeth_anim.py <timing.json> [scene numbers]

Writes the drawings to frames/teeth/anim/ and the timed scenes to data/teeth_beats.json. All times below are
local seconds; w(n, "words") is the moment those words start in sentence n, estimated from the letters before them.
"""
import json
import math
import os
import sys
from multiprocessing import Pool

from shapely import affinity
from shapely.geometry import LineString
from shapely.ops import unary_union

import beat_teeth as A
import beat_teeth_more as B
from smiles import BLACK, LIP, WHITE, bowl, bust, head, mouth, seated, standing
from svgkit import (DETAIL, H, INDIGO, INDIGO_L, INK, INK_L, OCHRE, OCHRE_L, OUTLINE, PAPER, RED, ROOT, SHELL, W, Part, blob,
                    compile_scene, curve, ellipse, limb, line, place, poly, rect)
from svgkit import HEAD, LINE_G

FPS = 30
free = B.free
LABELS = {s["id"]: {x["id"]: x for x in s["labels"]} for s in json.load(open(os.path.join(ROOT, "data/teeth_scenes.json"), encoding="utf-8"))}


def write(name, parts, pad=0, home="teeth/anim"):
    for p in parts:
        if not p.fill and p.stroke and p.shape.area > 1:
            p.fill = PAPER
    layers, _ = compile_scene(parts, 1.0)
    path = os.path.join(ROOT, "frames", home, name)
    top = HEAD if not pad else HEAD.replace(f'viewBox="0 0 {W} {H}" width="{W}" height="{H}"', f'viewBox="{-pad} {-pad} {W + 2 * pad} {H + 2 * pad}" width="{W + 2 * pad}" height="{H + 2 * pad}"')
    with open(path + "_fill.svg", "w", encoding="utf-8") as f:
        f.write(f'{top}<g>{"".join(x for _, x, _ in layers)}</g></svg>')
    with open(path + "_line.svg", "w", encoding="utf-8") as f:
        f.write(f'{top}<style>path{{vector-effect:non-scaling-stroke}}</style>{LINE_G}{"".join(x for _, _, x in layers)}</g></svg>')


class Beat:
    home, stem, key, known = "teeth/anim", "Anim", "Teeth", LABELS  # another video overrides these

    def __init__(self, data):
        self.n, self.start = data["beat"], data["scene_start"]
        self.len = data["scene_end"] - data["scene_start"]
        self.s = [(x["text"], x["start"] - self.start, x["end"] - self.start) for x in data["sentences"]]
        self.layers, self.labels, self.cam, self.events, self.cuts = [], [], [], [], []

    def w(self, n, words, after=False):
        text, a, b = self.s[n - 1]
        i = text.index(words) + (len(words) if after else 0)
        return round(a + (b - a) * i / len(text), 2)

    def a(self, n):
        return round(self.s[n - 1][1], 2)

    def z(self, n):
        return round(self.s[n - 1][2], 2)

    def still(self, name, parts, pad=0, **kw):
        stem = f"b{self.n:02d}_{name}"
        write(stem, parts, pad, self.home)
        self.layers.append({"svg": f"{self.home}/{stem}", **({"pad": pad} if pad else {}), **kw})

    def cels(self, name, state, draw, t0=0.0, t1=None, pad=0, **kw):
        """Ten drawings a second of whatever state(t) says, each different state drawn once."""
        end = self.len if t1 is None else t1
        seen, order = {}, []
        for i in range(int((end - t0) * 10) + 2):
            s = state(round(t0 + i / 10, 2))
            if s not in seen:
                seen[s] = f"b{self.n:02d}_{name}_{len(seen)}"
                write(seen[s], draw(s), pad, self.home)
            order.append(f"{self.home}/{seen[s]}")
        lay = {"svg": f"{self.home}/b{self.n:02d}_{name}", "cels": {"order": order, "start": round(t0, 2)}, **({"pad": pad} if pad else {}), **kw}
        if t0 > 0:
            lay["in"] = round(t0, 2)
        if t1 is not None:
            lay["out"] = round(t1, 2)
        self.layers.append(lay)

    def label(self, key, t=None, out=None, **kw):
        x = dict(self.known[f"{self.key}{self.n:02d}"][key]) if key in self.known.get(f"{self.key}{self.n:02d}", {}) else {"id": key}
        x.update(kw)
        if t is not None:
            x["in"] = round(t, 2)
        if out is not None:
            x["out"] = round(out, 2)
        self.labels.append(x)

    def ev(self, what, *times):
        """Note when something moves, for whoever places the sounds."""
        self.events += [(round(self.start + t, 2), self.n, what) for t in times]

    def push(self, scale, focus, t0=0.0, t1=None, frm=1.0, at=0.0):
        self.cam.append({"at": round(at, 2), "in": round(t0, 2), "out": round(self.len if t1 is None else t1, 2), "from": frm, "scale": scale, "focus": list(focus)})

    def cut(self, t):
        """A cut: on a whole frame, old things leave and new ones arrive at once. Returns the time to use."""
        t = round(round((self.start + t) * FPS) / FPS - round(self.start * FPS) / FPS, 4)
        self.cuts.append(t)
        return t

    def data(self):
        near = lambda q: q is not None and any(abs(q - t) < .02 for t in self.cuts)
        for x in self.layers + self.labels:
            for key, flag in (("in", "hardIn"), ("out", "hardOut")):
                if near(x.get(key)):
                    x[key] = min(self.cuts, key=lambda t: abs(t - x[key]))
                    x[flag] = True
        for c in self.cam:
            if near(c["at"]):
                c["at"] = min(self.cuts, key=lambda t: abs(t - c["at"]))
        frames = round((self.start + self.len) * FPS) - round(self.start * FPS)
        return {"id": f"{self.stem}{self.n:02d}", "duration_sec": frames / FPS, "layers": self.layers, "labels": self.labels, **({"camera": self.cam} if self.cam else {})}


# ---------- helpers ----------

def pick(parts, *names):
    return [p for p in parts if p.id.startswith(names)]


def drop(parts, *names):
    return [p for p in parts if not p.id.startswith(names)]


def blink(t, seed=0.0, every=3.7):
    return (t + seed) % every < .15


def grin(t, t0):
    """A smile opening in four drawings."""
    k = int((t - t0) * 10 + 1e-6)
    return 0 if t < t0 else (.35, .75, 1.06, 1.0)[min(k, 3)]


def shrink(t, t0):
    """A smile closing."""
    return 1 if t < t0 else (.7, .35, 0)[min(int((t - t0) * 10 + 1e-6), 2)]


def face(teeth, gape, eye="open", look=0, tilt=0, x=0, y=0, k=1.0, prefix="", **kw):
    """A head on its own; its neck and shoulders are a still layer behind it."""
    ps = head(list(teeth), eye=eye, look=look, gape=gape, **kw) if gape else head(None, eye=eye, look=look, **kw)
    if tilt:
        ps = [p.moved(lambda g: affinity.rotate(g, tilt, origin=(0, 220))) for p in ps]
    return place(ps, x, y, k, prefix=prefix)


def sparkle(x, y, r, pid="sparkle"):
    star = poly([(x + (r if i % 2 == 0 else r * .26) * math.cos(math.pi * i / 4), y + (r if i % 2 == 0 else r * .26) * math.sin(math.pi * i / 4)) for i in range(8)])
    return Part(pid, star, fill=SHELL, stroke=DETAIL)


def glint(b, name, spots, t, r=40):
    """A quick twinkle at each spot in turn."""
    for i, (x, y) in enumerate(spots):
        b.cels(f"{name}{i}", lambda q, t=t, i=i: (.45, .8, 1, .8, .45)[min(4, max(0, int((q - t - .22 * i) * 10 + 1e-6)))], lambda s, x=x, y=y: [sparkle(x, y, r * s)], t + .22 * i, t + .22 * i + .5)


def flick(parts, v):
    """Flames: the same shapes, each a little taller or shorter."""
    out = []
    for i, p in enumerate(parts):
        fy, lean = ((1, 0), (1.08, 3), (.93, -3), (1.03, -2))[(v + i) % 4]
        x0, _, x1, y1 = p.shape.bounds
        out.append(p.moved(lambda g: affinity.skew(affinity.scale(g, 1, fy, origin=(0, y1)), lean, 0, origin=((x0 + x1) / 2, y1))))
    return out


def turn(t, rate=5):
    return int(t * rate + 1e-6)


def pop(t, t0):
    """Small overshoot as something lands."""
    return (.7, 1.08, 1.0)[min(2, max(0, int((t - t0) * 10 + 1e-6)))]


def scaled(parts, k, origin):
    return [p.moved(lambda g: affinity.scale(g, k, k, origin=origin)) for p in parts]


def moved(parts, dx, dy):
    return [p.moved(lambda g: affinity.translate(g, dx, dy)) for p in parts]


def glass(x, y, r=176):
    """A reading glass."""
    return [Part("handle", limb([(x + r * .74, y + r * .74), (x + r * 1.5, y + r * 1.5)], 42, 50), fill=OCHRE, stroke=OUTLINE), Part("ring", ellipse(x, y, r, r).difference(ellipse(x, y, r - 26, r - 26)), fill=INDIGO, stroke=OUTLINE)]


def question(b, t, out=None, x=905, y=100, key="q"):
    b.label(key, t, out, text="?", x=x, y=y, w=110, h=130, focal=True, size=96)


# ---------- the scenes ----------

def b01(b):
    for x, side in ((500, "l"), (1420, "r")):
        b.still(f"bust_{side}", place(bust(), x, 510, 1.62))
    q = b.a(4)
    b.cels("left", lambda t: (grin(t, b.a(2)), "shut" if blink(t, 2.6) else "open", 12 if t > q + .9 else 0, 3 if t > q else 0), lambda s: face(WHITE, *s, 500, 510, 1.62))
    b.cels("right", lambda t: (grin(t, b.a(3)), "shut" if blink(t, .3) else "open", -12 if t > q + .9 else 0, -3 if t > q else 0), lambda s: face(BLACK, *s, 1420, 510, 1.62))
    b.push(1.05, (960, 560))
    b.ev("white smile opens", b.a(2))
    b.ev("black smile opens", b.a(3))


def b02(b):
    cut = b.cut(b.a(3) - .3)
    b.still("bust", place(bust(), 960, 210, 2.75), out=cut)
    b.cels("big", lambda t: (1, "shut" if blink(t, 1.2) else "open"), lambda s: face(BLACK, *s, x=960, y=210, k=2.75), 0, cut)
    glint(b, "gl", [(830, 560), (1020, 590), (1130, 560)], b.w(2, "deliberate"), 46)
    for x, side in ((500, "l"), (1420, "r")):
        b.still(f"bust_{side}", place(bust(), x, 510, 1.62), **{"in": cut if side == "l" else b.w(3, "white ones") - .5})
    g, v = b.a(4), b.a(5)
    b.cels("black", lambda t: (1, "smile" if g + .3 < t < v else "shut" if blink(t, 2.2) else "open", 12 if t > v else 0, 3 if g < t < v else 0), lambda s: face(BLACK, *s, 500, 510, 1.62), cut)
    w = b.w(3, "white ones") - .5
    b.cels("white", lambda t: (grin(t, w + .3), "shut" if blink(t, .6) else "open", -12 if g < t < v else 0, -3 if t > v + .3 else 0), lambda s: face(WHITE, *s, 1420, 510, 1.62), w)
    glint(b, "gk", [(460, 740), (560, 735)], g + .5, 34)
    glint(b, "gw", [(1380, 740), (1480, 735)], v + 1.2, 34)
    b.label("when", b.w(1, "around"), cut)
    b.push(1.22, (960, 560), .5, cut)
    b.push(1.04, (960, 560), cut, None, 1.0, cut)
    b.ev("cut to two faces", cut)
    b.ev("white smile opens", w + .3)


def b03(b):
    ps = A.matching_shine(10)
    b.still("cord", pick(ps, "cord"), wipe={"from": 90, "to": 1800, "start": -1, "end": .5})
    t0, t1 = .7, b.z(1)
    beads = pick(ps, "bead")
    for i, p in enumerate(beads):
        t = t0 + (t1 - t0) * i / 9.5
        x, y = p.shape.centroid.coords[0]
        b.cels(f"bead{i}", lambda q, t=t: pop(q, t), lambda s, p=p, x=x, y=y: scaled([p], s, (x, y)), t)
    four = beads[3].shape.centroid.coords[0]
    n4 = b.w(2, "four")
    b.cels("four", lambda q: turn(q - n4, 3) % 2 if q < n4 + 1.4 else 0, lambda s: [Part("halo", ellipse(*four, 60 + 6 * s, 60 + 6 * s).difference(ellipse(*four, 52 + 6 * s, 52 + 6 * s)), fill=RED, stroke=0)], n4, b.a(3))
    m = b.w(2, "teeth")
    b.cels("smile", lambda t: grin(t, m) or .35, lambda s: place([p.moved(lambda g: affinity.scale(g, 1, s, origin=(0, -30))) for p in mouth(BLACK, lip=LIP)], 1440, 500, 2.75), m)
    glint(b, "gl", [(1340, 490), (1450, 520), (1560, 490)], b.w(2, "glossy"), 46)
    glint(b, "gb", [beads[6].shape.centroid.coords[0], beads[8].shape.centroid.coords[0]], b.w(2, "jet"), 34)
    f = b.w(3, "shine")
    fruit = drop(ps, "cord", "bead", "mouth")
    b.still("fruit", [p for p in fruit if not p.id.startswith(("half", "seed"))], **{"in": b.a(3)})
    b.still("half", pick(fruit, "half"), **{"in": f})
    for i, p in enumerate(pick(fruit, "seed")):
        b.still(f"seed{i}", [p], **{"in": round(f + .25 + .1 * i, 2)})
    glint(b, "gs", [(610, 655), (705, 795), (1400, 500), (1510, 515)], b.w(3, "apple"), 36)
    b.label("jet", b.w(2, "jet") - .3)
    b.label("na", b.w(3, "custard"))
    # the string of beads fills the frame, then the view pulls back to make room for the mouth
    b.push(1.0, (-11, -30), n4 + .25, m + .15, 1.9)
    b.push(1.05, (960, 560), m + .6, None, 1.0, m + .6)
    b.ev("bead lands", *[t0 + (t1 - t0) * i / 9.5 for i in range(10)])
    b.ev("black smile opens", m)
    b.ev("fruit appears", b.a(3))
    b.ev("cut fruit and seeds", f)


def b04(b):
    spot = lambda i: (240 + (i % 5) * 360, 320 + (i // 5) * 430)
    a, z = b.w(2, "examined") - .2, b.z(2) - .3
    row = (z - a - .5) / 2
    seen = lambda i: b.w(1, "black") if i == 2 else a + (0 if i < 5 else row + .5) + row * (i % 5 + .2) / 4.6
    c = b.a(3)
    for i in range(10):
        x, y = spot(i)
        nod = lambda t, i=i: -2 if i < 7 and c + .2 * i < t < c + .2 * i + .4 else 0
        b.cels(f"m{i}", lambda t, i=i: (grin(t, seen(i)), "shut" if blink(t, i * 1.37, 4.1) else "open", nod(t)), lambda s, i=i, x=x, y=y: face(BLACK if i < 7 else WHITE, s[0], s[1], 0, s[2], x, y + s[2] * 7, .78, style="short", small=True, smile=.86), .08 * i)
    for r in range(2):
        t0 = a + r * (row + .5)
        b.still(f"glass{r}", glass(0, 0), pad=400, **{"in": round(t0 - .2 if r else b.w(2, "French doctor"), 2), "out": round(t0 + row + .25, 2)}, path=([[round(b.w(2, "French doctor"), 2), 2100, 900]] if r == 0 else []) + [[round(t0 + row * k / 4 + d, 2), 240 + 360 * k, 330 + 430 * r] for k in range(5) for d in ((0,) if k in (0, 4) else (-.18, .18))])
    b.label("seven", b.a(3))
    b.ev("reading glass enters", b.w(2, "French doctor"))
    b.ev("a mouth opens", *[seen(i) for i in range(10)])
    b.ev("nod", *[c + .2 * i for i in range(7)])


def b05(b):
    ps = A.spirit_teeth()
    b.still("night", pick(ps, "night"))
    for i, (n, d) in enumerate((("mist_far_a", 70), ("mist_far_b", -80), ("mist_far_c", 90), ("mist_far_d", -60))):
        b.still(n, pick(ps, n), pad=200, slide={"from": [-d, 0], "to": [d, 0], "start": 0, "end": b.len})
    t0, t1 = b.a(2) - 1.0, b.w(2, "only evil")
    for n, d in (("upper", 40), ("lower", 16)):
        b.still(n, pick(ps, n), pad=200, **{"in": t0, "fade": 2.4}, path=[[t0, 0, d], [t1, 0, 10 if n == "upper" else 4], [round(t1 + 1.2, 2), 0, 30 if n == "upper" else 12], [round(b.len, 2), 0, 10 if n == "upper" else 4]])
    b.still("mist_top", pick(ps, "mist_top"), pad=300, slide={"from": [-60, 0], "to": [50, 0], "start": 0, "end": b.len})
    b.still("mist_low", pick(ps, "mist_low"), pad=300, slide={"from": [60, 0], "to": [-50, 0], "start": 0, "end": b.len})
    b.label("belief", b.w(2, "an old belief"))
    b.ev("teeth start to fade in", t0)
    b.ev("teeth fully shown", t0 + 2.4)


def b06(b):
    t0 = b.a(2) + .6
    wide = b.w(2, "teeth")
    def state(t):
        g = 0 if t < t0 else min(1, round((t - t0) / (wide - t0) * 8) / 8)
        if t > wide and g == 1 and turn(t, 2) % 2:
            g = .96
        g = .9 * g + .1 * (g > .99) if g < 1 else 1
        return (round(g, 2), (0, 9, 16, 9)[turn(t, 5) % 4] if t < t0 else 0, g < .4 and not blink(t, 2.4))
    b.cels("dog", state, lambda s: B.dog(*s))
    glint(b, "gl", [(1262, 300), (1260, 470)], b.w(2, "white as"), 34)
    b.label("dog", b.w(2, "as white"))
    b.push(1.08, (1180, 400))
    b.ev("yawn starts", t0)
    b.ev("jaws widest", wide)


def b07(b):
    c, k = b.w(2, "canines"), b.w(3, "Covering")
    plain = B.bared(True, "w")
    for p in plain:
        if p.color == RED:
            p.color, p.stroke = INK, DETAIL
    b.still("white", place(plain, 480, 520, 1.2))
    canine = pick(B.bared(True, "w"), "w_t1", "w_t6")
    b.cels("canines", lambda t: (0, 1, 0)[min(2, turn(t - c, 5))] or int(0 < t - b.w(2, "linked") < .3), lambda s: [p.moved(lambda g: affinity.translate(g, 0, 5 * s)) for p in place(canine, 480, 520, 1.2)], c)
    b.label("can", c + .1, k - .9, x=536, y=170)
    b.label("can", k + .1, id="can2")
    ar = B.canines()[-1]
    b.still("arrow", [ar], wipe={"from": 890, "to": 1030, "start": k, "end": k + .5}, **{"in": k})
    row = B.bared(True, "b")
    for p in row:
        if p.color == RED:
            p.color = INK
    step = (b.w(3, "as a full") - k - 1.0) / 8
    def paint(n):
        out = []
        dark = {p.id: p for p in B.bared(False, "b")}
        for p in row:
            i = int(p.id[3:]) if p.id.startswith("b_t") else -1
            out.append(Part(p.id, p.shape, p.fill, p.stroke, p.details, color=p.color) if i < 0 or i >= n else dark[p.id])
        return place(out + [p for q, p in dark.items() if q.startswith("b_g") and int(q[3:]) < n], 1440, 520, 1.2)
    b.cels("black", lambda t: max(0, min(8, int((t - k - 1.0) / step + 1))) if t > k + 1.0 else 0, paint, k + .4)
    glint(b, "gl", [(1380, 470), (1520, 470)], b.w(3, "full member"), 38)
    b.push(1.5, (-480, 440), .3, c + 1.5, 1.46)
    b.push(1.0, (-480, 440), k - .9, k, 1.5, k - .9)
    b.ev("canines outlined", c)
    b.ev("arrow", k)
    b.ev("teeth start turning black", k + 1)
    b.ev("row all black", k + 1 + 7 * step)


def b08(b):
    ps = A.betel_or_dye()
    leaf, nut = pick(ps, "betel"), pick(ps, "areca")
    b.still("leaf", leaf, pad=200, path=[[b.w(2, "betel") - .5, -700, 60], [b.w(2, "betel") + .2, 0, 0]])
    b.still("nut", nut, pad=200, path=[[b.w(2, "areca") - .5, 0, 800], [b.w(2, "areca") + .2, 0, 0], [b.w(2, "across"), 0, 0], [b.w(2, "across") + .4, -45, -14], [b.w(2, "across") + .9, 0, 0]])
    gum, y = pick(ps, "gum"), 500
    x1, x2 = 1276, 1548
    full = pick(ps, "tooth_betel")[0]
    stain = [d for d in full.details]
    s0, s1 = b.w(3, "stain teeth"), b.w(3, "brownish")
    def left(k):
        p = Part("tooth_betel", full.shape, SHELL, OUTLINE)
        if k:
            level = 240 + 480 * k / 8
            zone = poly([(1100, 200)] + [(1100 + 20 * i, level + 16 * math.sin(i * 1.3)) for i in range(18)] + [(1460, 200)])
            p.details = [(full.shape.intersection(zone), 0, OCHRE)] + [(g.intersection(zone), 0, c) for g, _, c in stain if k > 3]
        return [p]
    b.cels("left", lambda t: 0 if t < s0 else min(8, int((t - s0) / (s1 - s0) * 8) + 1), left)
    dye = pick(ps, "tooth_dye")[0]
    d0, d1 = b.w(4, "shiny"), b.w(4, "took") + .2
    def right(k):
        if k == 8:
            return [Part("tooth_dye", dye.shape, INK, OUTLINE, dye.details)]
        zone = rect(1300, 200, 500, 60 + 62 * k)
        return [Part("tooth_dye", dye.shape, SHELL, OUTLINE, [(dye.shape.intersection(zone), 0, INK)] if k else [])]
    # black at first, then white while the betel stain is shown, then dyed black again
    b.cels("right", lambda t: 8 if t < b.a(2) - .3 else 0 if t < d0 else min(8, int((t - d0) / (d1 - d0) * 8) + 1), right)
    b.still("gum", gum)
    glint(b, "ga", [(1500, 420), (1590, 560)], b.w(1, "black"), 44)
    glint(b, "gl", [(1500, 420), (1590, 560)], d1 + .1, 44)
    b.label("betel", s1)
    b.label("dye", d0)
    glint(b, "g0", [(1590, 420), (1500, 560)], .35, 44)
    b.push(1.35, (2703, 366), 0, b.a(2) - .75, 1.42)
    b.push(1.0, (2703, 366), b.a(2) - .7, b.a(2) + .1, 1.35, b.a(2) - .7)
    b.ev("leaf lands", b.w(2, "betel") + .2)
    b.ev("nut lands", b.w(2, "areca") + .2)
    b.ev("stain starts", s0)
    b.ev("dye starts", d0)
    b.ev("tooth all black", d1)


def b09(b):
    ps = A.doorway()
    b.still("house", drop(ps, "girl_", "older_"))
    k = 1.42
    up = b.w(3, "her turn")
    def older(s):
        return place(seated(INK_L, INK, head(BLACK, eye=s[0], small=True, kerchief=True, older=True, smile=.72), tilt=s[1], arms="bowl", prefix="older_") + [p for p in bowl(0, -96)], 1230, 842, k)
    def girl(s):
        teeth = s[2]
        return place(seated(OCHRE, INK, head(WHITE if teeth else None, wrap=INK, small=True, tail=True, eye=s[0], gape=teeth or 1, smile=.72 if teeth else .8, look=s[3]), tilt=s[1], prefix="girl_"), 860, 842, k * .94)
    b.cels("older", lambda t: ("smile" if t < up else "shut" if blink(t, .9, 2.9) else "open", -5 if t < up else (-7, -4)[turn(t - up, 3) % 2]), older)
    b.cels("girl", lambda t: ("shut" if blink(t, 1.1, 2.9) else "down" if b.w(2, "pieced") < t < b.a(3) else "open", 4 if t < b.a(3) else 7 if t < up else 1, grin(t, up + .3), 10 if t > b.a(3) else 0), girl)
    b.label("girl", b.w(1, "girl"))
    b.push(1.3, (1000, 560), .4)
    b.ev("girl smiles", up + .3)


def b10(b):
    ps = B.husk_and_rinse()
    b.still("bust", pick(ps, "torso", "chest", "neck", "bodice", "lapels"), pad=60)
    s, cx, cy = 2.35, 640, 200
    cut = b.cut(b.a(3) - .15)
    b.cels("face", lambda t: "shut" if blink(t, .8) else "open", lambda e: place(head(WHITE, wrap=INK, eye=e, smile=.92, drop=16, lip=PAPER), cx, cy, s))
    t, path = .3, [[0, 60, 260], [.5, 0, 0]]
    while t < b.a(2) - .2:
        t += .3
        path.append([round(t + .2, 2), (-210, 10)[len(path) % 2], (-10, 4)[len(path) % 2]])
    path.append([round(t + .9, 2), 160, 900])
    b.still("hand", pick(ps, "hand_", "husk", "thumb_", "sleeve_"), pad=920, path=path)
    sour = b.w(2, "sour")
    b.still("dish", pick(ps, "dish", "rinse"), **{"in": sour - .3})
    b.still("lemon", pick(ps, "lemon"), **{"in": b.w(2, "lemon") - .2})
    d0 = b.w(2, "lemon") + .2
    b.cels("drip", lambda q: turn(q - d0, 10) % 7, lambda k: moved(pick(ps, "drip"), 0, 14 * k) if k < 6 else [Part("ripple", ellipse(1620, 640, 60, 12).difference(ellipse(1620, 640, 56, 9)), fill=INK, stroke=0)], d0, cut)
    b.label("husk", b.w(1, "dry husk"), b.a(2) - .1)
    b.label("sour", b.w(2, "lemon"), cut)
    # close up: one tooth, its edge roughened by the acid, then holding the dye
    tooth = blob([(-92, -240), (-104, -120), (-128, 60), (-124, 176), (-84, 204), (0, 208), (84, 204), (124, 176), (128, 60), (104, -120), (92, -240)])
    k = 2.1
    big = affinity.translate(affinity.scale(tooth, k, k, origin=(0, 0)), 960, 560)
    ring = big.exterior
    r0, r1, h0 = b.w(3, "roughens"), b.w(3, "tooth", True), b.w(3, "dye")
    pits = []
    for i in range(46):
        q = ring.interpolate((i + .5 * math.sin(i * 2.1) * .6) / 46, normalized=True)
        if q.y > 215:
            pits.append((q.x, q.y, 13 + 6 * math.sin(i * 3.7)))
    inner = [(x + 16 * math.sin(i * 2.9), y + 16 * math.cos(i * 1.7), 8 + 4 * math.sin(i * 1.9)) for i, (x, y) in enumerate((730 + 58 * c + 29 * (r % 2), 250 + 56 * r) for r in range(14) for c in range(9))]
    gum = Part("gum", blob([(520, -40), (960, -60), (1400, -40), (1440, 120), (1330, 250, 1), (1180, 176), (960, 150), (740, 176), (590, 250, 1), (480, 120)]), fill=LIP, stroke=OUTLINE)
    def close(s):
        rough, dye = s
        g = big.difference(unary_union([ellipse(x, y, r, r) for x, y, r in pits[::1][:len(pits) * rough // 5]])) if rough else big
        safe = g.buffer(-16)
        marks = [(ellipse(x, y, r, r * .8).intersection(safe), 0, INK_L) for i, (x, y, r) in enumerate(inner) if i * 7 % 5 < rough]
        # one even tint rising from the tip to the gum, covering the marks
        level = 1000 - 92 * dye
        tide = poly([(600, 1100)] + [(600 + 30 * q, level + 9 * math.sin(q * 1.1)) for q in range(25)] + [(1320, 1100)])
        drops = [(g if dye == 10 else g.intersection(tide), 0, LIP)] if dye else []
        return [Part("sheet", rect(-10, -10, W + 20, H + 20), fill=OCHRE_L, stroke=0), Part("tooth", max(getattr(g, "geoms", [g]), key=lambda q: q.area), fill=SHELL, stroke=OUTLINE, details=marks + drops), gum]
    lvl = lambda t, a, z, n=5: 0 if t < a else min(n, int((t - a) / (z - a) * n) + 1)
    b.cels("close", lambda t: (lvl(t, r0, r1 + .4), lvl(t, h0, b.z(3), 10)), close, cut)
    b.ev("husk stroke ends", *[q[0] for q in path[1:-1]])
    b.ev("lemon drop lands", *[d0 + .6 + .7 * i for i in range(int((cut - d0 - .6) / .7) + 1)])
    b.ev("cut to close tooth", cut)
    b.ev("edge starts to roughen", r0)
    b.ev("dye starts to hold", h0)


def b11(b):
    ps = A.red_strip()
    b.still("night", pick(ps, "night"))
    moon = pick(ps, "moon")
    again = b.a(4)
    b.still("moon", moon, pad=200, path=[[0, 0, 40], [again, 0, 0], [again + .7, 0, -330]])
    for i in (1, 2):
        b.still(f"moon{i}", [Part("moon", ellipse(1790, 170, 78, 78).difference(ellipse(1826 - 60 * i, 144 + 18 * i, 72 - 8 * i, 72 - 8 * i)) if i == 1 else ellipse(1790, 170, 78, 78), fill=SHELL, stroke=OUTLINE)], pad=400, **{"in": round(again + .7 * i, 2)},
                path=[[again + .7 * i, 0, -330], [again + .7 * i + .5, 0, 0]] + ([[again + 1.4, 0, 0], [again + 1.9, 0, -330]] if i == 1 else []))
    for i, (x, y) in enumerate(((120, 130), (250, 330), (1660, 560), (1830, 690))):
        b.cels(f"star{i}", lambda t, i=i: (turn(t, 2) + i) % 3, lambda v, x=x, y=y: [Part("star", sparkle(x, y, 15 + 4 * v).shape, fill=SHELL, stroke=0)])
    press, lift = b.w(3, "pressed"), b.z(3) + .15
    b.still("bust", place(bust(), 960, 30, 3.2), pad=60)
    b.cels("face", lambda t: ("down" if press - .5 < t else "down", t > press + .7), lambda s: place(head([LIP] * 8 if s[1] else WHITE, wrap=INK, eye=s[0], smile=.88, drop=14, lip=PAPER), 960, 30, 3.2))
    rise = b.w(3, "strip of leaf") - 1.6
    path = [[rise, 0, 620], [rise + .8, 0, 0], [press, 0, 0], [press + .6, 0, -296], [lift, 0, -296], [lift + .5, 0, 60]]
    t = again + .9
    path += [[t, 0, 60], [t + .4, 0, -296], [t + .8, 0, -296], [round(t + 1.2, 2), 0, 120]]
    path = [[round(q[0], 2), q[1], q[2]] for q in path]
    b.still("leaf", pick(ps, "hand_") + pick(ps, "leaf"), pad=420, path=path)
    spread = b.w(3, "spread")
    paste = pick(ps, "paste")[0]
    def coat(k):
        return [Part("paste", paste.shape.intersection(rect(500, 0, 920 * k / 8, H)), fill=RED, stroke=0, details=paste.details)]
    b.cels("paste", lambda t: min(8, int((t - spread) / .9 * 8) + 1), coat, spread, pad=420, path=path)
    b.still("fingers", pick(ps, "thumb_", "sleeve_"), pad=420, path=path)
    # what the red is: a lump of resin and something sour, before the leaf comes up
    r0 = b.w(3, "resin") - .2
    lump = Part("lump", blob([(-96, 30), (-70, -44), (-10, -70), (48, -50), (94, 6), (70, 58), (-20, 72)]), fill=RED, stroke=OUTLINE, details=[(line((-40, -20), (0, -34), (30, -16), smooth=True), DETAIL, INK), (line((-50, 30), (-10, 20), (40, 34), smooth=True), DETAIL, INK)])
    b.still("resin", place([Part("dish", blob([(-170, 40, 1), (170, 40, 1), (120, 110), (60, 130, 1), (-60, 130, 1), (-120, 110)]), fill=SHELL, stroke=OUTLINE)] + [lump], 250, 760, 1.15), **{"in": r0, "out": rise + .5})
    b.label("red", b.w(2, "Red"))
    b.ev("strip rises", rise)
    b.ev("paste spreads", spread)
    b.ev("strip touches teeth", press + .6, again + 1.3)
    b.ev("strip comes away", lift, again + 1.7)


def b12(b):
    ps = A.black_mix()
    cut1, cut2 = b.cut(b.a(3) - .2), b.cut(b.a(4) - .2)
    b.still("bowl", pick(ps, "bowl") + [Part("water", ellipse(960, 640, 350, 74), fill=PAPER, stroke=OUTLINE)], out=cut1)
    iron, tan, mix = b.w(2, "iron"), b.w(2, "tannins"), b.w(2, "the mix")
    for i, n in enumerate(("cr_200", "cr_350", "cr_250", "cr_420")):
        b.still(n, pick(ps, n), **{"in": round(.9 + .2 * i, 2), "out": cut1})
    b.still("spray", pick(ps, "sumac", "leaflet", "gall"), **{"in": tan, "out": cut1})
    b.still("cup_i", pick(ps, "cup_iron"), **{"in": iron + .2, "out": cut1})
    b.still("cup_t", pick(ps, "cup_tannin"), **{"in": tan + .2, "out": cut1})
    b.still("pour_i", pick(ps, "pour_iron"), **{"in": mix - 1.6, "out": cut1})
    b.still("pour_t", pick(ps, "pour_tannin"), **{"in": mix - 1.2, "out": cut1})
    full = ellipse(960, 640, 346, 70)
    def spread(k):
        g = unary_union([ellipse(846, 640, 30 + 44 * k, 8 + 9 * k), ellipse(1074, 640, 30 + 44 * k, 8 + 9 * k)]).intersection(full)
        return [Part("black", g if k < 8 else full, fill=INK, stroke=0, details=[(line((760, 660), (900, 686), (1060, 682), smooth=True), DETAIL, SHELL)] if k == 8 else [])]
    b.cels("black", lambda t: min(8, max(0, int((t - mix + .8) / 1.9 * 8))), spread, mix - .8, cut1)
    for side in ("iron", "tannin"):  # the streams run on in front of the black
        b.still(f"front_{side}", pick(ps, f"pour_{side}"), **{"in": mix - .8, "out": cut1})
    b.label("iron", iron, cut1)
    b.label("tannins", tan + .2, cut1)
    b.label("black", b.w(2, "deep black"), cut1)
    # the same reaction on paper
    sheet = affinity.rotate(rect(420, 170, 1080, 740), -2, origin=(960, 540))
    b.still("sheet", [Part("desk", rect(-10, -10, W + 20, H + 20), fill=OCHRE, stroke=0), Part("sheet", sheet, fill=SHELL, stroke=OUTLINE)], **{"in": cut1, "out": cut2})
    script = lambda y, x0, x1: line(*[(x0 + (x1 - x0) * i / 60, y + 20 * math.sin(i * 1.25) * (1 + .5 * math.sin(i * .37))) for i in range(61)], smooth=True)
    rows = ((330, 540, 1380), (450, 540, 1340), (570, 540, 1200))
    q0, q1 = cut1 + .25, cut2 - .15
    span = (q1 - q0) / 3
    path = []
    for i, (y, x0, x1) in enumerate(rows):
        b.still(f"row{i}", [free("ink", (script(y, x0, x1), OUTLINE, INK))], **{"in": round(q0 + span * i, 2), "out": cut2}, wipe={"from": x0 - 10, "to": x1 + 10, "start": round(q0 + span * i, 2), "end": round(q0 + span * (i + .88), 2)})
        path += [[round(q0 + span * i, 2), x0, y], [round(q0 + span * (i + .88), 2), x1, y]]
    quill = [Part("shaft", limb([(0, 0), (70, -120), (190, -330)], 9, 9), fill=INK, stroke=0), Part("plume", blob([(60, -110, 1), (40, -230), (120, -390), (270, -500, 1), (262, -360), (190, -220)]), fill=INDIGO_L, stroke=OUTLINE, details=[(line((66, -120), (150, -270), (262, -480), smooth=True), DETAIL, INK)])]
    b.still("quill", quill, pad=560, **{"in": cut1, "out": cut2}, path=path)
    # and on her teeth
    t0 = b.w(4, "inking") - .3
    b.still("skin", [Part("bare", rect(-10, -10, W + 20, H + 20), fill=PAPER, stroke=0)], **{"in": cut2})
    b.cels("teeth", lambda t: min(8, max(0, int((t - t0) / 1.2 * 8) + 1)) if t > t0 else 0, lambda n: place(mouth([INK] * n + [LIP] * (8 - n), lip=PAPER, drop=14), 960, 520, 5.2), cut2)
    b.ev("crystals land", *[.9 + .2 * i for i in range(4)])
    b.ev("gall nuts land", tan)
    b.ev("iron pour starts", mix - 1.6)
    b.ev("tannin pour starts", mix - 1.2)
    b.ev("turning black", mix - .8)
    b.ev("all black", mix + 1.1)
    b.ev("pen line starts", *[q0 + span * i for i in range(3)])
    b.ev("pen line ends", *[q0 + span * (i + .88) for i in range(3)])
    b.ev("teeth start turning black", t0)
    b.ev("teeth all black", t0 + 1.1)


def b13(b):
    ps = B.soft_food()
    step, k = 800, 1.36
    b.still("floor", pick(ps, "bed", "under"), pad=60)
    out = b.a(3) - .6
    def girl(s):
        g = seated(OCHRE, INK, head("flat", wrap=INK, small=True, tail=True, eye=s[0]), arms="bowl", tilt=s[1], prefix="g_") + bowl(0, -96) + [Part("porridge", ellipse(0, -116, 38, 6), fill=PAPER, stroke=0)]
        return place(g, 460, step + 4 + s[2], k * 1.04)
    eat = b.w(4, "soft food")
    b.cels("girl", lambda t: ("shut" if blink(t, 1.4, 2.7) or b.a(2) < t < b.a(2) + .5 else "down", 0 if t < eat else (0, 3)[turn(t - eat, 1.2) % 2], 0), girl)
    # the ache: short strokes either side of the jaw
    sw = b.w(2, "swell") - 1.0
    hx, hy = 460, step + 4 - 330 * k * 1.04
    b.cels("ache", lambda t: turn(t, 4) % 2, lambda v: [free("ache", *[(line((hx + s * (70 + 7 * v), hy + y), (hx + s * (88 + 9 * v), hy + y + d)), OUTLINE, RED) for s in (-1, 1) for y, d in ((28, -5), (44, 2), (60, 9))])], sw, out)
    a = lambda s: place(seated(INK_L, INK, head(None, kerchief=True, older=True, small=True, eye="smile"), arms="bowl", tilt=s[0], prefix="a_") + bowl(0, -96) + sticks("a", s[1]), 1160, step + 4, k)
    c = lambda s: place(seated(INDIGO_L, INK, head(None, wrap=INDIGO, small=True, eye=s[2]), arms="bowl", tilt=s[0], prefix="b_") + bowl(0, -96) + sticks("b", s[1]), 1590, step + 4, k)
    sticks = lambda p, up: [Part(f"{p}_stick{i}", affinity.translate(affinity.rotate(limb([(24 + 9 * i, -110), (74 + 12 * i, -196)], 6, 6), -up * .5, origin=(60, -150)), -up * .25, -up), fill=INK, stroke=0) for i in range(2)]
    cyc = lambda t, d: (0, 20, 55, 75, 75, 55, 20, 0, 0, 0, 0, 0)[turn(t + d, 5) % 12]
    b.cels("older", lambda t: (2 if cyc(t, 0) > 50 else 0, cyc(t, 0)), a)
    b.cels("other", lambda t: (-2 if cyc(t, 1.1) > 50 else 0, cyc(t, 1.1), "shut" if blink(t, 2) else "open"), c)
    def steam(v):
        return [B.free("steam", *[(line(*[(x + d + 9 * math.sin(j * 1.5 + v * math.pi / 2), step - 190 - 22 * j - 4 * v) for j in range(5)], smooth=True), DETAIL, INK) for x in (1115, 1545) for d in (-26, 4, 34)])]
    b.cels("steam", lambda t: turn(t, 5) % 4, steam)
    b.label("hot", b.w(3, "hot"))
    b.label("hard", b.w(3, "hard"))
    b.push(2.5, (127, 263), 0, out, 2.4)
    b.push(1.0, (127, 263), out, out + 1.0, 2.5, out)
    b.push(1.2, (460, 250), eat - .6, None, 1.0, eat - .6)
    b.ev("view pulls back to the meal", out)


def b14(b):
    ps = A.coconut_finish()
    b.still("ground", pick(ps, "ground", "log"))
    b.cels("fire", lambda t: turn(t, 6) % 4, lambda v: flick(pick(ps, "flame"), v))
    b.still("shell", pick(ps, "hairs", "shell", "hollow", "blade", "handle"))
    d0 = b.w(1, "dark oil")
    def drip(s):
        k, n = s
        y = (0, 26, 70, 130, 200)[k] if k < 5 else None
        oil = Part("dish_oil", ellipse(775, 836, 30 + 9 * n, 5 + 1.6 * n), fill=INK, stroke=0) if n else None
        drop_ = [Part("drop", affinity.translate(pick(ps, "drop_a")[0].shape, 0, y), fill=INK, stroke=0)] if y is not None else []
        return pick(ps, "dish")[:1] + [Part("dish_in", ellipse(775, 836, 75, 13), fill=PAPER, stroke=DETAIL)] + ([oil] if oil else []) + drop_
    b.cels("drips", lambda t: (turn(t - d0, 9) % 10 if t > d0 else 9, min(5, max(0, int((t - d0) / 1.1)))), drip)
    b.still("bust", place(bust(), 1420, 500, 1.45))
    g = b.w(3, "she can") + .1
    b.cels("girl", lambda t: (grin(t, g), "smile" if t > g + .2 else "shut" if blink(t, .9) else "open", 0, -2 if t > g + .2 else 0), lambda s: face(BLACK, *s, 1420, 500, 1.45, wrap=INK, tail=True, lip=PAPER))
    glint(b, "gl", [(1370, 690), (1465, 690)], g + .7, 32)
    b.label("shell", b.w(1, "coconut"))
    b.label("days", b.w(2, "twenty"))
    b.push(1.03, (960, 560))
    b.ev("oil drop lands", *[d0 + .55 + 1.11 * i for i in range(int((b.len - d0) / 1.11))])
    b.ev("black smile opens", g)


def b15(b):
    b.still("bust_a", place(bust(), 1400, 520, 1.5))
    wrong, right = b.w(4, "white teeth"), b.a(5)
    def adult(s):
        teeth = WHITE if s[0] else BLACK
        return face(teeth, *s[1:], 1400, 520, 1.5, wrap=INK, tail=True, lip=PAPER)
    def state(t):
        if t < wrong:
            return (0, grin(t, .5), "shut" if blink(t, .2) else "open", -12 if b.a(2) < t < b.a(3) else 0, 0)
        if t < right:
            return (1, grin(t, wrong), "shut" if blink(t, 1.0) else "open", 14 if t > wrong + .9 else 0, 4 if t > wrong + .9 else 0)
        return (0, grin(t, right), "smile" if t > right + .9 else "open", 0, -2 if t > right + .9 else 0)
    b.cels("adult", state, adult)
    c = b.w(2, "Children") + .1
    b.still("bust_c", place(bust(), 440, 640, 1.12), **{"in": c})
    b.cels("child", lambda t: (grin(t, c + .3), "shut" if blink(t, 1.9, 3.1) else "open", 10 if t > wrong else 0, 0), lambda s: face(WHITE, *s, 440, 640, 1.12, style="bob", smile=.72, lip=PAPER), c)
    ar = b.w(3, "came")
    b.still("arrow", [B.child_and_adult()[-1]], wipe={"from": 780, "to": 1020, "start": ar, "end": ar + .8}, **{"in": ar})
    glint(b, "gl", [(1350, 720), (1450, 720)], b.w(5, "grown"), 32)
    b.label("child", c + .2)
    b.label("adult", b.w(4, "adult"))
    b.push(1.0, (2867, 560), b.a(2) - .8, b.a(2) + .1, 1.3)
    b.ev("black smile opens", .5, right)
    b.ev("child appears", c)
    b.ev("arrow", ar)
    b.ev("adult teeth turn white", wrong)


def b16(b):
    b.still("ground", [Part("ground", rect(-60, 900, W + 120, H), fill=OCHRE_L, stroke=OUTLINE)], pad=40)
    halt = b.z(2) - .1
    crew = [(150, "spear", 1.12, LIP, 906), (420, "flag", 1.12, LIP, 906), (690, "spear", 1.12, LIP, 906), (960, "spear", 1.12, LIP, 906), (1650, "flag", 1.42, RED, 956)]
    def man(s, pole, flag, x, y, k, i):
        st, wave, bob = s
        ps = A.soldier(st, pole, flag)
        ps = [p.moved(lambda g: affinity.skew(g, 0, wave, origin=(86, -568))) if p.id == "flag" else p for p in ps]
        return place(ps, x, y + bob, k, prefix=f"s{i}_")
    for i, (x, pole, k, flag, y) in enumerate(crew):
        state = lambda t, i=i: ((turn(t, 3.4) + i) % 2, (0, 4, 0, -4)[turn(t + i * .3, 4) % 4] if pole == "flag" else 0, (0, -5)[turn(t, 6.8) % 2]) if t < halt else (0, (0, 3, 0, -3)[turn(t + i * .3, 3) % 4] if pole == "flag" else 0, 0)
        state = (lambda st: (lambda t: st(t)))(state)
        b.cels(f"s{i}", state, lambda s, pole=pole, flag=flag, x=x, y=y, k=k, i=i: man(s, pole, flag, x, y, k, i), slide={"from": [-1500 if i < 4 else -1750, 0], "to": [0, 0], "start": 0, "end": halt})
    b.label("army", b.w(2, "Quang Trung"))
    b.label("hair", b.w(3, "hair long"))
    b.push(1.05, (1500, 60), halt + .5)
    b.ev("marching starts, 3.4 steps a second", 0)
    b.ev("marching stops", halt)


def b17(b):
    did, tray = b.a(2), b.cut(b.a(3) - .3)
    big = lambda s: place(B.pulled_tooth(0, 0, "big", s[0]), 960, 520, 4.4 * s[1])
    b.cels("big", lambda t: (0, 1), big, 0, tray)
    glint(b, "ga", [(830, 380), (1060, 420)], b.w(1, "protected"), 50)
    glint(b, "g0", [(1060, 420), (830, 380)], .6, 50)
    # little spots that come near and turn away
    def specks(v):
        out = []
        for i in range(9):
            a = math.pi * (.95 + 1.1 * i / 8) + .12 * math.sin(v * 1.1 + i)
            r = 470 - 90 * abs(math.sin(v * .45 + i * 1.3))
            out.append((ellipse(960 + 1.15 * r * math.cos(a), 500 + .8 * r * math.sin(a), 15, 12), 0, INK_L))
        return [free("specks", *out)]
    b.cels("specks", lambda t: turn(t, 8) % 42, specks, b.w(1, "blackening"), tray)
    question(b, did - .1, tray, x=1400, y=420, key="q1")
    # the 1977 study
    lab = b.cut(b.a(5) - .35)
    ps = B.tray()
    b.still("tray", pick(ps, "tray"), **{"in": tray, "out": lab})
    c0, c1 = b.a(3) + .6, b.w(3, "reported")
    for c in range(12):
        def column(k, c=c):
            out = []
            for r in range(4):
                tooth = [p for p in ps if p.id.startswith(f"t{r}_{c}_")]
                x0, y0, x1, y1 = unary_union([p.shape for p in tooth]).bounds
                out += [p.moved(lambda g: affinity.rotate(g, 9 * k, origin=((x0 + x1) / 2, (y0 + y1) / 2))) for p in tooth]
            return out
        w0 = b.w(4, "pulled") + .5 + .2 * c
        b.cels(f"col{c:02d}", lambda t, w0=w0: (1, 1, 0, -1, -1, 0)[int((t - w0) * 10) % 6] if w0 <= t < w0 + .9 else 0, column, round(c0 + (c1 - c0) * c / 11, 2), lab)
    def sweep(t):
        return max(0, min(11, int((t - b.w(3, "no decay")) / .09)))
    b.cels("sweep", sweep, lambda c: [Part(f"g{r}", sparkle(282 + 122 * c, 270 + 138 * r, 26).shape, fill=SHELL, stroke=DETAIL) for r in range(4)], b.w(3, "no decay"), b.w(3, "no decay") + 1.1)
    n = b.a(4)
    b.still("note", pick(ps, "note"), pad=200, **{"in": n, "out": lab}, path=[[n, 200, -700], [n + .8, 0, 0]])
    b.label("gum", b.w(4, "pulled"), lab)
    # lab tests: on strips it slowed the bacteria, on plates it did not
    end = b.a(6)
    b.still("bench", [Part("bench", rect(-10, 860, W + 20, H), fill=OCHRE_L, stroke=OUTLINE)], **{"in": lab})
    x1, x2, y = 560, 1360, 480
    for i, x in enumerate((x1, x2)):
        b.still(f"plate{i}", [Part("rim", ellipse(x, y, 310, 310), fill=SHELL, stroke=OUTLINE), Part("agar", ellipse(x, y, 272, 272), fill=OCHRE_L, stroke=DETAIL)], **{"in": round(lab + .3 * i, 2)})
    soot = b.w(5, "soot")
    b.still("soot0", [Part("strip", affinity.rotate(rect(x1 - 60, y - 130, 120, 260).buffer(8), 12), fill=INK, stroke=0)], **{"in": soot})
    b.still("soot1", [Part("disc", ellipse(x2, y, 66, 66), fill=INK, stroke=0)], **{"in": soot + .2})
    b.still("heap", [Part("heap", blob([(880, 866, 1), (916, 826), (962, 800), (1008, 830), (1046, 866, 1)]), fill=INK, stroke=0)], **{"in": soot - .2})
    def germs(s):
        k, j = s
        out = []
        for side, x in ((0, x1), (1, x2)):
            for i in range(64):
                r, a = 262 * math.sqrt((i + .6) / 64), i * 2.39996
                px, py = x + r * math.cos(a), y + r * math.sin(a)
                near = 196 if side == 0 else 84
                if r < near or r > 254 or (i * 7) % 64 >= 64 * k / 10 * (.45 if side == 0 else 1):
                    continue
                out.append((ellipse(px + 3 * j * math.sin(i), py + 3 * j * math.cos(i * 1.7), 13, 11), 0, INDIGO))
        return [free("germs", *out)] if out else [free("germs", (ellipse(x1 + 230, y, 11, 10), 0, INDIGO))]
    g0, g1 = b.w(5, "used by"), b.w(5, "mixed")
    b.cels("germs", lambda t: (max(0, min(10, int((t - g0) / (g1 - g0) * 10))), (0, 1, 0, -1)[turn(t, 4) % 4]), germs, g0)
    question(b, b.w(6, "no study"), x=905, y=400, key="q2")
    b.label("adv", b.a(6))
    b.ev("question mark", did - .1, b.w(6, "no study"))
    b.ev("cut to tray", tray)
    b.ev("column of teeth lands", *[c0 + (c1 - c0) * c / 11 for c in range(12)])
    b.ev("note lands", n + .8)
    b.ev("teeth start to rock", b.w(4, "pulled") + .5)
    b.ev("cut to lab plates", lab)
    b.ev("soot placed", soot)


def b18(b):
    base, at = 730, lambda years: 1740 - years * .655
    ps = B.three_teeth()
    t0 = 0
    b.still("axis", pick(ps, "axis"), wipe={"from": 1760, "to": 170, "start": t0, "end": b.a(2) - .3})
    b.label("now")
    b.label("site", b.w(2, "Động"))
    show, two, third = b.w(2, "researchers"), b.a(3), b.a(4)
    home = (at(2000) - 132, at(2000) + 132, at(400))
    for i, (x, mid) in enumerate(zip(home, (660, 960, 1260))):
        go = two if i < 2 else third
        b.still(f"tooth{i}", place(B.pulled_tooth(0, 0, f"tooth{i}", 0), x, 440, 2.8), pad=300, **{"in": round(show + .5 * i, 2)}, path=[[0, mid - x, -20], [go, mid - x, -20], [go + .9, 0, 0]])
    glint(b, "gt", [(620, 360), (920, 360), (1220, 360)], b.w(2, "from three"), 46)
    b.label("old", two + .9)
    b.label("mid", third + .9)
    # the glass looks at each in turn, and finds iron
    g = b.a(5)
    stops = [(x, 400) for x in home]
    path = [[g - .4, home[0] - 500, 1000]]
    for i, (x, y) in enumerate(stops):
        path += [[g + .3 + 1.25 * i, x, y], [g + 1.05 + 1.25 * i, x, y]]
    path.append([g + 4.3, 2300, 700])
    for i, x in enumerate(home):
        dots = [(ellipse(x + dx, 360 + dy, 8, 8), 0, INDIGO_L if (dx // 10) % 2 else OCHRE) for dx, dy in ((-60, 40), (-20, 10), (30, 50), (64, 4), (10, 88), (-44, 84), (66, 70))]
        b.still(f"iron{i}", [free("iron", *dots)], **{"in": round(g + .45 + 1.25 * i, 2)})
    b.still("glass", glass(0, 0, 190), pad=420, path=[[round(p[0], 2), p[1], p[2]] for p in path], **{"in": g - .4, "out": g + 4.3})
    # the long empty stretch
    gap = b.w(6, "cannot")
    dash = [(line((x, 560), (x + 34, 560)), OUTLINE, INK) for x in range(720, 1290, 64)]
    b.still("gap", [free("gap", *dash)], wipe={"from": 700, "to": 1320, "start": gap, "end": gap + 1.4}, **{"in": gap})
    question(b, b.w(6, "whether"), x=905, y=370)
    glint(b, "gm", [(home[0] + 40, 380), (home[1] + 40, 380), (home[2] + 40, 380)], b.w(6, "what it meant"), 46)
    b.ev("time line draws", 0)
    b.ev("tooth appears", *[show + .5 * i for i in range(3)])
    b.ev("two teeth settle", two + .9)
    b.ev("third tooth settles", third + .9)
    b.ev("glass over a tooth", *[g + .3 + 1.25 * i for i in range(3)])
    b.ev("question mark", b.w(6, "whether"))


def b19(b):
    ps = B.three_ways()
    split = b.cut(b.a(2))
    b.still("panel_v", [Part("panel", rect(480, 130, 960, 760), fill=OCHRE_L, stroke=OUTLINE)], out=split)
    b.cels("viet", lambda t: (1, "shut" if blink(t, .9, 2.6) else "open"), lambda s: [Part(p.id, p.shape.intersection(rect(484, 134, 952, 752)), p.fill, p.stroke, p.details) for p in place(bust(), 960, 480, 1.16)[:1]] + [q for p in place(bust(), 960, 480, 1.16)[1:] for q in [Part(p.id, p.shape.intersection(rect(484, 134, 952, 752)) if p.shape.area > 1 else p.shape, p.fill, p.stroke, [(d[0].intersection(rect(486, 136, 948, 748)),) + tuple(d[1:]) for d in p.details])]] + face(BLACK, *s, x=960, y=480, k=1.16), 0, split)
    b.still("frame_v", [free("frame", (rect(480, 130, 960, 760).boundary, OUTLINE, INK))], out=split)
    glint(b, "gl", [(920, 635), (1000, 640)], b.w(1, "the largest"), 30)
    for i in range(3):
        b.still(f"panel{i}", pick(ps, f"panel{i}"), **{"in": round(split + .25 * i, 2)})
    cham, lao, jp = b.a(3), b.w(4, "some Lao"), b.w(5, "Japan")
    b.cels("bowl", lambda t: pop(t, cham + .2), lambda s: scaled(pick(ps, "empty"), s, (340, 560)), cham + .2)
    b.still("wood", pick(ps, "wood", "char"), **{"in": b.a(4)})
    b.cels("fire", lambda t: turn(t, 6) % 4, lambda v: flick(pick(ps, "fl", "fr", "fm", "fi"), v), b.a(4) + .2)
    b.still("blade", pick(ps, "blade"), **{"in": lao})
    soot = pick(ps, "soot")[0]
    cx, top = soot.shape.centroid.x, soot.shape.bounds[1]
    s0 = b.w(4, "soot")
    b.cels("soot", lambda t: min(5, int((t - s0) / 1.4 * 5) + 1), lambda k: [soot.moved(lambda g: affinity.scale(g, .4 + .12 * k, .2 + .16 * k, origin=(cx, top)))], s0)
    b.cels("smoke", lambda t: turn(t, 4) % 2, lambda v: [p.moved(lambda g: affinity.translate(affinity.scale(g, -1 if v else 1, 1, origin="center"), 0, -5 * v)) for p in pick(ps, "smoke")], lao + .2)
    b.still("vinegar", pick(ps, "vinegar"), **{"in": jp})
    ir, vi = b.w(5, "iron"), b.w(5, "vinegar")
    for i in range(3):
        b.still(f"nail{i}", pick(ps, f"nail{i}"), **{"in": round(ir + .15 * i, 2)})
    b.still("jug", pick(ps, "jug"), **{"in": vi - .2})
    b.still("pour", pick(ps, "pour"), **{"in": vi + .1})
    # plant powder: a small heap by the bowl
    b.still("powder", [Part("powder", blob([(1690, 742, 1), (1724, 712), (1756, 690), (1790, 714), (1826, 742, 1)]), fill=INK_L, stroke=OUTLINE)], **{"in": b.w(5, "plant powder")})
    b.label("cham", b.w(3, "are reported"))
    glint(b, "gc", [(230, 440), (450, 440)], b.w(3, "central"), 34)
    glint(b, "gd", [(340, 510)], b.w(3, "blackened"), 34)
    b.label("lao", lao)
    b.label("jp", jp)
    b.ev("panel appears", *[split + .25 * i for i in range(3)])
    b.ev("empty bowl", cham + .2)
    b.ev("fire starts", b.a(4) + .2)
    b.ev("blade over fire", lao)
    b.ev("nail lands", *[ir + .15 * i for i in range(3)])
    b.ev("vinegar pour starts", vi + .1)


def b20(b):
    b.still("street", B.shopfronts(), pad=60)
    a0, c0 = b.a(2), b.w(3, "nineteen")
    black = b.w(2, "black")
    b.cels("left", lambda t: (grin(t, black), "shut" if blink(t, .8) else "open", 9 if t > b.a(4) else 0), lambda s: place(standing(head(BLACK if s[0] else None, wrap=INK, small=True, smile=.86, gape=s[0] or 1, eye=s[1], look=s[2]), INK_L, INK, prefix="a_"), 640, 1010, 1.9), b.a(1) + .2)
    tr, he, te = b.a(4), b.a(5), b.a(6)
    def modern(s):
        g, eye, hop = s
        ps = standing(head(WHITE if g else None, style="bun", small=True, smile=.86, gape=g or 1, eye=eye), INDIGO, SHELL, trousers=True, heels=True, prefix="b_")
        return place(ps, 1280, 1010 - 8 * hop, 1.9)
    b.cels("right", lambda t: (grin(t, te), "shut" if blink(t, 1.4) else "open", any(0 <= t - q < .15 for q in (tr, he))), modern, c0)
    glint(b, "gt", [(1200, 850), (1362, 850)], tr + .15, 34)
    glint(b, "gh", [(1180, 975), (1382, 975)], he + .15, 34)
    b.label("a", a0 + .9)
    b.label("b", c0 + .1)
    # from the waist up, then down to the trousers, then to the shoes
    b.push(1.4, (875, 140), .5, c0 - .1)
    b.push(1.15, (875, 140), tr - .35, tr + .1, 1.4, tr - .35)
    b.push(1.0, (875, 140), he - .25, he + .1, 1.15, he - .25)
    b.ev("black smile opens", black)
    b.ev("modern woman appears", c0)
    b.ev("white trousers", tr)
    b.ev("high heels", he)
    b.ev("white smile opens", te)


def b21(b):
    who = ((dict(teeth=BLACK, kerchief=True, older=True), INK_L, .86), (dict(teeth=BLACK, wrap=INK, older=True, hair_colour=INK_L), INK_L, .88),
           (dict(teeth=BLACK, wrap=INDIGO), OCHRE, .92), (dict(teeth=WHITE, style="bun"), INDIGO_L, .9), (dict(teeth=WHITE, style="waves"), OCHRE_L, .92))
    white, chose, old = b.w(1, "white"), b.w(3, "more young"), b.w(3, "black teeth")
    for i, (kw, jacket, k) in enumerate(who):
        teeth = kw.pop("teeth")
        x, y, z = 205 + i * 378, 640 + (.92 - k) * 500, k * .84
        def state(t, i=i):
            shut = blink(t, i * 1.3, 4.3)
            if i < 3:
                look = 12 if white + .4 < t < b.a(2) or chose + .6 < t < old else 0
                return (1, "smile" if i == 0 and not look else "shut" if shut else "open", look, 0)
            if i == 4:
                g = grin(t, white) if t < b.a(2) else shrink(t, b.a(2)) if t < chose else grin(t, chose)
                return (g, "shut" if shut else "open", -10 if old < t < old + 1.5 else 0, -3 if t > chose + .3 else 0)
            return (grin(t, chose + .7), "shut" if shut else "open", -10 if old + .2 < t < old + 1.7 else 0, 3 if t > chose + 1 else 0)
        b.still(f"bust{i}", place(bust(jacket), x, y, z))
        b.cels(f"p{i}", state, lambda s, teeth=teeth, kw=kw, x=x, y=y, z=z: face(teeth, *s, x, y, z, small=True, smile=.82, **kw))
    gone = b.a(3) - .2
    # the setting: a French flag, a schoolbook, a newspaper
    flag = [Part("pole", limb([(400, 60), (400, 400)], 14), fill=INK, stroke=0)] + [Part(f"band{i}", rect(408 + 76 * i, 80, 76, 150), fill=c, stroke=OUTLINE) for i, c in enumerate((INDIGO, SHELL, RED))]
    book = [Part("l", poly([(960, 130), (800, 96), (800, 320), (960, 354)]), fill=SHELL, stroke=OUTLINE, details=[(line((822, 150 + 36 * i), (938, 174 + 36 * i)), DETAIL, INK) for i in range(4)]), Part("r", poly([(960, 130), (1120, 96), (1120, 320), (960, 354)]), fill=SHELL, stroke=OUTLINE, details=[(line((982, 174 + 36 * i), (1098, 150 + 36 * i)), DETAIL, INK) for i in range(4)])]
    news = [Part("paper", affinity.rotate(rect(1340, 80, 230, 290), 4), fill=SHELL, stroke=OUTLINE, details=[(affinity.rotate(rect(1364, 106, 182, 40), 4, origin=(1455, 225)), 0, INK), (affinity.rotate(rect(1364, 170, 82, 90), 4, origin=(1455, 225)), 0, INK_L)] + [(affinity.rotate(line((1462, 176 + 26 * i), (1546, 176 + 26 * i)), 4, origin=(1455, 225)), DETAIL, INK) for i in range(4)] + [(affinity.rotate(line((1364, 286 + 26 * i), (1546, 286 + 26 * i)), 4, origin=(1455, 225)), DETAIL, INK) for i in range(3)])]
    for name, ps, t in (("flag", flag, b.w(2, "French")), ("book", book, b.w(2, "new schools")), ("news", news, b.w(2, "Vietnamese"))):
        x0, y0, x1, y1 = unary_union([p.shape for p in ps]).bounds
        b.cels(name, lambda q, t=t: pop(q, t), lambda s, ps=ps, o=((x0 + x1) / 2, y1): scaled(ps, s, o), t, gone)
    b.label("when", b.w(3, "thirties"))
    b.ev("white smile opens", white, chose, chose + .7)
    b.ev("flag, book, newspaper", b.w(2, "French"), b.w(2, "new schools"), b.w(2, "Vietnamese"))
    b.ev("they leave", gone)


def b22(b):
    ps = B.dusk()
    b.still("sky", pick(ps, "sky"))
    eve = b.w(4, "every evening")
    stars = [(150, 230), (520, 190), (660, 110), (1130, 90), (1290, 200), (1560, 130), (1760, 220), (980, 170), (1420, 70)]
    for i, (x, y) in enumerate(stars):
        b.still(f"star{i}", [Part("star", sparkle(x, y, 15).shape, fill=SHELL, stroke=0)], **{"in": round(2.0 + i * 1.5, 2)})
    b.still("moon", [Part("moon", ellipse(1640, 300, 64, 64).difference(ellipse(1670, 278, 58, 58)), fill=SHELL, stroke=0)], pad=100, path=[[1.0, 0, 260], [b.a(5), 0, -60]])
    b.still("land", pick(ps, "hills", "ground"))
    b.cels("woman", lambda t: ((0, 0), (7, 1), (0, 0), (-4, -2))[turn(t, 3) % 4] if t % 5.2 < 3.6 and t < b.a(5) + .8 else (16, 20), lambda s: pick(B.dusk(*s), "stool", "woman"))
    b.still("logs", pick(ps, "log"))
    b.cels("fire", lambda t: turn(t, 6) % 4, lambda v: flick(pick(ps, "fl", "fr", "fm", "fi"), v))
    b.cels("sparks", lambda t: turn(t, 5) % 6, lambda v: [free("sparks", *[(ellipse(1280 + dx + 6 * math.sin(v + i), 700 - ((v * 26 + 52 * i) % 156), 4, 4), 0, OCHRE) for i, dx in enumerate((-18, 10, 26))])])
    b.label("where", b.w(2, "mountains"))
    b.push(1.16, (900, 640))
    b.ev("fire burns all through", 0)
    b.ev("moon starts to rise", 1.0)


def b23(b):
    for x, side in ((500, "l"), (1420, "r")):
        b.still(f"bust_{side}", place(bust(), x, 510, 1.62))
    bl, up, bel, wh, mod = b.a(2), b.a(3), b.a(4), b.a(5), b.a(6)
    m = mod + .35
    sheet, back = b.cut(b.w(5, "child") - .1), b.cut(mod - .1)
    def left(s):
        kw = dict(style="waves") if s[4] else {}
        return face(WHITE, *s[:4], 500, 510, 1.62, **kw)
    b.cels("left", lambda t: (1, "shut" if blink(t, 1.5) else "open", 12 if bl + .5 < t < wh else 0, -3 if t > m + .2 else 0, t > m), left)
    def right(t):
        nod = 3 if up < t < bel else -3 if bel < t < wh else 0
        return (1, "smile" if up < t < wh else "shut" if blink(t, .3) else "open", -12 if wh + .4 < t < mod else 0, nod)
    b.cels("right", right, lambda s: face(BLACK, *s, 1420, 510, 1.62))
    glint(b, "gl", [(1350, 740), (1430, 760), (1500, 735)], b.w(2, "beautiful"), 38)
    glint(b, "gw", [(440, 740), (540, 740)], b.w(6, "modern"), 38)
    # what white teeth brought to mind
    b.still("sheet", [Part("sheet", rect(-10, -10, W + 20, H + 20), fill=PAPER, stroke=0)], **{"in": sheet, "out": back})
    for name, x in (("child", 70), ("spirit", 680), ("dog", 1290)):
        t = sheet if name == "child" else b.w(5, name)
        frame_ = rect(x, 240, 560, 600)
        if name == "child":
            art = face(WHITE, 1, x=x + 280, y=545, k=1.12, style="bob", small=True, smile=.8)
        elif name == "spirit":
            art = [Part(f"u{i}", A.tooth(x + 280 + (i - 2) * 96, 285, 88, 265 - 20 * abs(i - 2)), fill=SHELL, stroke=OUTLINE) for i in range(5)] + [Part(f"l{i}", A.tooth(x + 280 + (i - 2) * 82, 800, 74, 170 - 14 * abs(i - 2), True), fill=SHELL, stroke=OUTLINE) for i in range(5)]
        else:
            art = scaled(place(drop(B.dog(1.0), "ground", "tail", "body", "chest", "leg", "hind"), 0, 0, 1), .86, (0, 0))
            x0, y0, x1, y1 = unary_union([p.shape for p in art]).bounds
            art = moved(art, x + 280 - (x0 + x1) / 2, 540 - (y0 + y1) / 2)
        cell = [Part("cell", frame_, fill=INDIGO if name == "spirit" else OCHRE_L if name == "child" else PAPER, stroke=OUTLINE)] + art
        b.cels(f"c_{name}", lambda q, t=t: pop(q, t), lambda k, cell=cell, x=x: scaled(cell, 1 - (1 - k) * .3, (x + 280, 540)), t, back)
    b.push(1.04, (960, 560))
    b.ev("child, spirit, dog pictures", *[b.w(5, q) for q in ("child", "spirit", "dog")])
    b.ev("cut to pictures", sheet)
    b.ev("cut back to two faces", back)
    b.ev("white smile turns modern", m)


def b24(b):
    ps = B.mirror()
    b.still("table", pick(ps, "table", "stand", "rim", "glass"), pad=60)
    b.cels("shine", lambda t: min(6, max(0, turn(t - 1.2, 8))) if t < 6 else min(6, max(0, turn(t - 6.4, 8))), lambda k: [Part("sh", affinity.translate(limb([(470, 560), (640, 300)], 16), 40 * k, 0).intersection(ellipse(620, 420, 262, 262)), fill=SHELL, stroke=0)] if 0 < k < 6 else [free("none", (ellipse(620, 420, .5, .5), 0, INDIGO_L))])
    f, h, t_ = b.w(1, "face"), b.w(1, "hair"), b.w(1, "teeth")
    for name, ids, when in (("comb", ("comb",), h), ("brush", ("tb_", "bristles"), t_), ("stick", ("ls_",), f)):
        b.cels(name, lambda q, when=when: (0, 1, 2, 1, 0)[min(4, max(0, turn(q - when, 9)))], lambda s, ids=ids: moved(pick(ps, *ids), 0, -18 * s))
    hand = [[0, 760, -60], [1.2, 760, -60], [2.4, 190, -20], [f - .2, 190, -20], [f + .1, 60, -10], [t_ + .4, 60, -10], [b.a(2), -40, -40], [b.w(2, "explaining"), -330, 40], [b.w(2, "hundred"), 10, -10], [round(b.len, 2), 0, 0]]
    ps = drop(ps, "sleeve") + [Part("sleeve", poly([(1730, 520), (1960, 430), (2500, 330), (2500, 760), (1960, 720), (1790, 750)]), fill=INDIGO, stroke=OUTLINE)]
    b.still("hand", pick(ps, "finger", "hand", "thumb", "sleeve"), pad=600, path=[[round(p[0], 2), p[1], p[2]] for p in hand])
    b.push(1.05, (1000, 620))
    b.ev("lipstick, comb, brush hop", f, h, t_)
    b.ev("hand comes in", 1.2)
    b.ev("hand over lipstick", b.w(2, "explaining"))


def build(job):
    data = job
    b = Beat(data)
    try:
        globals()[f"b{b.n:02d}"](b)
    except Exception:
        import traceback
        print("FAILED", b.n, traceback.format_exc().splitlines()[-5:], file=sys.stderr, flush=True)
        return None
    return b.data() | {"events": b.events}


if __name__ == "__main__":
    timing = json.load(open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "data/teeth_timing.json"), encoding="utf-8"))
    want = [int(x) for x in sys.argv[2:]]
    os.makedirs(os.path.join(ROOT, "frames/teeth/anim"), exist_ok=True)
    jobs = [x for x in timing["beats"] if not want or x["beat"] in want]
    out = os.path.join(ROOT, "data/teeth_beats.json")
    old = {x["id"]: x for x in json.load(open(out, encoding="utf-8"))} if os.path.exists(out) else {}
    heard = []
    with Pool(4) as pool:
        for x in pool.imap_unordered(build, jobs, chunksize=1):
            if x is None:
                continue
            heard.append(x.pop("events"))
            old[x["id"]] = x
            print(x["id"], x["duration_sec"], flush=True)
    if not want:
        with open(os.path.join(ROOT, "data/teeth_cues.csv"), "w", encoding="utf-8") as f:
            f.write("seconds,scene,what\n" + "".join(f'{t},{n},"{w}"\n' for t, n, w in sorted(e for h in heard for e in h)))
    json.dump([old[k] for k in sorted(old)], open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
