"""The betel set: leaf, folded parcel, rolled quid, areca fruit, lime pot, tray, and the hands that hold them.

Green belongs to the betel leaf; its pale tint is also the skin of the areca fruit, which is picked green.
"""
import math

from shapely import affinity
from shapely.ops import substring, unary_union

from svgkit import (DETAIL, INDIGO, INDIGO_L, INK, INK_L, OCHRE, OCHRE_L, OUTLINE, PAL, PAPER, SHELL, Part, blob, ellipse,
                    limb, line, place, poly, rect, tint)

LEAF, LEAF_L = PAL["betel_leaf"], tint("betel_leaf")


def turn(parts, deg, at=(0, 0)):
    return [p.moved(lambda g: affinity.rotate(g, deg, origin=at)) for p in parts]


# ---------- leaf, parcel, roll ----------

def leaf(pid="leaf", fill=None):
    """Whole betel leaf, 480 wide and 540 high: heart shape, drawn-out tip, veins that curve from the stalk to the tip."""
    g = blob([(0, -210, 1), (-60, -262), (-170, -244), (-238, -130), (-214, 20), (-120, 140), (-36, 206), (16, 282, 1), (48, 200), (130, 134), (218, 14), (238, -130), (170, -244), (60, -262)])
    veins = [(line((0, -210), (2, 40), (16, 276), smooth=True), OUTLINE, INK)]
    for s in (-1, 1):
        veins += [(line((0, -206), (s * 86, -120), (s * 100, 20), (s * 36, 176), smooth=True), DETAIL, INK),
                  (line((0, -208), (s * 140, -180), (s * 180, -70), (s * 140, 60), smooth=True), DETAIL, INK)]
    stalk = Part(pid + "_stalk", limb([(0, -206), (-12, -270), (-48, -326)], 18, 13), fill=fill or LEAF, stroke=DETAIL)
    return [stalk, Part(pid, g, fill=fill or LEAF, details=veins)]


def parcel(pid="parcel"):
    """One leaf folded round its filling: two sides in, the base up, the pointed tip down over the front.
    About 350 wide, 290 high. Lopsided on purpose: with the midrib in the middle it reads as a beetle's wing cases."""
    body = blob([(-166, -70), (-60, -104), (70, -112), (160, -84), (178, 10), (158, 112), (60, 132), (-60, 138), (-150, 122), (-176, 30)])
    under = [(line((-176, 62), (-92, 78), (-22, 138), smooth=True), OUTLINE, INK)]
    # the leaf's point, swung to one side
    flap = blob([(-172, -84), (-96, -116), (10, -128), (110, -118), (176, -78), (190, -10), (184, 52), (182, 110), (208, 176, 1), (138, 148), (88, 108), (30, 88), (-34, 50), (-92, 40), (-146, -6), (-182, -40)])
    veins = [(line((-112, -114), (-20, -60), (78, 22), (150, 108), (204, 172), smooth=True), OUTLINE, INK),
             (line((20, -126), (98, -60), (152, 20), (176, 104), smooth=True), DETAIL, INK), (line((-164, -56), (-70, -10), (30, 48), (112, 112), smooth=True), DETAIL, INK)]
    out = [Part(pid, body, fill=LEAF_L, details=under), Part(pid + "_tip", flap, fill=LEAF, details=veins)]
    return out


def open_mix(pid="mix", wedges=4):
    """The parcel laid open: one whole leaf, lime smeared toward its tip, wedges of areca in a row across the middle."""
    smear = blob([(-150, 62, 1), (-96, 84), (-60, 70, 1), (-34, 96), (-8, 88, 1), (-4, 130), (18, 150, 1), (10, 190), (16, 236, 1), (-16, 206), (-46, 184, 1), (-62, 158), (-96, 146, 1), (-112, 112)])
    out = leaf(pid) + [Part(pid + "_lime", smear, fill=SHELL, stroke=DETAIL, details=[(line((-104, 108), (-66, 128), (-34, 166), smooth=True), DETAIL, INK)])]
    for i in range(wedges):
        u = i - (wedges - 1) / 2
        out += place(turn(areca_wedge(f"{pid}_w{i}"), 6 * u + 12), u * 92 + 6, -52 - 26 * u, .58, stroke=DETAIL)
    return out


