"""Moves the betel scenes to the recorded narration.

    python3 illustration/beat_betel_anim.py <timing.json> [scene numbers]

Writes the drawings to frames/betel/anim/, the timed scenes to data/betel_beats.json, and on a full run
data/betel_cues.csv (movement times for the sound) and data/betel_frames.json (clip lengths for build_draft.py).
"""
import json
import math
import os
import sys
import traceback
from multiprocessing import Pool

from shapely import affinity
from shapely.ops import unary_union

import beat_betel as A
import beat_betel_more as B
from beat_teeth_anim import FPS, Beat, drop, moved, pick, pop, question, scaled
from beat_teeth_anim import turn as ticks
from betel import (LEAF, LEAF_L, areca_wedge, areca_whole, leaf, lime_dab, open_hand, open_mix, parcel, pile, pinch,
                   pointing_hand, tray, turn, upto)
from smiles import head
from svgkit import (DETAIL, H, INDIGO, INDIGO_L, INK, INK_L, OCHRE, OCHRE_L, OUTLINE, PAPER, RED, ROOT, SHELL, W, Part, blob,
                    curve, ellipse, limb, line, place, poly, rect)

HOME = "betel/anim"
free = B.free
FRUIT = LEAF_L


class Betel(Beat):
    home, stem, key = HOME, "BetelMove", "Betel"
    known = {s["id"]: {x["id"]: x for x in s["labels"]} for s in json.load(open(os.path.join(ROOT, "data/betel_scenes.json"), encoding="utf-8"))}


# ---------- helpers ----------

def step(t, a, z, n):
    """0 before a, then 1 to n in even steps, n from z on."""
    return 0 if t < a else min(n, int((t - a) / (z - a) * n + 1e-6) + 1)


def mix(a, b, k):
    return a + (b - a) * k


def smooth(k):
    return k * k * (3 - 2 * k)


def keys(*ks):
    return [[round(t, 2), x, y] for t, x, y in ks]


def in_palms(gift, x, y, k, tilt=0, flip=False):
    """The gift alone, where offering() would lay it."""
    g = turn(place(turn(gift, -90 - tilt), 0, -90, 1.3), 90 + tilt)
    return place(g, x, y, k, flip=flip)


def wall(b, colour=OCHRE_L, **kw):
    b.still("wall", [Part("wall", rect(-20, -20, W + 40, H + 40), fill=colour, stroke=0)], **kw)


def table(y, fill=OCHRE, pid="table"):
    return Part(pid, rect(-20, y, W + 40, H), fill=fill)


def writing(b, name, t0, t1, out, upright, sleeve=SHELL):
    """Lines of writing appear under a brush or a pen. Loose strokes, no real letters."""
    b.still(name + "_desk", [Part("desk", rect(-20, -20, W + 40, H + 40), fill=OCHRE, stroke=0), Part("sheet", rect(420, 130, 1080, 820), fill=SHELL)], **{"in": t0}, out=out)
    marks = []
    for r in range(6):
        n = 9 if upright else 15
        for i in range(n):
            j, side = (i * 7 + r * 5) % 4, (-1) ** i
            if upright:  # a loose running hand, top to bottom, right to left
                x, y = 1390 - 166 * r, 210 + 74 * i
                marks.append((x, y, line((x, y), (x + side * (10 + 5 * j), y + 16), (x - side * (14 + 3 * j), y + 36), (x + side * 8, y + 54), smooth=True)))
            else:
                x, y = 520 + (58 if r % 3 != 2 else 46) * i, 250 + 120 * r
                marks.append((x, y, line((x, y + 10), (x + 10, y - 16 - 6 * j), (x + 20, y + 14), (x + 32, y - 8), (x + 42, y + 12), smooth=True)))
    n, a = len(marks), t0 + .4
    b.cels(name + "_ink", lambda t: step(t, a, t1, n), lambda k: [free("ink", *[(m[2], OUTLINE, INK) for m in marks[:k]])], t0, out)
    if upright:
        tool = [Part("shaft", limb([(12, -44), (150, -470)], 22, 26), fill=OCHRE_L), Part("tip", blob([(0, 0, 1), (-14, -40), (-4, -64, 1), (26, -56, 1), (22, -28)]), fill=INK)]
    else:  # a dip pen: wooden holder, metal collar, split steel nib
        nib = turn([Part("tip", blob([(0, 0, 1), (-7, -26), (-15, -58), (-11, -92, 1), (11, -92, 1), (15, -58), (7, -26)]), fill=INDIGO_L, details=[(line((0, -6), (0, -54)), DETAIL, INK), (ellipse(0, -58, 4, 5), 0, INK)])], 18)
        tool = nib + [Part("shaft", limb([(43, -132), (150, -470)], 24, 18), fill=OCHRE), Part("collar", limb([(27, -84), (45, -138)], 24, 26), fill=INK_L)]
    back, front = pinch(0, 0)
    for p in front:
        if p.id == "sleeve_r":
            p.shape, p.fill = poly([(262, 436), (478, 326), (2700, 2900), (2100, 3300)]), sleeve
    path = [[round(a + (t1 - a) * i / n, 2), marks[i][0] + 10, marks[i][1] + 10] for i in range(0, n, 3 if upright else 5)]
    b.still(name + "_brush", place(back, 62, -185, .62) + tool + place(front, 62, -185, .62), pad=1500, **{"in": t0}, out=out, path=[[t0, path[0][1] + 60, path[0][2] + 60]] + path + [[round(t1 + .1, 2), marks[-1][0] + 40, marks[-1][1] + 20]])


# ---------- the scenes ----------

def b01(b):
    wall(b)
    x, y, k = 560, 560, .86
    path = keys((0, -150, 0), (1.5, 0, 0))
    b.still("hands", A.offering(x, y, k, gift=[]), pad=300, path=path)
    o, c = b.w(2, "Inside") - .1, b.z(2) + .1

    def gift(s):
        """The parcel unfolds into one flat leaf with lime and wedges of nut on it."""
        up, hop = s
        body, tip = parcel()
        if up == 0:
            ps = [body, tip]
        elif up == 1:
            ps = [body] + [p.moved(lambda g: affinity.rotate(affinity.scale(g, 1, .8, origin=(0, -110)), -16, origin=(150, -100))) for p in [tip]]
        else:
            wide = (.55, .85, 1)[up - 2]
            ps = turn([p.moved(lambda g: affinity.scale(g, wide, 1, origin=(0, 0))) for p in open_mix()], -52)
        return moved(in_palms(ps, x, y, k), 0, -hop)
    b.cels("parcel", lambda t: (step(t, o, o + .4, 4) if t < c else 4 - step(t, c, c + .4, 4), 0), gift, 0, pad=300, path=path)
    up = 4.25
    b.still("palm", A.refusing(1440, 700, .84, 8), path=keys((0, 0, 1000), (up, 0, 1000), (up + .65, 0, 0)), pad=100)
    b.push(1.05, (960, 560))
    b.ev("parcel held out", 0)
    b.ev("parcel opens", o)
    b.ev("parcel closes", c)
    b.ev("palm starts to rise", up)
    b.ev("palm up", up + .65)


def b02(b):
    wall(b)
    w = b.w(2, "refusing this")
    d = b.w(2, "a deadly")
    down = keys((0, 0, 0), (d, 0, 0), (d + 1.1, -150, 130))
    # a small shake of the palm on "no", then everything holds still
    no = b.w(1, "say no")
    b.still("hands", A.offering(430, 705, .68, 12, gift=[]), pad=300, path=down)
    b.still("parcel", in_palms(parcel(), 430, 705, .68, 12), pad=300, path=down)
    b.still("palm", A.refusing(1330, 690, 1.08, 5), pad=300, path=keys((0, 60, 0), (.5, 0, 0), (no, 0, 0), (no + .15, -34, 0), (no + .32, 26, 0), (b.z(1) - .02, 0, 0), (w, 0, 0), (w + .5, -110, 0)))
    b.label("where", b.w(2, "Indonesia"))
    b.push(1.06, (1000, 560), 2.6, d + 1.1)
    b.ev("palm shakes", no)
    b.ev("palm pushes forward", w)
    b.ev("hands start to lower", d)


