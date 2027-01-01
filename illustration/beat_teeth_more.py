"""The other scenes of the tooth-blackening set: people, objects and two maps."""
import json
import math
import os
import sys

from shapely import affinity
from shapely.geometry import box
from shapely.ops import unary_union

from beat_teeth import leaf_and_nut, pinch, scene  # noqa: F401
from smiles import BLACK, LIP, WHITE, bowl, bust, head, seated, standing
from svgkit import (DETAIL, H, INDIGO, INDIGO_L, INK, INK_L, OCHRE, OCHRE_L, OUTLINE, PAPER, RED, ROOT, SHELL, W, Part, blob,
                    curve, ellipse, hatch, limb, line, place, poly, rect)


def free(pid, *details):
    """Loose lines with no shape of their own: (geometry, width, colour)."""
    return Part(pid, rect(0, 0, .1, .1), stroke=0, details=[(g, w, c, "free") for g, w, c in details])


# ---------- 2, 4, 15, 21: heads ----------

def big_black_smile():
    return place(bust() + head(BLACK), 960, 210, 2.75)


def ten_men():
    out = []
    for i in range(10):
        x, y = 240 + (i % 5) * 360, 320 + (i // 5) * 430
        out += place(head(BLACK if i < 7 else WHITE, style="short", small=True, smile=.86), x, y, .78, prefix=f"m{i}_")
    return out


def child_and_adult():
    arrow = free("arrow", (line((800, 560), (1000, 560)), OUTLINE, INK), (line((958, 520), (1000, 560), (958, 600)), OUTLINE, INK))
    child = place(bust() + head(WHITE, style="bob", smile=.72, lip=PAPER), 440, 640, 1.12, prefix="c_")
    return child + place(bust() + head(BLACK, wrap=INK, tail=True, lip=PAPER), 1400, 520, 1.5, prefix="a_") + [arrow]


def five_women():
    who = ((dict(teeth=BLACK, kerchief=True, older=True, eye="smile"), INK_L, .86), (dict(teeth=BLACK, wrap=INK, older=True, hair_colour=INK_L), INK_L, .88),
           (dict(teeth=BLACK, wrap=INDIGO), OCHRE, .92), (dict(teeth=WHITE, style="bun"), INDIGO_L, .9), (dict(teeth=WHITE, style="waves"), OCHRE_L, .92))
    out = []
    for i, (kw, jacket, k) in enumerate(who):
        teeth = kw.pop("teeth")
        out += place(bust(jacket) + head(teeth, small=True, smile=.82, **kw), 205 + i * 378, 640 + (.92 - k) * 500, k * .84, prefix=f"p{i}_")
    return out


# ---------- 6: a yawning dog ----------

def dog(gape=1.0, wag=0, awake=False):
    """gape 1: head thrown back, jaws wide. gape 0: mouth shut, looking ahead."""
    shut = 1 - gape
    up = lambda g: affinity.rotate(g, 34 * shut, origin=(960, 440))  # the whole head comes down
    jaw_turn = lambda g: up(affinity.rotate(g, -58 * shut, origin=(1080, 430)))
    tail = Part("tail", affinity.rotate(limb([(560, 830), (430, 780), (420, 640), (500, 590)], 60, 26), wag, origin=(560, 830)), fill=OCHRE, stroke=OUTLINE)
    body = blob([(880, 470), (740, 560), (600, 700), (548, 850), (580, 930, 1), (1010, 930, 1), (1030, 780), (1060, 620), (1040, 500)])
    haunch = [(line((790, 926), (690, 860), (720, 740), (820, 720), smooth=True), OUTLINE, INK)]
    chest = blob([(1010, 560), (1062, 640), (1040, 790), (1016, 860), (980, 760), (984, 640)])
    legs = [Part(f"leg{i}", unary_union([limb([(x, 760), (x + 8, 920)], 74, 56), ellipse(x + 30, 922, 54, 22)]), fill=OCHRE, stroke=OUTLINE) for i, x in enumerate((1000, 930))]
    hind = Part("hind", ellipse(790, 924, 90, 24), fill=OCHRE, stroke=OUTLINE)
    skull = blob([(880, 480), (868, 380), (920, 290), (1010, 260), (1080, 270), (1180, 214), (1300, 150), (1344, 160), (1346, 204), (1290, 250), (1200, 316), (1130, 384), (1120, 440), (1060, 540), (960, 560)])
    jaw = blob([(1050, 420), (1130, 430), (1220, 470), (1310, 508), (1326, 540), (1290, 562), (1190, 548), (1080, 530), (1000, 540)])
    edge_up, edge_low = line((1090, 420), (1130, 372), (1200, 308), (1296, 240), (1262, 320)), line((1250, 400), (1290, 512), (1200, 484), (1120, 456))
    maw = poly(list(up(edge_up).coords) + list(jaw_turn(edge_low).coords)).buffer(6)
    tongue = blob([(1100, 440), (1150, 410), (1230, 440), (1286, 486), (1270, 512), (1200, 494)])
    fang = lambda x, y, w, h, rot: affinity.rotate(poly([(x - w, y), (x + w, y), (x, y + h)]).buffer(3), rot, origin=(x, y))
    upper = [fang(1264, 256, 15, 78, -12)] + [fang(1226 - 30 * i, 288 + 26 * i, 14, 34 - 3 * i, -18) for i in range(4)] + [fang(1292, 238, 9, 26, -10)]
    lower = [fang(1256, 508, 13, -66, 12)] + [fang(1216 - 30 * i, 494 - 11 * i, 12, -28, 14) for i in range(3)] + [fang(1288, 516, 8, -22, 10)]
    teeth = [Part(f"tooth{i}", g, fill=SHELL, stroke=DETAIL) for i, g in enumerate([up(g) for g in upper] + [jaw_turn(g) for g in lower])]
    ear = Part("ear", up(blob([(900, 330, 1), (850, 250), (770, 230, 1), (790, 330), (872, 408, 1)])), fill=OCHRE_L, stroke=OUTLINE)
    face = [(up(ellipse(1070, 302, 11, 15)), 0, INK)] if awake else [(up(line((1040, 306), (1070, 296), (1098, 304), smooth=True)), OUTLINE, INK)]
    nose = Part("nose", up(ellipse(1330, 176, 28, 24, 20)), fill=INK, stroke=0)
    ground = Part("ground", rect(-20, 930, W + 40, H), fill=OCHRE_L, stroke=OUTLINE)
    inside = [Part("maw", maw, fill=INK, stroke=0), Part("tongue", jaw_turn(tongue), fill=LIP, stroke=DETAIL)] + teeth if gape > .3 else []
    return [ground, tail] + legs[:1] + [Part("body", body, fill=OCHRE, details=haunch), Part("chest", chest.intersection(body.buffer(-7)), fill=SHELL, stroke=0)] + legs[1:] + [hind, Part("jaw", jaw_turn(jaw), fill=OCHRE, stroke=OUTLINE), Part("skull", up(skull), fill=OCHRE, stroke=OUTLINE, details=face)] + inside + [nose, ear]


# ---------- 7: canines ----------

def bared(white, pid):
    """Upper teeth with the pointed ones showing. In black, the row and the dark behind it become one."""
    lips = blob([(-330, -110, 1), (-200, -118), (-70, -122), (0, -100), (70, -122), (200, -118), (330, -110, 1), (280, 40), (160, 150), (0, 184), (-160, 150), (-280, 40)])
    inside = blob([(-288, -82, 1), (-150, -80), (0, -62), (150, -80), (288, -82, 1), (238, 30), (134, 116), (0, 142), (-134, 116), (-238, 30)])
    ps = [Part(f"{pid}_lips", lips, fill=LIP, stroke=OUTLINE), Part(f"{pid}_inside", inside, fill=INK, stroke=OUTLINE)]
    ws, x = (56, 60, 62, 74, 74, 62, 60, 56), -252
    for i, w in enumerate(ws):
        top, canine = -90, i in (1, 6)
        low = (16, 46, 36, 50, 50, 36, 46, 16)[i]
        g = blob([(x + 2, top, 1), (x + w - 2, top, 1), (x + w - 4, low - 44), (x + w / 2 + 14, low - 4), (x + w / 2, low), (x + w / 2 - 14, low - 4), (x + 4, low - 44)]) if canine else rect(x + 2, top, w - 4, low - top).buffer(-9).buffer(9)
        g = g.intersection(inside.buffer(-4))
        ps.append(Part(f"{pid}_t{i}", g, fill=SHELL if white else INK, stroke=(OUTLINE if canine and white else DETAIL) if white else 0, color=RED if canine and white else INK))
        if not white and i < 7:
            ps.append(free(f"{pid}_g{i}", (line((x + w, -66), (x + w, 6)), DETAIL, PAPER)))
        x += w
    return ps


def canines():
    arrow = free("arrow", (line((905, 520), (1015, 520)), OUTLINE, INK), (line((980, 486), (1015, 520), (980, 554)), OUTLINE, INK))
    return place(bared(True, "w"), 480, 520, 1.2) + place(bared(False, "b"), 1440, 520, 1.2) + [arrow]


# ---------- 10: husk and sour rinse ----------

def husk_and_rinse():
    s, cx, cy = 2.35, 640, 200
    face = place(bust() + head(WHITE, wrap=INK, eye="open", smile=.92, drop=16, lip=PAPER), cx, cy, s)
    hx, hy = 780, cy + 128 * s + 24
    wad = blob([(-104, -44), (-40, -66), (50, -58), (112, -20), (104, 44), (30, 66), (-60, 58), (-112, 14)])
    fibres = [(line((-100 + 22 * k, -40 - (k % 3) * 8), (-92 + 22 * k, 40 + (k % 2) * 14), smooth=False), DETAIL, INK) for k in range(10)]
    hairs = [(line((112 * math.cos(a), 66 * math.sin(a)), (138 * math.cos(a), 88 * math.sin(a))), DETAIL, INK, "free") for a in [2 * math.pi * k / 18 for k in range(18)]]
    husk = Part("husk", wad, fill=OCHRE, stroke=OUTLINE, details=fibres + hairs).moved(lambda g: affinity.translate(affinity.rotate(g, -8, origin=(0, 0)), hx, hy))
    back, front = pinch(hx + 96, hy + 10)
    dish = [Part("dish", blob([(1400, 640, 1), (1840, 640, 1), (1790, 780), (1690, 850, 1), (1550, 850, 1), (1450, 780)]), fill=SHELL, stroke=OUTLINE), Part("rinse", ellipse(1620, 640, 220, 46), fill=OCHRE_L, stroke=OUTLINE)]
    lemon = [Part("lemon", ellipse(1620, 420, 116, 108), fill=OCHRE, stroke=OUTLINE), Part("lemon_cut", ellipse(1620, 420, 92, 85), fill=SHELL, stroke=DETAIL),
             free("lemon_lines", *[(line((1620 + 14 * math.cos(a), 420 + 14 * math.sin(a)), (1620 + 84 * math.cos(a), 420 + 78 * math.sin(a))), DETAIL, OCHRE) for a in [math.pi * k / 4 for k in range(8)]])]
    drip = Part("drip", blob([(1620, 540, 1), (1604, 572), (1620, 592), (1636, 572)]), fill=OCHRE_L, stroke=DETAIL)
    return face + back + [husk] + front + dish + lemon + [drip]


# ---------- 13: soft food ----------

def steam(x, y):
    return free(f"steam_{x}", *[(line((x + d, y), (x + d + 12, y - 28), (x + d - 8, y - 56), (x + d + 6, y - 86), smooth=True), DETAIL, INK) for d in (-26, 4, 34)])


def soft_food():
    step, k = 800, 1.36
    floor = [Part("bed", rect(-20, step, W + 40, 60), fill=OCHRE, stroke=OUTLINE, details=[(line((x, step), (x, step + 60)), DETAIL, INK) for x in range(120, W, 260)]),
             Part("under", rect(-20, step + 60, W + 40, H), fill=OCHRE_L, stroke=OUTLINE)]
    girl = seated(OCHRE, INK, head("flat", wrap=INK, small=True, tail=True, eye="down"), arms="bowl", prefix="g_") + bowl(0, -96)
    girl += [Part("porridge", ellipse(0, -116, 38, 6), fill=PAPER, stroke=0)]
    a = seated(INK_L, INK, head(None, kerchief=True, older=True, small=True, eye="smile"), arms="bowl", prefix="a_") + bowl(0, -96)
    b = seated(INDIGO_L, INK, head(None, wrap=INDIGO, small=True), arms="bowl", prefix="b_") + bowl(0, -96)
    sticks = lambda p: [Part(f"{p}_stick{i}", limb([(24 + 9 * i, -110), (74 + 12 * i, -196)], 6, 6), fill=INK, stroke=0) for i in range(2)]
    out = floor + place(girl, 460, step + 4, k * 1.04) + place(a + sticks("a"), 1160, step + 4, k) + place(b + sticks("b"), 1590, step + 4, k)
    return out + [steam(1150, step - 168), steam(1580, step - 168)]


# ---------- 17: the tray ----------

def pulled_tooth(x, y, pid, rot):
    crown = blob([(-40, -44), (-20, -56), (0, -48), (20, -56), (40, -44), (42, -6), (30, 16), (-30, 16), (-42, -6)])
    roots = unary_union([limb([(-18, 8), (-22, 44), (-12, 76)], 26, 10), limb([(18, 8), (22, 44), (12, 76)], 26, 10), rect(-26, 0, 52, 22)])
    f = lambda g: affinity.translate(affinity.rotate(g, rot, origin=(0, 0)), x, y)
    return [Part(f"{pid}_root", f(roots), fill=SHELL, stroke=DETAIL), Part(f"{pid}_crown", f(crown), fill=INK, stroke=0, details=[(f(ellipse(-20, -28, 5, 12)), 0, SHELL)])]


def tray():
    ps = [Part("tray", rect(180, 180, 1560, 640).buffer(30), fill=OCHRE, stroke=OUTLINE), Part("tray_in", rect(220, 220, 1480, 560), fill=OCHRE_L, stroke=DETAIL)]
    for r_ in range(4):
        for c in range(12):
            ps += pulled_tooth(290 + c * 122, 290 + r_ * 138, f"t{r_}_{c}", ((r_ * 7 + c * 5) % 9 - 4) * 3)
    note = affinity.rotate(rect(1036, 400, 488, 210), -3, origin=(1280, 505))
    return ps + [Part("note", note, fill=SHELL, stroke=OUTLINE)]


# ---------- 18: three teeth on a long time line ----------

def three_teeth():
    base, at = 730, lambda years: 1740 - years * .655
    ps = [free("axis", (line((at(2000) - 230, base), (at(0), base)), OUTLINE, INK), *[(line((at(t), base - 16), (at(t), base + 16)), OUTLINE if t in (0, 400, 2000) else DETAIL, INK) for t in range(0, 2001, 200)])]
    for i, x in enumerate((at(2000) - 132, at(2000) + 132, at(400))):
        ps += place(pulled_tooth(0, 0, f"tooth{i}", 0), x, 440, 2.8)
    return ps


# ---------- 19: three ways, told with objects only ----------

def dish_of(x, y, fill, pid, k=1.0):
    return place([Part(pid, blob([(-170, 0, 1), (170, 0, 1), (132, 96), (70, 140, 1), (-70, 140, 1), (-132, 96)]), fill=SHELL, stroke=OUTLINE), Part(pid + "_in", ellipse(0, 0, 170, 36), fill=fill, stroke=OUTLINE)], x, y, k)


def three_ways():
    ps = [Part(f"panel{i}", rect(x, 130, 560, 640), fill=OCHRE_L, stroke=OUTLINE) for i, x in enumerate((60, 680, 1300))]
    # one: an empty bowl
    ps += dish_of(340, 400, PAPER, "empty", 1.1)
    # two: resinous wood burning under a knife blade, which catches the soot
    flame = lambda x, h, w: blob([(x, 470 - h, 1), (x - w * .3, 470 - h * .6), (x - w * .5, 470 - h * .25), (x - w * .3, 470), (x + w * .3, 470), (x + w * .5, 470 - h * .3), (x + w * .22, 470 - h * .55)])
    for i, pts in enumerate((((800, 510), (1120, 450)), ((800, 450), (1120, 510)))):
        wood = limb(pts, 46)
        ps.append(Part(f"wood{i}", wood, fill=OCHRE, stroke=OUTLINE))
        ps.append(Part(f"char{i}", wood.intersection(rect(890, 380, 140, 200)), fill=INK, stroke=0))
    ps += [Part("fl", flame(915, 170, 100), fill=OCHRE, stroke=OUTLINE), Part("fr", flame(1010, 150, 100), fill=OCHRE, stroke=OUTLINE), Part("fm", flame(962, 260, 130), fill=OCHRE, stroke=OUTLINE), Part("fi", flame(962, 120, 58), fill=SHELL, stroke=DETAIL)]
    ps = [p.moved(lambda g: affinity.translate(g, 0, 150)) if p.id in ("wood0", "wood1", "char0", "char1", "fl", "fr", "fm", "fi") else p for p in ps]
    blade = blob([(880, 286, 1), (1130, 286, 1), (1206, 304), (1190, 330, 1), (880, 336, 1)])
    soot = blob([(896, 322, 1), (1150, 318, 1), (1120, 344), (1060, 354), (1010, 372), (960, 380), (920, 360)])
    ps += [Part("blade", blade, fill=SHELL, stroke=OUTLINE), Part("soot", soot, fill=INK, stroke=0), Part("blade_handle", rect(730, 282, 156, 58).buffer(-8).buffer(8), fill=OCHRE, stroke=OUTLINE),
           free("smoke", *[(line((x, 262), (x + 14, 236), (x - 8, 210), (x + 8, 182), smooth=True), DETAIL, INK) for x in (930, 990, 1050)])]
    # three: old iron nails, and vinegar poured over them
    ps += dish_of(1580, 560, OCHRE, "vinegar", 1.0)
    for i, (x, y, rot) in enumerate(((1474, 552, -18), (1524, 542, -2), (1572, 552, 13))):
        f = lambda g: affinity.translate(affinity.rotate(g, rot, origin=(0, 0)), x, y)
        ps.append(Part(f"nail{i}", f(unary_union([poly([(-9, -150), (9, -150), (6, 12), (-6, 12)]), ellipse(0, -154, 25, 9)])), fill=INK, stroke=0))
    jug = blob([(-70, -96, 1), (70, -96, 1), (58, -60), (96, 10), (84, 84), (50, 104, 1), (-50, 104, 1), (-84, 84), (-96, 10), (-58, -60)])
    g = lambda q: affinity.translate(affinity.rotate(q, -68, origin=(0, 0)), 1722, 260)
    ps += [Part("pour", limb([(1640, 236), (1648, 290), (1650, 562)], 20, 16), fill=OCHRE, stroke=DETAIL), Part("jug", g(jug), fill=SHELL, stroke=OUTLINE), Part("jug_mouth", g(ellipse(0, -96, 70, 16)), fill=OCHRE, stroke=OUTLINE)]
    return ps


# ---------- 20: a street, two dates ----------

def shopfronts():
    ps, x = [], -40
    for i, (w, h, two) in enumerate(((330, 430, 0), (290, 560, 1), (340, 450, 0), (300, 590, 1), (330, 440, 0), (300, 570, 1), (260, 450, 0))):
        top = 840 - h
        ps.append(Part(f"wall{i}", rect(x, top, w, h), fill=PAPER if i % 2 else SHELL, stroke=DETAIL))
        ps.append(Part(f"door{i}", rect(x + 50, 640, w - 100, 200), fill=INDIGO_L, stroke=DETAIL, details=[(line((x + 50 + (w - 100) * q, 640), (x + 50 + (w - 100) * q, 840)), DETAIL, INK) for q in (.25, .5, .75)]))
        if two:
            ps.append(Part(f"window{i}", rect(x + w / 2 - 46, top + 70, 92, 100), fill=INDIGO_L, stroke=DETAIL, details=[(line((x + w / 2, top + 70), (x + w / 2, top + 170)), DETAIL, INK)]))
        roof = poly([(x - 16, top + 6), (x + 20, top - 56), (x + w - 20, top - 56), (x + w + 16, top + 6)])
        ps.append(Part(f"roof{i}", roof, fill=OCHRE_L, stroke=DETAIL, details=[(line((x + 22 * q, top - 56), (x + 22 * q - 8, top + 6)), DETAIL, INK) for q in range(1, int(w / 22))]))
        x += w
    return ps + [Part("street", rect(-20, 840, W + 40, H), fill=OCHRE_L, stroke=OUTLINE)]


def hanoi_street():
    a = standing(head(BLACK, wrap=INK, small=True, smile=.86), INK_L, INK, prefix="a_")
    b = standing(head(WHITE, style="bun", small=True, smile=.86), INDIGO, SHELL, trousers=True, heels=True, prefix="b_")
    return shopfronts() + place(a, 640, 1010, 1.9) + place(b, 1280, 1010, 1.9)


# ---------- 22: dusk ----------

def dusk(rx=0, ry=0):
    ridge = lambda pts, f, pid: Part(pid, blob([(-40, 1100, 1)] + pts + [(1960, 1100, 1)]), fill=f, stroke=0)
    ps = [Part("sky", rect(-10, -10, W + 20, H + 20), fill=INDIGO_L, stroke=0), ridge([(-40, 420, 1), (240, 300), (520, 450), (860, 280), (1200, 470), (1540, 330), (1960, 460, 1)], INDIGO, "hills")]
    ps.append(Part("ground", rect(-20, 860, W + 40, H), fill=OCHRE_L, stroke=OUTLINE))
    # hair drawn back to a low bun, shoulders rounded, leaning a little to the fire
    skull = blob([(-36, -372), (-38, -340), (-24, -312), (6, -300), (27, -303), (31, -312), (38, -319), (33, -327), (52, -340), (37, -354), (34, -374), (0, -394)])
    hair, bun = blob([(-42, -344), (-46, -378), (-16, -402), (18, -400), (38, -380), (10, -372), (-14, -352), (-22, -322)]), ellipse(-56, -330, 24, 21)
    up = lambda g: affinity.translate(affinity.rotate(g, 4, origin=(0, -304)), 14, 146)
    lean = lambda g: affinity.rotate(g, 13, origin=(0, -20))
    body = blob([(-6, -164, 1), (-46, -158), (-66, -116), (-62, -50), (-50, 0, 1), (44, 0, 1), (46, -70), (38, -140), (26, -164, 1)])
    skirt = blob([(-52, -36, 1), (34, -46), (110, -44), (128, -20), (122, 92, 1), (70, 92, 1), (58, 20), (-52, 6, 1)])
    arm = unary_union([limb([(4, -130), (60, -86), (92, -104)], 34, 26), limb([(92, -104), (92 + rx / 2, -130 + ry / 2), (80 + rx, -152 + ry)], 26, 20), ellipse(78 + rx, -155 + ry, 15, 13), limb([(74 + rx, -159 + ry), (58 + rx, -170 + ry)], 12, 9)])
    far = limb([(40, -120), (86, -76), (116, -56)], 28, 20)
    figure = unary_union([lean(unary_union([up(skull), up(hair), up(bun), body, arm, rect(0, -176, 28, 24)])), skirt, rect(-50, -30, 80, 40), ellipse(118, 88, 32, 9), far]).buffer(3).buffer(-3)
    marks = [(lean(line((2, -114), (56, -74), (80, -94), smooth=True)), DETAIL, PAPER), (lean(up(line((36, -376), (6, -368), (-18, -346), (-26, -322), smooth=True))), DETAIL, PAPER), (lean(up(line((-70, -334), (-58, -342), (-44, -336), smooth=True))), DETAIL, PAPER)]
    woman = [Part("stool", unary_union([rect(-74, -2, 124, 18).buffer(3)] + [limb([(x, 8), (x + d, 92)], 15, 12) for x, d in ((-58, -12), (30, 8))]), fill=INK, stroke=0), Part("woman", figure, fill=INK, stroke=0, details=marks)]
    ps += place(woman, 740, 770, 1.75)
    flame = lambda x, h, w: blob([(x, 905 - h, 1), (x - w * .3, 905 - h * .6), (x - w * .5, 905 - h * .25), (x - w * .3, 905), (x + w * .3, 905), (x + w * .5, 905 - h * .3), (x + w * .22, 905 - h * .55)])
    return ps + [Part("log_a", limb([(1150, 926), (1410, 896)], 34), fill=INK, stroke=0), Part("log_b", limb([(1150, 896), (1410, 926)], 34), fill=INK, stroke=0),
                 Part("fl", flame(1230, 120, 80), fill=OCHRE, stroke=OUTLINE), Part("fr", flame(1330, 110, 80), fill=OCHRE, stroke=OUTLINE), Part("fm", flame(1280, 190, 110), fill=OCHRE, stroke=OUTLINE), Part("fi", flame(1280, 90, 50), fill=SHELL, stroke=DETAIL)]


# ---------- 24: the mirror ----------

def mirror():
    table = Part("table", rect(-20, 850, W + 40, H), fill=OCHRE_L, stroke=OUTLINE)
    glass = [Part("stand", unary_union([limb([(620, 700), (620, 850)], 30), poly([(500, 880), (740, 880), (690, 836), (550, 836)])]), fill=OCHRE, stroke=OUTLINE),
             Part("rim", ellipse(620, 420, 316, 316), fill=OCHRE, stroke=OUTLINE), Part("glass", ellipse(620, 420, 270, 270), fill=INDIGO_L, stroke=OUTLINE, details=[(line((470, 440), (640, 270)), OUTLINE, SHELL), (line((540, 480), (720, 300)), DETAIL, SHELL)])]
    comb = Part("comb", unary_union([rect(130, 900, 300, 38)] + [rect(136 + 20 * i, 930, 9, 62) for i in range(15)]), fill=INK, stroke=0)
    brush = [Part("tb_handle", limb([(560, 976), (900, 960)], 24, 28), fill=INDIGO, stroke=OUTLINE), Part("bristles", rect(860, 906, 92, 44), fill=SHELL, stroke=DETAIL, details=[(line((860 + 13 * i, 906), (860 + 13 * i, 950)), DETAIL, INK) for i in range(1, 7)]), Part("tb_head", rect(846, 946, 116, 24).buffer(4), fill=INDIGO, stroke=OUTLINE)]
    stick = [Part("ls_tube", rect(1080, 850, 84, 124), fill=INK, stroke=OUTLINE), Part("ls_gold", rect(1090, 800, 64, 54), fill=OCHRE, stroke=OUTLINE), Part("ls_red", poly([(1096, 802), (1096, 738), (1148, 704), (1148, 802)]), fill=RED, stroke=OUTLINE)]
    # seen from the thumb side: the index finger nearest, two more behind it, the thumb below
    behind = [Part(f"finger{i}", limb(p, 62, 44), fill=PAPER, stroke=OUTLINE) for i, p in enumerate((
        [(1540, 600), (1430, 520), (1330, 520), (1262, 566)], [(1530, 620), (1410, 560), (1300, 568), (1226, 620)]))]
    palm = unary_union([blob([(1450, 600), (1530, 568), (1640, 580), (1720, 620), (1700, 730), (1600, 770), (1500, 750), (1450, 690)]), limb([(1500, 640), (1390, 606), (1290, 630), (1214, 690)], 70, 46), limb([(1620, 672), (1760, 630), (2000, 570)], 160, 176)]).buffer(14).buffer(-14)
    creases = [(line((1384, 592), (1378, 612), (1384, 628), smooth=True), DETAIL, INK), (line((1300, 612), (1300, 634), (1310, 648), smooth=True), DETAIL, INK)]
    thumb = Part("thumb", limb([(1560, 712), (1450, 762), (1350, 768), (1274, 746)], 82, 48), fill=PAPER, stroke=OUTLINE)
    sleeve = Part("sleeve", poly([(1730, 520), (1960, 430), (1960, 720), (1790, 750)]), fill=INDIGO, stroke=OUTLINE)
    return [table] + glass + [comb] + brush + stick + behind + [Part("hand", palm, fill=PAPER, stroke=OUTLINE, details=creases), thumb, sleeve]


SCENES = {"beat02": big_black_smile, "beat04": ten_men, "beat06": dog, "beat07": canines, "beat10": husk_and_rinse, "beat13": soft_food, "beat15": child_and_adult,
          "beat17": tray, "beat18": three_teeth, "beat19": three_ways, "beat20": hanoi_street, "beat21": five_women, "beat22": dusk, "beat24": mirror}

if __name__ == "__main__":
    for name in sys.argv[1:] or SCENES:
        scene(name, SCENES[name]())