def bundle(pid="quid", fine=True):
    """A Vietnamese everyday quid: a leaf rolled round a wedge of areca, its tip wrapped over the front and its stalk pushed
    through to pin it. Upright, the open end on top; about 112 wide, 220 high, origin in the middle of the leaf."""
    mouth = Part(pid + "_mouth", ellipse(0, -44, 50, 17), fill=LEAF_L, stroke=DETAIL)
    nut = place(turn(areca_wedge(pid + "_w", fine=False, rolled=True), 6), 0, -32, .36)
    body = blob([(-51, -46, 1), (-58, 8), (-48, 62), (-18, 86), (24, 84), (50, 60), (58, 6), (51, -48, 1), (26, -34), (0, -29), (-26, -33)])
    flap = blob([(-51, -46, 1), (-58, 8), (-48, 62), (-16, 86), (18, 92), (54, 122, 1), (44, 80), (42, 34), (34, 0), (12, -31, 1), (-20, -33)])
    veins = [(line((-34, -38), (-10, 10), (18, 64), (50, 116), smooth=True), DETAIL, INK)]
    if fine:
        veins += [(line((-52, 2), (-34, 40), (-4, 74), smooth=True), DETAIL, INK), (line((-6, -30), (14, 4), (32, 56), smooth=True), DETAIL, INK)]
    peg = Part(pid + "_peg", limb([(22, 22), (70, 2)], 13, 11), fill=LEAF_L, stroke=DETAIL)
    return [mouth] + nut + [Part(pid + "_end", body, fill=LEAF_L), Part(pid + "_flap", flap, fill=LEAF, details=veins), peg]


def dashes(parts, pid, colour):
    """Only a broken outline of something, so nothing behind it is hidden."""
    ring = unary_union([p.shape for p in parts if p.shape.area > 1 and "peg" not in p.id]).convex_hull.exterior
    cuts = [substring(ring, d, d + 20) for d in range(0, int(ring.length) - 20, 36)]
    return Part(pid, rect(0, 0, .1, .1), stroke=0, details=[(g, OUTLINE, colour, "free") for g in cuts])


def pile(x, y, pid, base=3, missing=0, gap=None, r=52):
    """Quids heaped base, base-1 ... 1 on a plate, the front row lowest. missing leaves the top places empty; gap: colour of a
    dashed outline there. Ids count from the bottom row up, so a heap can be built one quid at a time (see upto)."""
    seats = [(c * 2.16 * r + row * 1.08 * r - (base - 1) * 1.08 * r, -row * r * 1.58 - 26) for row in range(base) for c in range(base - row)]
    h = base * r
    out = [Part(pid + "_plate", blob([(x - h - 70, y + r - 4, 1), (x + h + 70, y + r - 4, 1), (x + h + 20, y + r + 42), (x + h - 50, y + r + 54, 1), (x - h + 50, y + r + 54, 1), (x - h - 20, y + r + 42)]), fill=SHELL)]
    one = lambda i: place(turn(bundle(), (-7, 5, -3, 8, -5, 4)[i % 6]), x + seats[i][0], y + seats[i][1], r / 52, prefix=f"{pid}_{i}_", stroke=DETAIL)
    for i in reversed(range(len(seats) - missing)):
        out += one(i)
    if gap:
        out += [dashes(one(i), pid + "_gap", gap) for i in range(len(seats) - missing, len(seats))]
    return out


def upto(parts, k):
    """The plate's first k quids of a pile, in drawing order."""
    return [p for p in parts if "plate" not in p.id and "gap" not in p.id and int(p.id.split("_")[1]) < k]


# ---------- areca, lime ----------

def areca_whole(pid="areca"):
    """Fresh fruit, 236 wide, 300 high: smooth, round and green, with the dry calyx at the stalk end."""
    g = blob([(0, -126), (-80, -98), (-118, -4), (-94, 96), (0, 142), (94, 96), (118, -4), (80, -98)])
    cap = blob([(-16, -166, 1), (16, -166, 1), (30, -142), (84, -114), (74, -74), (34, -96), (0, -76), (-34, -96), (-74, -74), (-84, -114), (-30, -142)])
    shine = [(line((-78, 20), (-70, 62), (-42, 96), smooth=True), DETAIL, INK)]
    return [Part(pid, g, fill=LEAF_L, details=shine), Part(pid + "_cap", cap, fill=OCHRE_L)]