def b03(b):
    cut = b.cut(b.a(2) - .3)
    wall(b, out=cut)
    b.still("giver", A.offering(470, 560, .72, gift=[]), pad=200, out=cut)
    b.still("taker", place(A.offering(0, 0, .72, gift=[], sleeve=INK_L), 1450, 560, flip=True), pad=200, out=cut)
    g = .75
    b.still("gift", in_palms(parcel(), 470, 560, .72), pad=200, out=cut, path=keys((0, 0, 0), (g, 0, 0), (g + .45, 440, -90), (g + .9, 890, 0)))
    ps = B.feast()
    b.still("house", pick(ps, "beam", "post", "stone", "floor", "mat"), **{"in": cut})
    q = b.w(3, "quarrel")
    for i, d in ((0, -26), (1, 0), (2, 26)):
        sway = keys((cut, 0, 0), (q, 0, 0), (q + .25, d, 0), (q + .8, d, 0)) if d else keys((cut, 0, 0), (q - .1, 0, 0), (q + .1, -14, 0), (q + .35, 14, 0), (q + .6, 0, 0))
        b.still(f"man{i}", pick(ps, f"m{i}_"), pad=200, **{"in": cut}, path=sway)
    a, z = b.w(2, "each man"), b.z(2)
    for i in range(3):
        t = a + (z - a) * i / 2.4
        st = pick(ps, f"s{i}_")
        st = [p for p in st if "gap" not in p.id]
        x0, _, x1, y1 = unary_union([p.shape for p in st]).bounds
        e = cut + .55 + .45 * i
        plate = [p for p in st if "plate" in p.id]
        b.cels(f"plate{i}", lambda q_, e=e: pop(q_, e), lambda s, plate=plate, o=((x0 + x1) / 2, y1): scaled(plate, s, o), e)
        b.ev("plate lands", e + .1)
        b.cels(f"stack{i}", lambda q_, t=t: pop(q_, t), lambda s, st=st, o=((x0 + x1) / 2, y1): scaled(st, s, o), t)
        b.ev("stack lands", t + .1)
    s = b.w(3, "One piece")
    gap = [p for p in ps if p.id == "s1_gap"]
    b.cels("gap", lambda t: ticks(t - s, 3) % 2 if t < s + 1.6 else 0, lambda v: scaled(gap, 1 + .07 * v, (968, 745)), s)
    b.label("short", s + .25, x=1172)
    b.label("where", b.w(2, "Vietnam"))
    b.push(1.14, (960, 800), s - .2, b.len, 1.0, cut)
    b.ev("parcel passes to the other hands", g)
    b.ev("parcel lands in the other hands", g + .9)
    b.ev("cut to feast", cut)
    b.ev("gap shows", s)
    b.ev("men shift", q)


def b04(b):
    b.cels("parcel", lambda t: round(7 * math.sin(2 * math.pi * t / 3.6)), lambda d: turn(place(parcel(), 960, 540, .8), d, (960, 540)), pad=0)
    b.push(2.5, (960, 540), .1, b.z(1) + .3)
    b.ev("parcel starts turning", 0)
    b.ev("parcel starts to fill the frame", .1)


def b05(b):
    ps = A.three_parts()
    arrow = pick(ps, "arrow")
    pc = pick(ps, "parcel")
    l, n, m = b.w(2, "leaf"), b.w(2, "a nut"), b.w(2, "lime")
    chew = b.w(4, "chew")
    spit = b.w(4, "spit")

    def squash(s):
        sx, sy = ((1, 1), (1.07, .88), (1.02, .96), (.95, 1.06))[s]
        return [p.moved(lambda g: affinity.scale(g, sx, sy, origin=(235, 700))) for p in pc]
    hop = b.w(1, "betel")
    b.cels("parcel", lambda t: (1, 3, 0)[min(2, ticks(t - hop, 10))] if t >= hop and t < hop + .3 else (0, 1, 2, 3, 2)[ticks(t - chew, 8) % 5] if chew < t < spit - .1 else 0, squash, pad=800, path=keys((0, 725, 0), (l - 1.15, 725, 0), (l - .55, 0, 0)))
    b.ev("parcel slides aside", l - 1.15)
    b.still("arrow", arrow, wipe={"from": 440, "to": 530, "start": l - .5, "end": l - .1}, **{"in": l - .5})
    groups = (("leafs", ("leaf",), (690, 690), l), ("vine", ("plant_",), (690, 440), b.w(2, "vine")), ("nuts", ("areca", "nut"), (1170, 700), n), ("palm", ("palm_",), (1170, 530), b.w(2, "palm")), ("dab", ("dab",), (1650, 760), m), ("pot", ("pot",), (1650, 470), m + .35))
    for name, ids, o, t in groups:
        b.cels(name, lambda q, t=t: pop(q, t), lambda s, ids=ids, o=o: scaled(pick(ps, *ids), s, o), t)
    b.label("leaf", l + .2)
    b.label("nut", n + .2)
    b.label("lime", b.w(3, "chalky"))
    c = b.w(3, "chalky")
    b.cels("dab2", lambda t: (0, 1, 2, 1, 0)[min(4, ticks(t - c, 9))], lambda s: scaled(pick(ps, "dab"), 1 + .06 * s, (1650, 760)), c)
    pot = place(B.spittoon(), 235, 872, .78)
    b.cels("spittoon", lambda t: pop(t, spit - .25), lambda s: scaled(pot, s, (235, 970)), spit - .25)
    b.push(1.03, (960, 560))
    b.ev("parcel opens", l - .5)
    b.ev("leaf lands", l + .1)
    b.ev("vine appears", b.w(2, "vine") + .1)
    b.ev("nut lands", n + .1)
    b.ev("palm tree appears", b.w(2, "palm") + .1)
    b.ev("lime lands", m + .1)
    b.ev("parcel is squeezed, as if chewed", chew)
    b.ev("brass pot lands", spit - .15)


def b06(b):
    c0, cut = b.cut(b.a(2) - .35), b.cut(b.a(3) - .35)
    wall(b, out=c0)
    k0 = b.w(1, "drug")
    b.cels("nut", lambda t: (0, 1, 2, 1, 0)[min(4, max(0, ticks(t - k0, 8)))], lambda s: place(turn(areca_wedge(), 10), 960, 540, 2.3 + .07 * s), 0, c0)
    writing(b, "letter", c0, cut - .1, cut, False, INK_L)
    ps = B.warm_chest()
    b.still("bed", pick(ps, "bed", "under"), **{"in": cut})
    wake = b.w(3, "nerves")
    jolt = keys((cut, 0, 0), (wake, 0, 0), (wake + .15, 0, -20), (wake + .4, 0, 0), (wake + .55, 0, -10), (wake + .8, 0, 0))
    top = pick(ps, "man_body")[0]
    top.shape = unary_union([top.shape, rect(820 - 211, -400, 422, 420)])
    b.still("body", [top], pad=300, **{"in": cut}, path=jolt)
    warm = b.w(4, "chest")
    far = b.z(4) + .2
    edge = lambda r: blob([(820 + r * (1 + .10 * math.sin(3 * a + 1)) * math.cos(a), 300 + r * (1.05 + .10 * math.sin(2 * a)) * math.sin(a)) for a in [2 * math.pi * i / 14 for i in range(14)]])
    inside = top.shape.buffer(-7)
    gone = b.a(5) + .2

    def glow(n):
        """Warmth in flat steps: one patch that widens, turns paler as it spreads, and is gone."""
        if n > 9:
            return [free("none", (line((820, 300), (821, 300)), DETAIL, INDIGO_L))]
        return [Part("g0", edge(34 + 19 * n).intersection(inside), fill=OCHRE if n < 7 else OCHRE_L, stroke=0)]
    b.cels("glow", lambda t: step(t, warm, far, 6) if t < gone else 6 + step(t, gone, gone + .8, 4), glow, warm)
    b.still("legs", [p for p in pick(ps, "man_") if p.id != "man_body"], **{"in": cut})

    def hands(s):
        out = []
        for side in (-1, 1):
            out += [p.moved(lambda g: affinity.rotate(g, side * 9 * s, origin=(820 + side * 300, 600))) for p in pick(ps, f"h{side}")]
        return out
    b.cels("hands", lambda t: (0, 1, 0, 1, 0, 1, 0)[min(6, max(0, ticks(t - wake, 9)))], hands, cut)
    arms = pick(ps, "arm")
    for p in arms:
        side = -1 if "-1" in p.id else 1
        p.shape = unary_union([p.shape, limb([(820 + side * 196, -400), (820 + side * 196, -60)], 146, 146)])
    b.still("arms", arms, pad=300, **{"in": cut}, path=jolt)
    b.still("pot", drop(pick(ps, "sp_"), "sp_rim") + pick(ps, "sp_rim"), **{"in": cut})
    red = b.w(5, "red")
    cx, cy = 1500, 824 - 140 * 1.15
    b.cels("red", lambda t: step(t, red - .6, red + .3, 6), lambda s: [Part("pool", ellipse(cx, cy + 4, 20 + 17 * s, 3 + 2.7 * s), fill=RED, stroke=0, details=[(line((cx - 60, cy + 6), (cx - 10, cy + 10), (cx + 30, cy + 7), smooth=True), DETAIL, INK)] if s > 4 else [])], red - .6)
    b.label("y", b.w(2, "eighteen"))
    b.push(1.10, (1350, 700), b.a(5) - .2, b.len - .3, 1.0, cut)
    b.ev("nut pulses", k0)
    b.ev("cut to the writing", c0)
    b.ev("pen starts writing", c0 + .4)
    b.ev("cut to the man", cut)
    b.ev("fingers and shoulders jump", wake)
    b.ev("warmth starts to spread", warm)
    b.ev("red starts to fill the brass pot", red - .6)


