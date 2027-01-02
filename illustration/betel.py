"""The betel set: leaf, folded parcel, rolled quid, areca fruit, lime pot, tray, and the hands that hold them.

Green belongs to the betel leaf and to nothing else in the palette's use.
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
    under = [(line((-176, 62), (-92, 78), (-22, 138), smooth=True), OUTLINE, INK), (line((-162, 98), (-112, 106), (-78, 132), smooth=True), DETAIL, INK)]
    # the leaf's point, swung to one side, with the wavy edge of a real leaf
    flap = blob([(-172, -84), (-96, -116), (10, -128), (110, -118), (176, -78), (190, -10), (180, 52), (172, 104), (192, 158, 1), (138, 142), (88, 104), (30, 88), (-34, 50), (-92, 40), (-146, -6), (-182, -40)])
    rib = [(-112, -114), (-20, -60), (78, 22), (150, 108), (188, 154)]
    veins = [(line(*rib, smooth=True), OUTLINE, INK)]
    for pts in (((-30, -124), (50, -62), (126, 20), (162, 100)), ((66, -124), (128, -60), (164, 20), (170, 90)), ((-162, -60), (-70, -10), (30, 52), (118, 110))):
        veins.append((line(*pts, smooth=True), DETAIL, INK))
    return [Part(pid, body, fill=LEAF_L, details=under), Part(pid + "_tip", flap, fill=LEAF, details=veins)]


def roll(x, y, pid, r=52, run=(86, -58), dashed=False, colour=INK):
    """A Vietnamese everyday quid: a small firm cylinder of leaf, seen from the end. run: how far its body goes back."""
    back = ellipse(x + run[0], y + run[1], r * .94, r * .94)
    face = ellipse(x, y, r, r)
    if dashed:  # lines only, so nothing behind it is hidden
        ring = unary_union([back, face]).convex_hull.exterior
        cuts = [substring(ring, d, d + 20) for d in range(0, int(ring.length) - 20, 36)]
        return [Part(pid, rect(0, 0, .1, .1), stroke=0, details=[(g, OUTLINE, colour, "free") for g in cuts])]
    body = unary_union([back, face]).convex_hull
    n = math.hypot(*run)
    ux, uy = run[0] / n, run[1] / n
    along = lambda o: line((x - uy * o + ux * r * .6, y + ux * o + uy * r * .6), (x + run[0] - uy * o + ux * r, y + run[1] + ux * o + uy * r))
    curl = [(x + r * q * math.cos(t), y + r * q * math.sin(t)) for t, q in ((3.6 + .25 * i, .9 - .022 * i) for i in range(19))]  # the leaf's inner edge
    spiral = curl
    # a quarter of nut, turned differently in each roll: a round middle reads as sushi or an eye, a level wedge as a play button
    core = blob([(-r * .38, r * .24, 1), (-r * .30, -r * .16), (r * .02, -r * .36), (r * .40, -r * .30, 1), (r * .10, r * .02)])
    core = affinity.translate(affinity.rotate(core, (x * 7 + y * 13) % 360, origin=(0, 0)), x, y)
    return [Part(pid + "_body", body, fill=LEAF, details=[(along(-r * .35), DETAIL, INK), (along(r * .3), DETAIL, INK)]),
            Part(pid + "_end", face, fill=LEAF_L, stroke=DETAIL, details=[(core, 0, OCHRE), (core.boundary, DETAIL, INK), (line(*spiral), DETAIL, INK)])]


def pile(x, y, pid, base=3, missing=0, gap=None, r=52):
    """Rolls heaped base, base-1 ... 1 on a plate. missing leaves the top places empty; gap: colour of a dashed outline there."""
    seats = [(c * 2 * r + row * r - (base - 1) * r, -row * r * 1.72) for row in range(base) for c in range(base - row)]
    h = base * r
    out = [Part(pid + "_plate", blob([(x - h - 70, y + r - 4, 1), (x + h + 110, y + r - 4, 1), (x + h + 50, y + r + 42), (x + h - 30, y + r + 54, 1), (x - h + 60, y + r + 54, 1), (x - h - 20, y + r + 42)]), fill=SHELL)]
    for i, (dx, dy) in enumerate(seats[:len(seats) - missing]):
        out += roll(x + dx, y + dy, f"{pid}_{i}", r)
    for dx, dy in seats[len(seats) - missing:] if gap else []:
        out += roll(x + dx, y + dy, pid + "_gap", r, dashed=True, colour=gap)
    return out


# ---------- areca, lime ----------

def areca_whole(pid="areca"):
    """Ripe fruit, 230 wide, 320 high: smooth husk, with the dry calyx at the stalk end."""
    g = blob([(0, -130), (-74, -104), (-112, -10), (-92, 96), (0, 156), (92, 96), (112, -10), (74, -104)])
    cap = blob([(-16, -172, 1), (16, -172, 1), (30, -146), (88, -116), (84, -70), (36, -96), (0, -70), (-36, -96), (-84, -70), (-88, -116), (-30, -146)])
    lines = [(line((s * 66, -60), (s * 84, 10), (s * 66, 84), smooth=True), DETAIL, INK) for s in (-1, 1)]
    return [Part(pid, g, fill=OCHRE, details=lines), Part(pid + "_cap", cap, fill=OCHRE_L)]


def areca_half(pid="nut"):
    """The fruit cut across: fibrous husk round a pale seed marbled with dark lines. 300 across."""
    husk = ellipse(0, 0, 150, 156)
    fibre = [(line((118 * math.cos(a), 122 * math.sin(a)), (138 * math.cos(a + .05), 144 * math.sin(a + .05))), DETAIL, INK) for a in [2 * math.pi * k / 26 for k in range(26)]]
    seed = ellipse(0, 0, 108, 112)
    marble = []  # dark tissue runs in from the rim in uneven streaks and leaves the middle pale
    for k in range(14):
        a = 2 * math.pi * (k + .3 * math.sin(k * 2.4)) / 14
        inner, sway = (18, 66, 40, 74, 28)[k % 5], (.26, -.2, .16, .22, -.24)[k % 5]
        ring = lambda q, w: (q * math.cos(a + w), q * 1.03 * math.sin(a + w))
        mid = (112 + inner) / 2
        marble.append((limb([ring(114, 0), ring(mid + 14, sway * .8), ring(mid - 8, -sway * .3), ring(inner, sway)], 19, 6), 0, INK_L))
        if k % 2:
            marble.append((limb([ring(mid + 14, sway * .8), ring(mid, sway * .8 + .24)], 9, 4), 0, INK_L))
    return [Part(pid + "_husk", husk, fill=OCHRE, details=fibre), Part(pid, seed, fill=SHELL, details=marble)]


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
    for i, (x, y, k, deg) in enumerate(((96, -132, .36, 14), (44, -62, .36, 0), (160, -66, .36, 0))):
        out += small(areca_half() if i else areca_whole(), x, y, k, deg, f"a{i}_")
    if fruit:  # a whole bunch beside the leaves, as on a wedding tray
        out = [p for p in out if f"{pid}_a" not in p.id] + place(recolour_fruit(areca_branch(), fruit), 96, 12, .76, prefix=pid + "_", stroke=DETAIL)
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


def recolour_fruit(parts, colour):
    for p in parts:
        if p.fill == OCHRE:
            p.fill = colour
    return parts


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