def areca_wedge(pid="nut", fine=True, rolled=False):
    """One of the five or six pieces a fruit is cut into, lengthwise: pale husk running to a point, the nut itself at the
    broad end, a strip of green skin down one side. 180 wide, 310 high. fine=False leaves out most of the grain, for small ones.
    rolled: as it shows in the mouth of a leaf roll, duller and with the nut higher up, so the leaf stays the main thing."""
    outer = blob([(-22, -150, 1), (-56, -84), (-84, 0), (-94, 92, 1), (-62, 146, 1), (50, 156, 1), (92, 104, 1), (90, 10), (62, -84), (24, -156, 1), (2, -140, 1)])
    skin = outer.difference(affinity.translate(outer, -19, 3)).buffer(-1).buffer(1)
    nut = poly([(-100, 26), (-52, -6), (-10, -4), (30, -30), (74, 18), (70, 100), (48, 170), (-90, 170)]).buffer(-8).buffer(8).intersection(outer)
    if rolled:
        nut = unary_union([affinity.translate(nut, 0, -58), nut]).intersection(outer)
    marks = [(skin, 0, LEAF_L), (nut, 0, OCHRE)]
    marks += [(line(*q, smooth=True), DETAIL, INK) for q in (((-14, -128), (-30, -80), (-40, -30)), ((10, -124), (4, -76), (-2, -30)), ((30, -110), (36, -70), (36, -40)))[0 if fine else 2 if rolled else 1:]]
    if fine:
        # grain all one way, in uneven steps: pairs of curved marks turn into a sleeping face
        marks += [(line(*q), DETAIL, INK) for q in (((-76, 74), (-34, 22)), ((-66, 128), (-22, 74)), ((-8, 56), (22, 18)), ((-14, 138), (50, 58)))]
    marks.append((nut.boundary.intersection(outer.buffer(-3)), DETAIL, INK))
    return [Part(pid, outer, fill=PAPER if rolled else SHELL, details=marks)]


def lime_pot(pid="pot"):
    """A plain round pot, open, heaped with white paste, and a stick with a dab on it. 300 wide."""
    body = blob([(-96, -70, 1), (-146, 0), (-136, 92), (-70, 140, 1), (70, 140, 1), (136, 92), (146, 0), (96, -70, 1)])
    paste = blob([(-92, -74, 1), (-70, -112), (-20, -126), (30, -116), (74, -108), (92, -74, 1), (0, -58)])
    stick = Part(pid + "_stick", limb([(46, -96), (128, -262)], 17, 15), fill=OCHRE, stroke=DETAIL)
    rim = Part(pid + "_rim", rect(-108, -84, 216, 28).buffer(6), fill=INDIGO)
    return [stick, Part(pid + "_paste", paste, fill=SHELL), Part(pid, body, fill=INDIGO, details=[(line((-104, 20), (-98, 74), (-66, 108), smooth=True), DETAIL, PAPER)]), rim]


def lime_dab(pid="dab"):
    g = blob([(-120, 34), (-96, -20), (-40, -38), (-10, -78), (30, -62), (52, -24), (108, -8), (124, 38), (60, 62), (-60, 62)])
    return [Part(pid, g, fill=SHELL, details=[(line((-44, -30), (-6, -14), (36, -22), smooth=True), DETAIL, INK), (line((-70, 24), (-10, 38), (60, 26), smooth=True), DETAIL, INK)])]


def tray(pid="tray", empty=False, fruit=None):
    """A low footed tray, 440 wide, seen from the front: fresh leaves on one side, areca on the other. Contents stand behind the rim."""
    small = lambda parts, x, y, k, deg, pre: place(turn(parts, deg), x, y, k, prefix=f"{pid}_{pre}", stroke=DETAIL)
    out = []
    for i, (x, y, deg) in enumerate(((-164, -96, 142), (-44, -96, -158), (-104, -110, 172))):
        out += small(leaf(), x, y, .40, deg, f"l{i}_")
    for i, (x, y, k, deg) in enumerate(((104, -112, .42, 14), (34, -70, .40, -16), (172, -66, .40, 20))):
        out += small(areca_wedge() if i else areca_whole(), x, y, k, deg, f"a{i}_")
    if fruit:  # a whole bunch beside the leaves, as on a wedding tray
        out = [p for p in out if f"{pid}_a" not in p.id] + place(areca_branch(), 96, 12, .76, prefix=pid + "_", stroke=DETAIL)
    if empty:
        out = [Part(pid + "_hollow", ellipse(0, -32, 222, 30), fill=OCHRE_L)]
    dish = blob([(-224, -30, 1), (224, -30, 1), (196, 22), (130, 42, 1), (-130, 42, 1), (-196, 22)])
    return out + [Part(pid + "_foot", poly([(-80, 38), (80, 38), (104, 82), (-104, 82)]), fill=OCHRE), Part(pid, dish, fill=OCHRE, details=[(line((-222, -8), (222, -8)), DETAIL, INK)])] + ([] if empty else small(leaf(), -122, -14, .30, 8, "front_"))