def b07(b):
    tbl = table(800, OCHRE_L)
    b.still("table", [tbl])
    g0 = .5
    g1 = b.w(1, "cause")
    def shadow(s):
        k = mix(.55, 2.0, smooth(s / 24))
        x, y = mix(620, 1010, smooth(s / 24)), mix(690, 420, smooth(s / 24))
        return [Part("shadow", unary_union([ellipse(590, 810, 90, 12), B.tall_shape(x, y, k)]).convex_hull, fill=INK_L, stroke=0)]
    back = b.a(2)
    b.cels("shadow", lambda t: max(0, step(t, g0, g1 + .5, 24) - (step(t, back, back + .9, 5) if t > back else 0)), shadow)
    b.cels("nut", lambda t: (0, -5, 0, 5)[ticks(t - .3, 5) % 4] if t < g1 else 0, lambda d: turn(place(areca_wedge(), 560, 670, .9), d, (560, 805)))
    b.label("a", b.w(1, "hard"))
    b.label("c", b.w(1, "cause"))
    b.ev("shadow starts growing", g0)
    b.ev("shadow at its largest", g1 + .5)
    b.ev("shadow draws back a little", back)


def b08(b):
    c1, c2, c3 = b.cut(b.a(2) - .4), b.cut(b.a(4) - .3), b.cut(b.w(4, "described") - .15)
    # the question: a palm, on its own
    b.still("wall", [A.WALL], out=c1)
    b.still("palm0", A.refusing(820, 700, 1.0, 4), pad=200, out=c1, path=keys((0, 0, 900), (.1, 0, 900), (.75, 0, 0), (2.6, 0, 0), (2.8, -24, 0), (3.0, 20, 0), (3.2, 0, 0)))
    question(b, b.w(1, "insult"), c1, x=1290, y=330)
    # a tray for everyone: two guests take a parcel each, a third says no
    b.still("wall1", [A.WALL, table(830)], **{"in": c1}, out=c2)
    no = b.w(3, "no")
    away = b.w(3, "the host")
    tp = keys((c1, -1100, 0), (c1 + .1, -1100, 0), (c1 + .8, 0, 0), (away, 0, 0), (away + .9, -420, 0))
    cx, cy, k = 700, 830, 1.25
    under, over = B.grip(cx - 224 * k - 26, cy - 30, INDIGO, True)
    under, over = place(under, 0, 0, 1), place(over, 0, 0, 1)
    heap = place(tray("t", empty=True), cx, cy, k)
    # fresh leaves and cut nut, not a ready-made quid: how it is folded differs from place to place
    spots = [(cx - 172, cy - 112, 162), (cx - 104, cy - 116, 176), (cx - 24, cy - 108, 190), (cx + 60, cy - 92, 204)]
    nuts = [(cx + 128, cy - 54, -14), (cx + 176, cy - 92, 4), (cx + 222, cy - 52, 18)]
    times = [b.w(2, "much"), b.w(2, "sharing"), b.w(2, "everyday")]
    got = [3, 2, 1]
    b.still("under", under, pad=1200, **{"in": c1}, out=c2, path=tp)
    bowl_back, bowl_front = pick(heap, "t_hollow"), [p for p in heap if "hollow" not in p.id]
    b.still("bowl_back", bowl_back, pad=1200, **{"in": c1}, out=c2, path=tp)

    def gifts(gone):
        out = []
        for i, (x, y, d) in enumerate(spots):
            if i not in gone:
                out += place(turn(leaf(f"p{i}"), d), x, y, .50, stroke=DETAIL)
        for i, (x, y, d) in enumerate(nuts):
            if i >= len(gone):
                out += place(turn(areca_wedge(f"n{i}"), d), x, y, .44, stroke=DETAIL)
        return out
    grab = [t + .45 for t in times]
    b.cels("gifts", lambda t: tuple(g for g, t_ in zip(got, grab) if t >= t_ - .01), gifts, c1, c2, pad=1200, path=tp)
    b.still("bowl", bowl_front, pad=1200, **{"in": c1}, out=c2, path=tp)
    b.still("over", over, pad=1200, **{"in": c1}, out=c2, path=tp)
    for i, (g, t, slv) in enumerate(zip(got, times, (INK_L, OCHRE, SHELL))):
        x, y = cx + 20, cy - 150
        hx, hy = x + 200, y + (40, 74, 50)[i]
        p = keys((c1, 1750, -60), (t - .1, 1750, -60), (t + .45, 0, 0), (t + .6, 0, 0), (t + 1.25, 1750, -80))
        b.still(f"guest{i}", place(turn(open_hand(f"g{i}", thumb=.5, sleeve=slv, arm=3400), -90), hx, hy, .5), pad=1850, **{"in": c1}, out=c2, path=p)
        # the leaf and its nut lie on the palm once taken
        b.still(f"taken{i}", place(turn(leaf("tk"), 70), hx - 40, hy - 6, .46) + place(turn(areca_wedge("tn"), 24), hx - 34, hy - 8, .40, stroke=DETAIL), pad=1850, **{"in": round(t + .45, 2)}, hardIn=True, out=c2, path=p)
        b.ev("hand takes a parcel", t + .45)
    b.still("palm", A.refusing(1500, 720, .86, 5), **{"in": c1}, out=c2, pad=100, path=keys((c1, 0, 1000), (no - .5, 0, 1000), (no + .1, 0, 0)))
    # the traveller writes it down
    writing(b, "scroll", c2, c3 - .1, c3, True, INK_L)
    # Java
    ps = A.java()
    b.still("floor", pick(ps, "floor", "mat"), **{"in": c3})
    b.still("host", pick(ps, "host_body", "host_foot", "host_wrap", "host_l"), **{"in": c3})
    gin = b.w(4, "today")
    guest = pick(ps, "guest_")
    for p in guest:
        if p.id == "guest_body":
            p.shape = unary_union([p.shape, rect(p.shape.bounds[0], -400, p.shape.bounds[2] - p.shape.bounds[0], 420)])
    gp = keys((c3, -1050, 0), (gin - .5, -1050, 0), (gin + .5, 0, 0))
    b.still("guest", guest, pad=1100, **{"in": c3}, path=gp)
    set_ = b.w(5, "areca")
    ap = keys((c3, 90, -560), (set_ - .75, 90, -560), (set_, 0, 0))
    arm = pick(ps, "host_arm_r")[0]
    hx = 1600

    def reach(s):
        """The host's arm, hand and tray together: raised against the chest, then down on the mat."""
        q = 1 - s / 7
        dx, dy = 170 * q, -250 * q
        mv = lambda g: affinity.translate(g, dx, dy)
        a = A.sleeve("host_arm_r", [(hx - 196, -60), (hx - 268 + 30 * q, 330 - 60 * q), (hx - 262 + 40 * q, 430 - 130 * q), (A.HOST_WRIST[0] + dx, A.HOST_WRIST[1] + dy)], 146, 128, INDIGO)
        return [p.moved(mv) for p in pick(ps, "hand_under") + pick(ps, "tray") + pick(ps, "hand_over")] + [a]
    b.cels("reach", lambda t: step(t, set_ - .7, set_, 7), reach, c3)
    b.label("when", c3)
    b.push(1.04, (960, 700), c3, None, 1.0, c3)
    b.ev("palm up", .75)
    b.ev("cut to the shared tray", c1)
    b.ev("shared tray slides in", c1 + .1)
    b.ev("palm up again", no + .1)
    b.ev("shared tray slides away", away)
    b.ev("cut to the writing", c2)
    b.ev("brush starts writing", c2 + .4)
    b.ev("cut to Java", c3)
    b.ev("guest sits down", gin + .5)
    b.ev("tray set down", set_)