def areca_branch(pid="br"):
    """A cut bunch: one stem that forks, fruit close along each fork."""
    out, fruit = [Part(pid + "_stem", limb([(0, -330), (0, -250)], 30, 26), fill=OCHRE_L)], []
    for i, dx in enumerate((-210, -126, -42, 42, 126, 210)):
        out.append(Part(f"{pid}_fork{i}", limb([(0, -262), (dx * .7, -200), (dx, -60 - abs(dx) * .1)], 13, 9), fill=OCHRE_L, stroke=DETAIL))
        fruit += [(dx * (.62 + .13 * j) + (-1) ** j * 24, -186 + 50 * j + 17 * (-1) ** i) for j in range(4)]
    for i, (x, y) in enumerate(sorted(fruit, key=lambda q: q[1])):
        out += place(areca_whole(), x, y, .25, prefix=f"{pid}_f{i}_", stroke=DETAIL)
    return out


# ---------- hands ----------

def open_hand(pid="hand", spread=0.0, thumb=1.0, sleeve=OCHRE, arm=900, curl=0.0, back=False):
    """A left palm, fingers up, origin mid-palm; 370 wide, fingertips 580 above. Mirror it for a right hand.
    spread: 0 fingers together, 1 wide. thumb: how far it stands off. curl: shortens the fingers as they bend to us."""
    mix = lambda a, b, t: (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
    base = [(-112, -150), (-18, -172), (76, -156), (156, -104)]
    shut, wide = [(-122, -500), (-24, -566), (76, -516), (164, -392)], [(-182, -506), (-22, -580), (136, -524), (266, -380)]
    tips = [mix(mix(a, b, spread), c, curl) for a, b, c in zip(shut, wide, base)]
    widths = [(96, 76), (98, 78), (96, 76), (86, 66)]
    fingers = [limb([b, t], *w) for b, t, w in zip(base, tips, widths)]
    t0, t1 = (-140, 60), mix((-176, -190), (-350, -150), thumb)
    palm = blob([(-160, -150), (-60, -196), (60, -192), (160, -140), (202, -60), (200, 40), (160, 170), (122, 260), (118, 420, 1), (-112, 420, 1), (-116, 270), (-168, 150), (-196, 20), (-184, -80)])
    g = unary_union([palm, limb([t0, mix(t0, t1, .55), t1], 116, 78)] + fingers)
    g = g.buffer(9).buffer(-9)
    seams = []
    for i in range(3):  # where two fingers touch
        a, b = mix(base[i], base[i + 1], .5), mix(tips[i], tips[i + 1], .5)
        end = mix(a, b, .9 - .12 * (i == 2))
        if spread < .5:
            seams.append((line(a, end), OUTLINE, INK))
    seams += [(line((-64, 200), (-44, 60), (-96, -40), (-176, -70), smooth=True), DETAIL, INK), (line((-176, -96), (-60, -50), (70, -30), (176, -64), smooth=True), DETAIL, INK)]
    if back:  # knuckles in place of the lines of the palm
        seams = seams[:3] + [(line((x - 22, y), (x, y - 9), (x + 22, y), smooth=True), DETAIL, INK) for x, y in base]
    out = [Part(pid, g, fill=PAPER, details=seams)]
    if sleeve:
        cuff = poly([(-160, 330), (164, 330), (230, arm), (-226, arm)])
        out.append(Part(pid + "_sleeve", cuff, fill=sleeve, details=[(line((-160, 366), (164, 366)), DETAIL, PAPER if sleeve == INDIGO else INK)]))
    return out


def pointing_hand(pid="point", sleeve=INDIGO, arm=700):
    """Back of a right hand from below, index finger out, the others folded. The fingertip is the origin."""
    fist = blob([(-52, 300), (-30, 246), (60, 232), (150, 250), (204, 300), (214, 400), (182, 500), (150, 560), (150, 700, 1), (-30, 700, 1), (-34, 560), (-78, 470), (-84, 380)])
    index = limb([(-14, 330), (-8, 170), (0, 32)], 90, 62)
    thumb = limb([(-50, 470), (-104, 390), (-96, 300)], 84, 62)
    g = unary_union([fist, index, thumb]).buffer(10).buffer(-10)
    marks = [(line((x, 246 + d), (x - 4, 318 + d), smooth=True), OUTLINE, INK) for x, d in ((38, -6), (100, 4), (158, 22))]
    marks += [(line((-28, 78), (22, 78)), DETAIL, INK)]
    marks[-1] = (line((-22, 176), (4, 184), (30, 176), smooth=True), DETAIL, INK)
    nail = (ellipse(1, 30, 17, 22).intersection(rect(-30, 0, 60, 46)).boundary, DETAIL, INK)
    return [Part(pid, g, fill=PAPER, details=marks + [nail]), Part(pid + "_sleeve", poly([(-74, 620), (196, 620), (270, arm + 400), (-130, arm + 400)]), fill=sleeve, details=[(line((-74, 656), (200, 656)), DETAIL, PAPER)])]


def fused(pid, base, fingers, extra=()):
    """One hand from a palm and its fingers: (path, width at the root, width at the tip). Each finger keeps its own outline
    where it crosses the hand, and opens into the palm at its root. Later fingers lie over earlier ones."""
    limbs = [limb(pts, a, b) for pts, a, b in fingers]
    seams = []
    for i, ((pts, a, _), f) in enumerate(zip(fingers, limbs)):
        under = unary_union([base] + limbs[:i])
        edge = f.boundary.intersection(under.buffer(-2)).difference(ellipse(*pts[0], a * .62, a * .62))
        for g in limbs[i + 1:]:
            edge = edge.difference(g)
        seams.append((edge, OUTLINE, INK))
    return Part(pid, unary_union([base] + limbs).buffer(5).buffer(-5), fill=PAPER, details=seams + list(extra))


def pinch(gx=0, gy=0, sleeve=OCHRE):
    """A right hand from below right, holding something thin at (gx, gy) between thumb and first finger, the other three curled
    under. Returns (behind, front); the thing held goes between them."""
    mv = lambda ps: [p.moved(lambda g: affinity.translate(g, gx, gy)) for p in ps]
    back = [Part("hand_r", limb([(210, 70), (96, 60), (-16, 74)], 76, 58), fill=PAPER)]
    palm = blob([(150, -40), (226, -50), (292, 10), (326, 120), (372, 250), (452, 400, 1), (290, 484, 1), (222, 350), (150, 290), (120, 190), (110, 60)])
    hand = fused("thumb_r", palm, [([(246, 262), (150, 262), (112, 214)], 78, 60), ([(244, 196), (116, 202), (72, 146)], 82, 62),
                                   ([(226, 0), (112, -72), (4, 2)], 84, 58), ([(222, 214), (118, 130), (2, 58)], 94, 62)],
                 [(line((88, -58), (104, -42), (126, -38), smooth=True), DETAIL, INK), (line((94, 92), (82, 104), (78, 122), smooth=True), DETAIL, INK)])
    return mv(back), mv([hand, Part("sleeve_r", poly([(262, 436), (478, 326), (720, 760), (350, 760)]), fill=sleeve)])


def grip(x, y, fill, flip=False, above=False):
    """A hand that holds a tray at its right rim, fingers under it, thumb over it: (behind the tray, in front of it).
    above: the arm comes down from above instead of from the side, and the caller draws the sleeve."""
    f = lambda ps: place(ps, x, y, 1, flip=flip, prefix="l_" if flip else "r_")
    under = [Part(f"finger{i}", limb([(96, 24 + 16 * i), (-10, 72 + 20 * i), (-132 + 34 * i, 84 + 27 * i)], 58, 44), fill=PAPER) for i in range(3)]
    palm = blob([(214, -84, 1), (120, -58), (56, -28), (34, 30), (52, 92), (108, 112), (170, 84), (240, 26, 1)])
    if above:
        palm = blob([(72, -196, 1), (44, -110), (28, -20), (44, 64), (96, 104), (150, 74), (178, -20), (196, -160, 1)])
    hand = fused("hand", palm, [([(104, -20), (26, -34), (-66, -14)], 74, 50)], [(line((-62, -28), (-48, -14), (-56, 0), smooth=True), DETAIL, INK), (line((62, 50), (84, 62), (104, 58), smooth=True), DETAIL, INK)])
    return f(under), f([hand] if above else [hand, Part("sleeve", poly([(176, -112), (236, 52), (900, -40), (900, -330)]), fill=fill)])