def b09(b):
    cut = b.cut(b.a(2) - .3)
    wall(b, out=cut)
    k = .66
    gx, tx, y = 430, 1490, 560
    b.still("giver", A.offering(gx, y, k, gift=[]), pad=200, out=cut, path=keys((0, -60, 0), (.9, 0, 0)))
    b.still("taker", place(A.offering(0, 0, k, gift=[], sleeve=INK_L), tx, y, flip=True), pad=200, out=cut, path=keys((0, 60, 0), (.9, 0, 0)))
    give = b.w(1, "taking")
    land = give + 1.0
    b.still("gift", in_palms(B.quid(), gx, y, k), pad=300, out=cut, path=keys((0, -60, 0), (.9, 0, 0), (give, 0, 0), (give + .5, 450, -120), (land, 905, 0)))
    st, ob = b.w(1, "started"), b.w(1, "small")
    pts = lambda sag: [(300, 700), (560, 700 + sag * .7), (960, 700 + sag), (1360, 700 + sag * .7), (1620, 700)]
    full = curve(pts(170), step=8)

    def bond(s):
        n, sag = s
        g = curve(pts(sag), step=8)
        return [free("bond", (line(*g[:max(2, len(g) * n // 12)]), OUTLINE, RED))]
    b.cels("bond", lambda t: (step(t, st, st + .9, 12), 170 if t < ob else mix(170, 60, smooth(step(t, ob, ob + .7, 6) / 6))), bond, st, cut)
    b.label("a", st + .9, cut, x=750, y=100)
    # split frame: the bond above, the refusal below
    b.still("split", B.within([Part("wall_t", rect(-20, -20, W + 40, H / 2 + 20), fill=OCHRE_L, stroke=0), Part("wall_b", rect(-20, H / 2, W + 40, H / 2 + 20), fill=INDIGO_L, stroke=0)], -20, H + 20), **{"in": cut})
    ps = B.thread()
    b.still("top", [p for p in ps if not p.id.startswith(("wall", "r_", "bond", "dropped", "divide", "t_quid"))] + in_palms(B.quid("tq"), 1520, 270, .46), **{"in": cut})
    b.still("bond2", pick(ps, "bond"), **{"in": cut})
    b.still("low", [p for p in pick(ps, "r_") if not p.id.startswith("r_no")], pad=800, **{"in": cut}, path=keys((cut, -700, 0), (cut + .1, -700, 0), (cut + .9, 0, 0)))
    no = b.w(2, "refused") - .2
    half = H / 2
    palm = place(A.refusing(1500, half + 320, .46, 6), prefix="r_")
    b.still("palm", palm, **{"in": cut}, pad=600, path=keys((cut, 0, 520), (no - .45, 0, 520), (no, 0, 0)))
    hang = [(270, 350), (440, 400), (700, 440), (820, 440), (900, 435), (980, 425), (1080, 400), (1180, 360), (1290, 320)]
    fall = [(270, 350), (440, 455), (700, 470), (820, 400), (760, 350), (700, 400), (800, 480), (1080, 440), (1200, 480)]

    def string(s):
        q = smooth(s / 6)
        return [free("dropped", (line(*[(mix(a[0], c[0], q), half + mix(a[1], c[1], q)) for a, c in zip(hang, fall)], smooth=True), OUTLINE, RED))]
    b.cels("string", lambda t: step(t, no, no + .6, 6), string, cut + .9)
    b.still("divide", pick(ps, "divide"), **{"in": cut})
    b.label("a", cut, id="a2")
    b.label("r", b.w(2, "cold"))
    b.ev("roll passes across", give)
    b.ev("roll lands in the other hands", land)
    b.ev("thread joins the hands", st)
    b.ev("thread pulls tight", ob)
    b.ev("cut to split picture", cut)
    b.ev("hands hold out a roll", cut + .9)
    b.ev("palm up", no)
    b.ev("thread drops", no)


def b10(b):
    ps = B.just_the_leaf()
    b.still("box", drop(ps, "hand_r", "thumb_r", "sleeve_r", "held_", "host"))
    at = lambda g: affinity.translate(affinity.scale(g, .62, -.62, origin=(0, 0)), 1500, 250)
    for p in ps:
        if p.id == "sleeve_r":
            p.shape = at(poly([(262, 436), (478, 326), (1290, 2000), (700, 2000)]))
    over, go, got = b.w(1, "really"), b.w(2, "polite"), b.a(3) + .1
    away = b.w(3, "leaf")
    path = keys((0, -250, -700), (.35, -250, -700), (over, -650, 130), (over + .35, -590, 130), (over + .7, -690, 130), (over + 1.05, -640, 130), (go, -640, 110), (got - .15, -900, 190), (got, -900, 190), (away + .3, 0, 0))
    b.still("hand", pick(ps, "hand_r"), pad=1000, path=path)
    b.still("leaf", pick(ps, "held_"), pad=1000, **{"in": got - .1}, hardIn=True, path=path)
    b.still("thumb", pick(ps, "thumb_r", "sleeve_r"), pad=1000, path=path)
    b.still("host", pick(ps, "host"), pad=200, path=keys((0, -40, 0), (over, -40, 0), (over + .3, 30, -26), (away, 30, -26), (away + .6, 0, 0)))
    b.label("s", b.w(2, "Singapore"))
    b.label("j", away + .3)
    b.ev("hand passes over the nut", over)
    b.ev("hand moves to the leaves", go)
    b.ev("leaf lifted", got)


def b11(b):
    c1, c2 = b.cut(b.a(2) - .3), b.cut(b.a(3) - .3)
    ps = B.forgotten()
    guest_x = (1500, 910, 1.85)
    for tag, t0, t1 in (("a", None, c1), ("b", c2, None)):
        kw = ({"in": t0} if t0 else {}) | ({"out": t1} if t1 else {})
        b.still("room" + tag, pick(ps, "floor", "mat"), **kw)
        b.cels("host" + tag, lambda t: (5, 2)[int((t + .6) % 3.1 < 1.0)] if t < b.w(4, "forgot") else 9, lambda d: place(B.figure("host", INDIGO, INK_L, tilt=d), 420, 910, 1.85), t0 or 0, t1)
    b.cels("guesta", lambda t: (-4, -1)[int(t % 1.9 < .9)], lambda d: place(B.figure("guest", OCHRE, INDIGO_L, tilt=d), *guest_x), 0, c1)
    bare = b.w(1, "Forgetting")
    dish = place(tray(empty=True), 960, 880, 1.15)
    b.cels("traya", lambda t: pop(t, bare), lambda s: scaled(dish, s, (960, 960)), bare, c1)
    b.still("trayb", dish, **{"in": c2})
    turnaway = b.w(4, "it caused")
    b.cels("guestb", lambda t: 0 if t < turnaway else 1 if t < turnaway + .2 else 2, lambda s: place(B.figure("guest", OCHRE, INDIGO_L, back=s == 2, tilt=(-4, 10, 7)[s]), *guest_x), c2, pad=200, path=keys((c2, 0, 0), (turnaway + .2, 0, 0), (turnaway + .9, 90, 0)))
    # the book
    b.still("desk", [Part("desk", rect(-20, -20, W + 40, H + 40), fill=OCHRE, stroke=0)], **{"in": c1}, out=c2)
    cover = Part("cover", rect(640, 200, 640, 760), fill=INDIGO, details=[(line((1216, 200), (1216, 960)), DETAIL, PAPER)] + [(line((1216, y), (1280, y)), DETAIL, PAPER) for y in (270, 420, 580, 740, 890)])
    pages = Part("pages", rect(622, 214, 650, 760), fill=SHELL)
    slip = Part("slip", rect(690, 250, 120, 420), fill=SHELL, stroke=DETAIL)
    turned = b.w(2, "describes")
    col = lambda x, top=250: [(line(*[(x + 9 * math.sin(i * 1.9 + x), top + 26 * i) for i in range(25)], smooth=True), DETAIL, INK)]
    spread = [Part("leafs", rect(320, 190, 1280, 770), fill=INDIGO), Part("pl", rect(340, 204, 620, 742), fill=SHELL, details=[d for i in range(7) for d in col(400 + 82 * i)]), Part("pr", rect(960, 204, 620, 742), fill=SHELL, details=[d for i in range(7) for d in col(1030 + 82 * i)])]
    b.still("book", [pages, cover, slip], pad=300, **{"in": c1}, out=turned, hardOut=True, path=keys((c1, 0, 420), (c1 + .5, 0, 0)))
    b.still("spread", spread, **{"in": turned}, hardIn=True, out=c2)
    b.ev("book opens", turned)
    b.label("d", b.w(2, "book") + .3, c2)
    b.label("w", b.w(2, "region"), None)
    # what should have been on the tray
    ar, fo = b.w(3, "areca"), b.w(4, "forgot")
    def ghost(s):
        g = place(areca_whole(), 905, 640, .5) + place(turn(leaf(), 20), 1030, 640, .34)
        edge = unary_union([p.shape for p in g]).buffer(4).boundary
        outs = []
        for p in g:
            outs += [(q, DETAIL, INK) for q in [p.shape.boundary]]
        return scaled([Part(p.id, p.shape, PAPER, DETAIL, p.details) for p in g], s, (960, 640))
    b.cels("ghost", lambda t: pop(t, ar) if t < fo else (.8, .5, .2)[min(2, ticks(t - fo, 10))], ghost, ar, fo + .3)
    b.push(1.06, (960, 560), c1, c2, 1.0, c1)
    b.push(1.04, (960, 260), c2, None, 1.0, c2)
    b.ev("empty tray appears", bare)
    b.ev("cut to the book", c1)
    b.ev("book slides in", c1)
    b.ev("cut back to the two people", c2)
    b.ev("pale nut and leaf appear over the tray", ar)
    b.ev("pale nut and leaf vanish", fo)
    b.ev("guest turns away", turnaway)


def b12(b):
    c1, c2 = b.cut(b.a(2) - .3), b.cut(b.a(3) - .3)
    ps = A.short_stack()
    mine = [p for p in ps if p.id.startswith("mine") and "gap" not in p.id]
    gap = [p for p in ps if p.id == "mine_gap"]
    centre = gap[0].details[0][0]
    gx, gy = unary_union([d[0] for d in gap[0].details]).centroid.coords[0]
    others = pick(ps, "left_", "right_")
    b.still("mat", pick(ps, "mat"), out=c1)
    b.still("near", mine, out=c1)
    b.cels("gap0", lambda t: ticks(t, 3) % 2, lambda v: scaled(gap, 1 + .06 * v, (gx, gy)), .5, c1)
    b.push(1.75, (gx, gy + 130), 0, c1, 1.5)
    b.push(1.03, (960, 540), c1, c2, 1.0, c1)
    writing(b, "page", c1, c2 - .15, c2, False, INDIGO)
    b.still("mat2", pick(ps, "mat"), **{"in": c2})
    rank = b.w(3, "rank")
    show = b.w(3, "showed")
    piles = []
    for name, t, z in (("left", c2 + .2, rank), ("mine", b.w(3, "your"), show), ("right", b.w(3, "everyone"), b.z(3))):
        src = mine if name == "mine" else pick(ps, name + "_")
        plate = [p for p in src if "plate" in p.id]
        n = len({p.id.split("_")[1] for p in src if p not in plate})
        b.still(f"{name}_plate", plate, **{"in": c2})
        b.cels(f"{name}_rolls", lambda q, t=t, z=z, n=n: step(q, t, z, n), lambda k, src=src: upto(src, k) or [free("none", (line((0, 0), (1, 0)), DETAIL, INK))], t - .25)
        b.ev("rolls stack up", *[t + (z - t) * i / n for i in range(n)])
    s = b.a(4)
    tips = [(p.shape.centroid.x, p.shape.centroid.y) for p in sorted(mine, key=lambda p: p.id) if p.id.endswith("_end")]
    tap0, every = b.w(3, "stood") - .2, .30
    order = [0, 1, 2, 3, 4]
    hx, hy = 1054, 566
    fp, t = [[c2, 300, 900], [round(tap0 - .5, 2), 300, 900]], tap0
    hits = []
    for i in order:
        x, y = tips[i]
        fp += [[round(t, 2), x - hx, y - hy + 12], [round(t + .12, 2), x - hx, y - hy + 44]]
        hits.append(t)
        t += every
    g = t + .05
    fp += [[round(g, 2), gx - hx, gy - hy + 40], [round(g + .9, 2), gx - hx, gy - hy + 40], [round(g + 1.4, 2), 0, 90]]
    dn = b.w(4, "moved")
    for k, i in enumerate(order):  # and he counts again
        x, y = tips[i]
        fp += [[round(dn + .3 * k, 2), x - hx, y - hy + 12], [round(dn + .3 * k + .12, 2), x - hx, y - hy + 44]]
        hits.append(dn + .3 * k)
    fp += [[round(dn + 2.0, 2), 0, 90]]
    rest = pick(ps, "rest")
    b.still("rest", rest, pad=200, **{"in": c2}, path=keys((c2, -40, 700), (tap0 - .8, -40, 700), (tap0 - .2, 0, 0)))
    b.still("finger", pick(ps, "point"), pad=1000, **{"in": c2}, path=fp)
    b.cels("gap", lambda q: ticks(q - g, 3) % 2 if q < g + 1.6 else 0, lambda v: scaled(gap, 1 + .06 * v, (gx, gy)), g)
    b.label("rank", rank)
    b.label("short", g + .15)
    b.push(1.03, (gx, 600), dn, None, 1.0, c2)
    b.ev("gap shows", .5)
    b.ev("cut to the writing", c1)
    b.ev("pen starts writing", c1 + .4)
    b.ev("cut to the three shares", c2)
    b.ev("finger taps a roll", *hits)
    b.ev("finger reaches the gap, gap shows", g)


def b13(b):
    b.still("wall", [A.WALL, table(720)])
    press, drop1 = b.w(1, "traders"), b.w(3, "go easy")
    t1, t2 = b.w(2, "Betel"), b.w(2, "start")
    off = {}

    def scene(s):
        """The beam rocks while both hands press on the pans, then settles as they let go."""
        deg, gone = s
        out = []
        rad = math.radians(deg)
        base = B.scales()
        dyl = -270 * math.sin(rad)
        keep = pick(base, "sc_base", "sc_post")
        left = [p for p in base if p.id in ("cords-1", "bag", "bag_top", "tie", "pan-1")]
        right = [p for p in base if p.id in ("cords1", "weight", "pan1")]
        beam = [p.moved(lambda g: affinity.rotate(g, deg, origin=(0, 0))) for p in pick(base, "sc_beam", "sc_pivot")]
        sc = keep + moved(left, 0, dyl) + moved(right, 0, -dyl) + beam
        out += place(sc, 960, 216, .93)
        for sgn, c, d in ((1, INDIGO, dyl), (-1, INK_L, -dyl)):
            x = 225 if sgn > 0 else W - 225
            h = place(open_hand("a_off" if sgn > 0 else "b_off", thumb=.5, sleeve=c, arm=1600, back=True), flip=sgn > 0)
            reach = place(turn(h, 90 - 14 * gone / 5 + 6 * (1 - gone / 5)), x, 440, .5, flip=sgn < 0)
            k = 1 - gone / 5
            out += moved(reach, sgn * 130 * k, (30 + d * .93) * k)
        return out
    rock = lambda t: round(5 * math.sin(2 * math.pi * t / 1.7), 0) if t < drop1 else (round(3 * math.sin(2 * math.pi * t / 1.0)) if t < drop1 + .7 else 0)
    b.cels("scales", lambda t: (rock(t), step(t, drop1, drop1 + .5, 5)), scene, pad=100)
    takes = ((1, INDIGO, b.w(2, "start") + .1, "a"), (-1, INK_L, b.w(2, "medicine") + .1, "b"))
    b.cels("plate", lambda t: sum(t >= q[2] - .01 for q in takes), lambda m: place(pile(0, 0, "rest", missing=m), 945, 920, .8))
    for sgn, c, t, pid in takes:
        h = place(open_hand(pid + "_take", thumb=.5, sleeve=c, arm=1700), flip=sgn > 0)
        x = 225 if sgn > 0 else W - 225
        hand = place(turn(h, 94), x, 880, .5, flip=sgn < 0)
        q = place(B.quid(), 300 if sgn > 0 else W - 300, 876, .62, prefix=pid + "_", flip=sgn < 0)
        path = keys((0, -sgn * 800, 60), (t - .7, -sgn * 800, 60), (t, sgn * 400, -40), (t + .1, sgn * 400, -40), (t + .7, 0, 0))
        b.still(pid + "_hand", hand, pad=900, path=path)
        b.still(pid + "_roll", q, pad=900, **{"in": round(t, 2)}, hardIn=True, path=path)
        b.ev("roll taken", t)
    b.label("q", b.w(2, "keeps"))
    b.push(1.03, (960, 540), b.a(3))
    b.ev("scales rock", .1)
    b.ev("hands leave the scales", drop1)
    b.ev("scales settle", drop1 + .7)


def b14(b):
    wall(b)
    ps = B.promise(FRUIT)
    lift = b.w(2, "a piece")
    near = b.w(2, "makes")
    pull = b.w(3, "wedding") - .2
    give = keys((0, -700, 0), (.2, -700, 0), (2.7, 0, 0), (pull, 0, 0), (pull + .7, 110, 0))
    take = keys((0, 900, 0), (near, 900, 0), (near + .8, 0, 0), (pull, 0, 0), (pull + .7, 110, 0))
    left = keys((0, -700, 0), (.2, -700, 0), (2.7, 0, 0), (pull, 0, 0), (pull + .7, -170, 0))
    for p in ps:  # sleeves long enough to travel
        if p.id == "r_sleeve":
            p.shape = unary_union([p.shape, poly([(1900, 470), (1900, 740), (2900, 600), (2900, 250)])]).convex_hull
        if p.id == "l_sleeve":
            p.shape = unary_union([p.shape, poly([(20, 470), (20, 740), (-900, 600), (-900, 250)])]).convex_hull
    b.still("r_under", pick(ps, "r_finger"), pad=1000, path=take)
    b.still("l_under", pick(ps, "l_finger"), pad=1000, path=left)
    b.still("tray", pick(ps, "tray"), pad=1000, path=give)
    b.still("r_over", pick(ps, "r_hand", "r_sleeve"), pad=1000, path=take)
    b.still("l_over", pick(ps, "l_hand", "l_sleeve"), pad=1000, path=left)
    # the cloth: draped over everything, then drawn up by its middle
    cloth = pick(ps, "cloth")[0]
    drape = Part("drape", blob([(960, 368), (680, 420), (530, 560), (500, 740), (490, 880, 1), (640, 850), (800, 894), (950, 852), (1100, 896), (1260, 850), (1420, 880, 1), (1420, 720), (1370, 560), (1230, 420)]), fill=RED,
                 details=[(line((900, 410), (760, 620), (720, 850), smooth=True), DETAIL, INK), (line((960, 400), (965, 620), (940, 840), smooth=True), DETAIL, INK), (line((1020, 410), (1160, 620), (1200, 850), smooth=True), DETAIL, INK)])
    b.still("drape", [drape], pad=1000, out=round(lift + .1, 2), hardOut=True, path=give)

    def raised(s):
        q = (1.5, 1.25, 1.0)[s]
        return [cloth.moved(lambda g: affinity.scale(g, q, 1, origin=(800, 160)))]
    hp = keys((0, 160, -700), (lift - 2.5, 160, -700), (lift - 1.5, 160, 90), (lift - .45, 160, 90), (lift - .05, 160, 215), (lift + .1, 160, 215), (lift + 1.1, 0, 0), (b.a(3), 0, 0), (b.a(3) + .7, -60, -900))
    for p in ps:
        if p.id == "p_sleeve_r":
            p.shape = unary_union([p.shape, poly([(p.shape.bounds[0] + 60, p.shape.bounds[1] + 30), (p.shape.bounds[2], p.shape.bounds[1] + 60), (p.shape.bounds[2] + 700, -1300), (p.shape.bounds[0] + 600, -1300)])]).convex_hull
    b.still("pinch_back", pick(ps, "p_hand"), pad=1400, path=hp)
    b.cels("cloth", lambda t: step(t, lift + .2, lift + .6, 2), raised, lift + .1, pad=1000, hardIn=True, path=hp)
    b.still("pinch_front", pick(ps, "p_thumb", "p_sleeve"), pad=1400, path=hp)
    b.label("y", b.w(3, "could"))
    b.ev("covered tray slides in", .2)
    b.ev("cloth starts to lift", lift + .1)
    b.ev("tray reaches the other hands", near + .8)
    b.ev("tray moves to the other family", pull)


def b15(b):
    b.still("shelf", [table(760, OCHRE_L, "shelf")])
    # 1: the cigarette pushes the tray out. 2: her box. 3: a fresh tray in the east.
    ps = B.swap()
    sl, mod = b.w(2, "men turned"), b.w(3, "modern")
    wom, east = b.a(4) - .35, b.a(5) - .35
    enter = b.a(2) - .7  # the packet comes up to the tray, then shoves it off as the men turn
    tp = keys((0, 0, 0), (sl, 0, 0), (sl + .8, -485, 0), (sl + 1.6, -1500, 0))
    why = b.w(1, "stop")
    b.cels("tray1", lambda t: (0, 1, 0, 1, 0)[min(4, max(0, ticks(t - why, 8)))], lambda s: turn(place(tray(), 960, 660, 1.45), 2 * s, (960, 760)), pad=300, path=tp)
    question(b, why, sl, x=905, y=110)
    pk = place(B.packet(), 960, 560, 1.5)
    pp = keys((0, 1300, 0), (enter, 1300, 0), (sl - .15, 485, 0), (sl, 485, 0), (sl + .8, 0, 0), (wom, 0, 0), (wom + .7, -1400, 0))
    b.cels("packet", lambda t: (0, 1, 2, 1, 0)[min(4, max(0, ticks(t - mod, 9)))], lambda s: moved(pick(pk, "cig"), 0, -22 * s) + pick(pk, "packet"), pad=300, path=pp)
    man = place(turn(open_hand("man", thumb=.8, sleeve=INDIGO_L, arm=1700), -70), 1560, 640, .6)
    b.still("man", man, pad=900, path=keys((0, 1300, 0), (sl + .8, 1300, 0), (b.w(2, "cigarette") + .2, 0, 0), (wom, 0, 0), (wom + .6, 1300, 0)))
    b.still("man0", man, pad=900, path=keys((0, 1300, 0), (.3, 1300, 0), (1.3, -40, 0), (why, -40, 0), (why + .8, 1300, 0)))
    b.ev("hand reaches for the tray", .3)
    b.ev("hand pulls back", why)

    box = pick(ps, "sb", "her")
    bp = keys((0, 1500, 0), (wom, 1500, 0), (wom + .7, 0, 0), (east, 0, 0), (east + .7, -1700, 0))
    big = scaled(box, 1.25, (980, 740))
    lid = b.w(4, "held on")
    b.cels("box", lambda t: (0, 1, 2, 3, 3, 3, 3, 2, 1, 0)[min(9, max(0, ticks(t - lid, 7)))], lambda s: [p if not p.id.startswith("sb_") else p.moved(lambda g: affinity.translate(g, 0, -16 * s)) for p in big], pad=300, path=bp)
    ep = keys((0, 1700, 0), (east, 1700, 0), (east + .8, 0, 0))
    b.still("tray3", place(tray(pid="e"), 860, 660, 1.45, prefix="b_"), pad=300, path=ep)
    still = b.w(5, "still chew") - .4
    under = place(turn(open_hand("east", thumb=.5, sleeve=OCHRE, arm=1700), -90), 1480, 600, .6)
    lf = place(turn(leaf(), 70), 1440, 590, .44, prefix="k_")
    b.still("east_hand", under, pad=1100, path=keys((0, 1200, 0), (still - .6, 1200, 0), (still, -300, -20), (still + .2, -300, -20), (still + .9, 0, 0)))
    b.still("east_leaf", lf, pad=1100, **{"in": round(still + .1, 2)}, hardIn=True, path=keys((still, -300, -20), (still + .2, -300, -20), (still + .9, 0, 0)))
    b.push(1.05, (960, 620), 0, sl)
    b.push(1.0, (960, 620), sl, sl + .6, 1.05, sl)
    b.label("i", sl + .1)  # once the packet has gone past its corner
    b.label("m", b.w(2, "men") + .3, wom, x=735, y=880)
    b.label("e", b.w(5, "eastern"), x=690, y=860)
    b.ev("question mark appears", why)
    b.ev("packet slides in, tray slides out", enter)
    b.ev("packet pushes the tray", sl)
    b.ev("hand reaches for the packet", sl + .8)
    b.ev("cigarettes hop", mod)
    b.ev("woman's box slides in", wom)
    b.ev("box lid lifts", lid)
    b.ev("box lid closes", lid + 1.3)
    b.ev("last tray slides in", east)
    b.ev("last tray set down", east + .8)
    b.ev("hand takes a leaf", still)


def b16(b):
    ps = B.schoolroom()
    b.still("room", pick(ps, "frame", "board", "desk", "front", "book", "well"))
    b.still("quid", pick(ps, "quid"), pad=100)
    no = b.w(1, "forbidden")
    pupil = place(turn(open_hand("pupil", thumb=.6, sleeve=INDIGO_L, arm=1900, back=True), 62), 640, 860, .46)
    b.still("pupil", pupil, pad=900, path=keys((0, -900, 360), (.4, -900, 360), (1.7, 20, 0), (no, 60, -10), (no + .35, -240, 130), (b.a(2), -240, 130), (b.a(2) + .7, -1000, 420)))
    jab = [(0, 620, -760), (no - .5, 620, -760), (no, 0, 0), (no + .2, 26, -40), (no + .4, 0, 0), (no + .6, 26, -40), (no + .8, 0, 0)]
    st, en = b.w(2, "stiffened"), b.w(2, "stiff tongue")
    arm = pick(ps, "point")
    b.still("finger", arm, pad=900, path=keys(*jab, (st - .6, 0, 0), (st + .1, 620, -760)))
    # on the board: a speech bubble whose easy line turns stiff
    bub = [(430, 150), (900, 150), (900, 360), (640, 360), (560, 440), (560, 360), (430, 360), (430, 150)]

    bad = b.w(2, "bad")

    def chalk(s):
        s, dx = s
        q = 1 - s / 8
        wave = line(*[(480 + 7.4 * i, 255 + 58 * q * math.sin(i * .33)) for i in range(51)], smooth=True) if q > 0 else line((480, 255), (850, 255))
        return [free("bub", (line(*bub), DETAIL, SHELL), (wave, OUTLINE, SHELL if s < 8 else OCHRE)).moved(lambda g: affinity.translate(g, dx, 0))]
    b.cels("chalk", lambda t: (step(t, st, st + 1.3, 8), (0, -14, 14, -10, 10, 0)[min(5, max(0, ticks(t - bad, 10)))]), chalk, b.w(2, "believed"))
    b.label("v", b.w(1, "Vietnam"))
    b.push(1.03, (960, 600))
    b.ev("pupil reaches for the roll", .4)
    b.ev("finger points at the roll", no)
    b.ev("finger jabs again", no + .4, no + .8)
    b.ev("pupil pulls back", no)
    b.ev("chalk bubble appears", b.w(2, "believed"))
    b.ev("chalk line turns stiff", st)
    b.ev("chalk bubble shakes", bad)


def b17(b):
    c1, c2 = b.cut(b.a(4) - .35), b.cut(b.a(5) - .3)
    # the shadow from scene 7 closes over the tray
    light = place(tray(), 600, 720, 1.5)
    dark = [p for p in B.good_answer() if p.id != "shadow" and not p.id.startswith("no")]
    sh0, sh1 = .5, b.w(2, "cancer", True)
    dk = moved(dark, 360, -20)
    N = 50
    # where the shadow lies, the tray under it must go: paint the tray itself part by part
    nut = b.w(3, "nut")

    def whole(s):
        k, lit = s
        cur = affinity.translate(affinity.translate(B.nut_shape(600, 560, 3.1), 360, 0), mix(1500, 0, k / N), 0)
        out = [Part("shadow", cur, fill=INK_L, stroke=0)]
        for p, q in zip(moved(light, 360, -20), dk):
            if lit and ("_a1_" in p.id or "_a2_" in p.id):
                n = p.moved(lambda g: affinity.translate(g, 0, -12 * (lit % 2)))
                out.append(n)
                continue
            inside = cur.contains(p.shape)
            if inside:
                out.append(q)
            elif cur.intersects(p.shape):
                body = Part(p.id, p.shape, p.fill, p.stroke, p.details + [(p.shape.intersection(cur), 0, INK_L)] + [(d[0].intersection(cur), d[1], PAPER) for d in q.details if not d[0].intersection(cur).is_empty])
                out.append(body)
            else:
                out.append(p)
        return out
    b.cels("shade", lambda t: (step(t, sh0, sh1, N), 0 if t < nut else 1 + (1, 0, 1, 0)[min(3, ticks(t - nut, 6))]), whole, 0, c1)
    b.label("c", sh1 + .1, c1, x=740, y=130)
    b.push(1.12, (960, 620), sh1, c1)
    b.push(1.06, (960, 540), c1, c2, 1.0, c1)
    # how many
    cell, rows, cols = 150, 6, 13
    people = []
    for r in range(rows):
        for c in range(cols):
            x, y = 75 + c * 148, 150 + r * 190
            people.append([Part("bd", blob([(x - 58, y + 110, 1), (x - 52, y + 52), (x, y + 30), (x + 52, y + 52), (x + 58, y + 110, 1)]), fill=(INDIGO_L, OCHRE, INK_L, INDIGO, OCHRE_L)[(c * 2 + r * 3) % 5], stroke=DETAIL), Part("hd", ellipse(x, y - 8, 36, 42), fill=INK, stroke=DETAIL)])
    middle = sorted(range(len(people)), key=lambda i: math.hypot(i % cols - 6, (i // cols - 2.5) * 1.3))
    lim = b.w(4, "million")
    groups = 12
    for g in range(groups):
        t = c1 + (lim + .5 - c1) * g / groups
        mine = sorted(middle[len(people) * g // groups:len(people) * (g + 1) // groups])
        b.still(f"crowd{g}", [q for i in mine for q in people[i]], **{"in": round(t, 2)}, out=c2)
    b.label("n", b.w(4, "six"), c2, x=760, y=475)
    # a calm no
    last = B.good_answer()
    b.still("after", drop(last, "no"), **{"in": c2})
    up = b.w(5, "saying")
    b.still("palm", pick(last, "no"), pad=100, **{"in": c2}, path=keys((c2, 0, 1150), (up - .2, 0, 1150), (up + .7, 0, 0)))
    b.push(1.04, (1100, 600), up + .7, None, 1.0, c2)
    b.ev("shadow starts to cover the tray", sh0)
    b.ev("shadow covers the tray", sh1)
    b.ev("nuts light up", nut)
    b.ev("cut to the crowd", c1)
    b.ev("people appear", *[round(c1 + (lim + .5 - c1) * g / groups, 2) for g in range(groups)])
    b.ev("cut back to the tray", c2)
    b.ev("palm up", up + .7)


def elder(pid, jacket, cloth, eye, tilt=0):
    """A seated older woman: the plain figure with a kerchief and the lines of age, no mouth."""
    ps = [p for p in B.figure(pid, jacket, cloth) if not p.id.startswith((f"{pid}_head", f"{pid}_knot"))]
    hd = [p for p in head(None, eye=eye, small=True, kerchief=True, older=True) if not p.id.startswith("mouth")]
    for p in hd:
        if p.id == "head_face":
            p.details = [d for d in p.details if not (d[0].bounds[1] > 50 and abs(d[0].centroid.x) < 40)]
    return ps + [q for q in [p.moved(lambda g: affinity.translate(affinity.rotate(affinity.scale(g, .25, .25, origin=(0, 0)), tilt, origin=(0, 50)), 0, -334)) for p in hd]]


def reach(pid, side, jacket, k):
    """One arm of a seated figure, from resting on her lap (k=0) to held out (k=1). Returns sleeve, hand, and where the palm is."""
    from characters import arm, shoulder_seam
    at = lambda a, c: (side * mix(a[0], c[0], k), mix(a[1], c[1], k))
    elbow, wrist = at((98, -160), (122, -172)), at((88, -96), (220, -176))
    body = pick(B.figure("q", jacket, INDIGO), "q_body")[0]
    sleeve = arm(side, (side * 52, -230), elbow, wrist, jacket, w=(44, 38, 40))[1]
    seam = shoulder_seam(body, sleeve, (side * 44, -232), 40)
    a = math.atan2(wrist[1] - elbow[1], wrist[0] - elbow[0])
    palm = (wrist[0] + 31 * math.cos(a), wrist[1] + 31 * math.sin(a))
    hand = place(turn(place(open_hand("hand", thumb=.5, sleeve=None), flip=side > 0), math.degrees(a) + 90), *palm, .088, prefix=pid + "_", stroke=DETAIL)
    for p in (sleeve, seam):
        p.id = f"{pid}_{p.id}"
    tip = (palm[0] + 22 * math.cos(a), palm[1] + 22 * math.sin(a))
    return [sleeve, seam], hand, palm, tip


def hand_over(k, given, who):
    """She gives a small roll with her right hand; the other takes it on her open palm."""
    (x0, j0, _, _), (x1, j1, _, _) = who
    s0, h0, palm, _ = reach("t", 1, j0, k)
    s1, h1, _, tip = reach("g", -1, j1, k)
    left, right = lambda ps: place(ps, x0, 910, 1.85), lambda ps: place(ps, x1, 910, 1.85)
    a, z = (x1 + 1.85 * tip[0], 910 + 1.85 * tip[1]), (x0 + 1.85 * palm[0], 910 + 1.85 * palm[1])
    x, y = mix(a[0], z[0], given), mix(a[1], z[1], given)
    gift = place(turn(B.quid("gift"), 60), x, y, .36, stroke=DETAIL)
    return left(h0) + left(s0) + right(h1) + right(s1) + gift


def b18(b):
    cut = b.cut(b.a(2) - .3)
    floor = pick(B.forgotten(), "floor", "mat")
    b.still("room", floor, out=cut)
    who = ((420, INK_L, INK, 1.3), (1500, OCHRE, INDIGO, .2))
    busy = ("arm_r", "s1_hand"), ("arm_l", "s-1_hand")  # the arm each one reaches with is drawn apart, over the tray
    for i, (x, j, c, seed) in enumerate(who):
        b.cels(f"elder{i}", lambda t, seed=seed: ("shut" if (t + seed) % 2.3 < .15 else "open", (4, -3)[int((t + seed) % 2.2 < 1.1)] * (1 if seed > 1 else -1)),
               lambda s, i=i, x=x, j=j, c=c: place([p for p in elder(f"e{i}", j, c, *s) if not any(q in p.id for q in busy[i])], x, 910, 1.85), 0, cut)
    b.still("small", place(tray(), 960, 850, 1.1), out=cut, path=keys((0, 0, 0), (.1, 0, 0)))
    tk = b.w(1, "still chew") - .2
    out_ = lambda t: smooth(min(1, max(0, (t - tk + 1.2) / 1.1)))  # both reach, touch at tk, draw back
    back_ = lambda t: smooth(min(1, max(0, (t - tk - .35) / 1.0)))
    b.cels("share", lambda t: (round(8 * (out_(t) - back_(t))), step(t, tk, tk + .3, 3)), lambda s: hand_over(s[0] / 8, s[1] / 3, who), 0, cut)
    ps = B.wedding_tray(FRUIT)
    b.still("table", pick(ps, "table"), **{"in": cut})
    dishes = drop(ps, "table", "kin", "g_")
    land = b.w(2, "arrive")
    carry = keys((cut, 0, -560), (land - .2, 0, -40), (land, 0, 0))
    lb, lf = B.grip(240 - 20, 790, INDIGO, True)
    rb, rf = B.grip(1140 + 20, 790, OCHRE)
    off = land + .5
    path = lambda d: carry + keys((off, 0, 0), (off + .8, d, -30))
    b.still("lb", lb, pad=1000, **{"in": cut}, path=path(-900))
    b.still("rb", rb, pad=1000, **{"in": cut}, path=path(1300))
    b.still("dish", dishes, pad=700, **{"in": cut}, path=carry)
    b.still("lf", lf, pad=1000, **{"in": cut}, path=path(-900))
    b.still("rf", rf, pad=1000, **{"in": cut}, path=path(1300))
    b.ev("hands let go of the tray", off)
    of = b.w(3, "there")
    kp = keys((cut, 1000, 0), (b.a(3), 1000, 0), (b.a(3) + .8, -330, 120), (b.a(3) + 1.0, -330, 120), (of + .2, 0, 0))
    hand = pick(ps, "kin")
    for p in hand:
        if "sleeve" in p.id:
            x0, y0, x1, y1 = p.shape.bounds
            p.shape = unary_union([p.shape, rect(x1 - 100, y0, 1100, y1 - y0)]).convex_hull
    b.still("kin", hand, pad=1100, **{"in": cut}, path=kp)
    b.still("gift", pick(ps, "g_"), pad=1100, **{"in": round(b.a(3) + .9, 2)}, hardIn=True, path=kp)
    b.push(1.08, (760, 640), off, None, 1.0, cut)
    b.ev("older women share a roll", tk)
    b.ev("cut to the wedding tray", cut)
    b.ev("tray set down", land)
    b.ev("hand takes some from the tray", b.a(3) + .8)
    b.ev("hand passes some", b.a(3) + 1.0)


def b19(b):
    cut = b.cut(b.a(3) - .3)
    wall(b)
    x, y, k = 470, 560, .78
    tx = 1460
    look = b.w(1, "parcel")
    take = b.w(2, "Taking")
    b.still("giver", A.offering(x, y, k, gift=[]), pad=200, out=cut)
    b.still("taker", place(A.offering(0, 0, k, gift=[], sleeve=INK_L), tx, y, flip=True), pad=1100, out=cut, path=keys((0, 900, 0), (b.z(1) - .2, 900, 0), (take + .2, 0, 0)))
    b.still("gift", in_palms(parcel(), x, y, k), pad=300, out=cut, path=keys((0, 0, 0), (look - .1, 0, 0), (look + .1, 0, -40), (look + .35, 0, 0), (take + .35, 0, 0), (take + .8, 430, -110), (take + 1.3, 880, 0)))
    al = b.w(2, "we're")
    pts = [(330, 740), (600, 850), (960, 900), (1330, 850), (1600, 740)]
    g = curve(pts, step=8)
    b.cels("bond", lambda t: step(t, al, al + .7, 10), lambda n: [free("bond", (line(*g[:max(2, len(g) * n // 10)]), OUTLINE, RED))], al, cut)
    # the cup
    cof = b.w(3, "coffee")
    b.still("hands", A.offering(620, 560, .9, gift=[]), pad=300, **{"in": cut}, path=keys((cut, -40, 0), (cut + .8, 0, 0)))
    b.still("parcel2", in_palms(parcel(), 620, 560, .9), pad=300, **{"in": cut}, out=round(cof, 2), hardOut=True, path=keys((cut, -40, 0), (cut + .8, 0, 0)))
    cup = in_palms(B.paper_cup(), 620, 560, .9)
    o = unary_union([p.shape for p in cup]).centroid.coords[0]
    drug = b.w(3, "drug")
    b.cels("cup", lambda t: pop(t, cof) if t < cof + .35 else 1 + .05 * (0, 1, 2, 1, 0)[min(4, max(0, ticks(t - drug, 8)))], lambda s: scaled(cup, s, o), cof, hardIn=True)
    # the palm wants to rise, and does not quite
    no = b.w(4, "notice")
    b.still("palm", A.refusing(1440, 700, .84, 8), pad=100, **{"in": cut}, path=keys((cut, 0, 1000), (no, 0, 1000), (no + .6, 0, 430), (no + 1.0, 0, 470), (no + 1.5, 0, 260), (no + 1.9, 0, 300), (b.z(4) + .2, 0, 300), (b.z(4) + .9, 0, 640)))
    b.push(1.04, (800, 560), cut, None, 1.0, cut)
    b.ev("parcel hops", look)
    b.ev("parcel passes across", take + .35)
    b.ev("parcel lands in the other hands", take + 1.3)
    b.ev("thread joins the hands", al)
    b.ev("cut to one pair of hands", cut)
    b.ev("parcel turns into the cup", cof)
    b.ev("cup swells", drug)
    b.ev("palm half rises", no, no + 1.0)
    b.ev("palm sinks again", b.z(4) + .2)


def build(job):
    b = Betel(job)
    try:
        globals()[f"b{b.n:02d}"](b)
        return b.data() | {"events": b.events}
    except Exception:
        print("FAILED", b.n, *traceback.format_exc().splitlines()[-6:], sep="\n", file=sys.stderr, flush=True)
        return None


if __name__ == "__main__":
    timing = json.load(open(sys.argv[1], encoding="utf-8"))
    want = [int(x) for x in sys.argv[2:]]
    os.makedirs(os.path.join(ROOT, "frames", HOME), exist_ok=True)
    out = os.path.join(ROOT, "data/betel_beats.json")
    old = {x["id"]: x for x in json.load(open(out, encoding="utf-8"))} if os.path.exists(out) else {}
    heard = []
    with Pool(4) as pool:
        for x in pool.imap_unordered(build, [q for q in timing["beats"] if not want or q["beat"] in want], chunksize=1):
            if x:
                heard += x.pop("events")
                old[x["id"]] = x
                print(x["id"], x["duration_sec"], flush=True)
    json.dump([old[k] for k in sorted(old)], open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    if not want:
        with open(os.path.join(ROOT, "data/betel_cues.csv"), "w", encoding="utf-8") as f:
            f.write("seconds,scene,what\n" + "".join(f'{t},{n},"{w}"\n' for t, n, w in sorted(heard)))
        json.dump({"fps": FPS, "frames": {str(int(k[-2:])): round(v["duration_sec"] * FPS) for k, v in sorted(old.items())}}, open(os.path.join(ROOT, "data/betel_frames.json"), "w"))
