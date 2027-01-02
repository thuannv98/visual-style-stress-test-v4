"""The rest of the betel stills.

    python3 illustration/beat_betel_more.py
"""
import math

from shapely import affinity
from shapely.ops import unary_union

from beat_betel import WALL, offering, refusing, scene, sitter, sleeve
from beat_teeth import pinch
from betel import LEAF_L, areca_branch, areca_half, areca_whole, leaf, lime_dab, open_hand, parcel, pile, pointing_hand, recolour_fruit, roll, tray, turn
from smiles import head
from svgkit import (DETAIL, H, INDIGO, INDIGO_L, INK, INK_L, OCHRE, OCHRE_L, OUTLINE, PAPER, RED, SHELL, W, Part, blob,
                    ellipse, limb, line, place, poly, rect, tint)

WARM = tint("vermilion")


def free(pid, *details):
    return Part(pid, rect(0, 0, .1, .1), stroke=0, details=[(g, w, c, "free") for g, w, c in details])


def quid(pid="quid"):
    """One everyday Vietnamese roll lying on its side, centred."""
    return roll(-92, 22, pid, r=54, run=(184, -44))


def recolour(parts, fill=None, **by_id):
    for p in parts:
        for key, c in by_id.items():
            if key in p.id:
                p.fill = c
    return parts


def small(parts, x, y, k, pid, deg=0):
    return place(turn(parts, deg), x, y, k, prefix=pid + "_", stroke=DETAIL)


# ---------- 3: the feast ----------

def villager(pid, jacket):
    """Seated cross-legged, hands on his knees, body running up out of the frame. Origin at the seat."""
    out = sitter(pid, 0, 0, jacket, SHELL, 2.7, trousers=True)
    out[0].shape = poly([(-211, -1500), (211, -1500), (205, -162), (-205, -162)])
    for s in (-1, 1):
        out += place(turn(place(open_hand(f"{pid}_h{s}", thumb=.5, sleeve=None, back=True), flip=s > 0), 180 - s * 24), s * 322, -178, .25)
        out.append(sleeve(f"{pid}_arm{s}", [(s * 196, -1500), (s * 280, -560), (s * 294, -490), (s * 296, -300)], 146, 92, jacket))
    return out


def feast():
    """Three men of one rank on one mat, so equal shares: the missing piece shows at once."""
    floor, seat, xs = 530, 650, (330, 960, 1590)
    out = [Part("beam", rect(-20, 36, W + 40, 56), fill=OCHRE_L)]
    for i, x in enumerate((15, 645, 1275, 1905)):
        out += [Part(f"post{i}", rect(x - 48, -20, 96, floor + 10), fill=OCHRE_L), Part(f"stone{i}", rect(x - 74, floor - 34, 148, 50).buffer(6), fill=INK_L)]
    out.append(Part("floor", rect(-20, floor, W + 40, H), fill=OCHRE_L))
    out.append(Part("mat", poly([(50, 600), (1870, 600), (1990, 1020), (-70, 1020)]), fill=INDIGO_L, details=[(line((50 + 91 * i, 600), (-70 + 103 * i, 1020)), DETAIL, INK) for i in range(1, 20)]))
    for i, (x, c) in enumerate(zip(xs, (INDIGO, OCHRE, INK_L))):
        out += place(villager(f"m{i}", c), x, seat, .62)
        out += place(pile(0, 0, f"s{i}", missing=int(i == 1), gap=RED), x - 20, 910, .66)
    return out


# ---------- 13: hands off the scales ----------

def scales():
    """A plain two-pan balance, level. Origin at the middle of the beam."""
    out = [Part("sc_base", blob([(-130, 560, 1), (-96, 520), (-24, 500, 1), (24, 500, 1), (96, 520), (130, 560, 1)]), fill=INDIGO), Part("sc_post", rect(-15, -20, 30, 530), fill=INDIGO)]
    for s in (-1, 1):
        x = s * 270
        out.append(free(f"cords{s}", *[(line((x, 6), (x + d, 300)), DETAIL, INK) for d in (-136, 0, 136)]))
        if s < 0:  # goods in a tied bag against a brass weight
            out += [Part("bag", blob([(x - 30, 196, 1), (x - 84, 244), (x - 76, 306, 1), (x + 76, 306, 1), (x + 84, 244), (x + 30, 196, 1)]), fill=SHELL), Part("bag_top", blob([(x - 20, 190, 1), (x - 42, 150, 1), (x, 162), (x + 42, 150, 1), (x + 20, 190, 1)]), fill=SHELL), Part("tie", rect(x - 32, 184, 64, 16).buffer(4), fill=INK, stroke=DETAIL)]
        else:
            out += [Part("knob", ellipse(x, 200, 22, 20), fill=OCHRE), Part("weight", poly([(x - 44, 220), (x + 44, 220), (x + 60, 306), (x - 60, 306)]), fill=OCHRE)]
        out.append(Part(f"pan{s}", blob([(x - 146, 300, 1), (x + 146, 300, 1), (x + 96, 346), (x, 358), (x - 96, 346)]), fill=INDIGO))
    return out + [Part("sc_beam", poly([(-290, -10), (0, -24), (290, -10), (290, 10), (0, 24), (-290, 10)]), fill=INDIGO), Part("sc_pivot", ellipse(0, 0, 30, 30), fill=OCHRE)]


def traders():
    """Each takes one hand off the scales and holds a roll in the other, the right hand."""
    out = [WALL, Part("table", rect(-20, 720, W + 40, H), fill=OCHRE)] + place(scales(), 960, 216, .93)
    for s, c in ((1, INDIGO), (-1, INK_L)):  # s: the way they reach
        pid = "a" if s > 0 else "b"
        x = lambda d: 960 - s * (960 - d)
        for name, back, y, tilt in (("off", True, 440, -14), ("take", False, 880, 4)):
            h = place(open_hand(f"{pid}_{name}", thumb=.5, sleeve=c, arm=1300, back=back), flip=s > 0)
            out += place(turn(h, 90 + tilt), x(225), y, .5, flip=s < 0)
        out += place(quid(), x(300), 876, .62, prefix=pid + "_", flip=s < 0)
    return out + place(pile(0, 0, "rest", missing=2), 945, 920, .8)


# ---------- 4: the parcel alone ----------

def alone():
    return place(parcel(), 960, 540, 1.9)


# ---------- 6: the feeling ----------

def spittoon():
    """Brass: wide flared mouth, narrow neck, round belly, small foot. 260 wide, 250 high."""
    belly = blob([(-36, -60, 1), (-96, -30), (-112, 40), (-66, 100, 1), (66, 100, 1), (112, 40), (96, -30), (36, -60, 1)])
    mouth = blob([(-130, -140, 1), (-70, -96), (-38, -54, 1), (38, -54, 1), (70, -96), (130, -140, 1)])
    return [Part("sp_foot", poly([(-66, 98), (66, 98), (82, 124), (-82, 124)]), fill=OCHRE), Part("sp_belly", belly, fill=OCHRE, details=[(line((-82, 0), (-88, 36), (-68, 70), smooth=True), DETAIL, INK), (line((-104, 14), (104, 14)), DETAIL, INK)]),
            Part("sp_mouth", mouth, fill=OCHRE), Part("sp_rim", ellipse(0, -140, 131, 24), fill=INK_L)]


def warm_chest():
    bed = [Part("bed", rect(-20, 850, W + 40, 90), fill=OCHRE, details=[(line((x, 850), (x, 940)), DETAIL, INK) for x in (300, 840, 1380)]), Part("under", rect(-20, 940, W + 40, H), fill=OCHRE_L)]
    x, k = 820, 2.7
    man = sitter("man", x, 890, INDIGO_L, SHELL, k, trousers=True)
    arms = []
    for side in (-1, 1):
        h = place(turn(place(open_hand(f"h{side}", thumb=.5, sleeve=None, back=True), flip=side > 0), 180 - side * 24), x + side * 322, 712, .25)
        arms += h + [sleeve(f"arm{side}", [(x + side * 196, -60), (x + side * 280, 330), (x + side * 294, 400), (x + side * 296, 590)], 146, 92, INDIGO_L)]
    # a plain patch with short rays: rings read as a target, waves as an intestine
    cy = 300
    rays = [line((x + 104 * math.cos(t), cy + 104 * math.sin(t)), (x + 140 * math.cos(t), cy + 140 * math.sin(t))) for t in [math.pi * k / 6 for k in range(12)]]
    glow = Part("glow", ellipse(x, cy, 78, 78), fill=OCHRE, stroke=0, details=[(g, OUTLINE, OCHRE, "free") for g in rays])
    return bed + man + arms + [glow] + place(spittoon(), 1500, 824, 1.15)


# ---------- 7: the shadow ----------

def nut_shape(x, y, k):
    return affinity.scale(ellipse(x, y, 150, 156), k, k, origin=(x, y))


def long_shadow():
    table = Part("table", rect(-20, 800, W + 40, H), fill=OCHRE_L)
    return [table, Part("shadow", unary_union([ellipse(590, 850, 120, 14), nut_shape(1010, 420, 2.3)]).convex_hull, fill=INK_L, stroke=0)] + place(areca_half(), 560, 690, 1.15)


# ---------- 9: accept or refuse ----------

def within(parts, y0, y1):
    """Keep only what falls between y0 and y1, for a split frame."""
    pane = rect(-20, y0, W + 40, y1 - y0)
    for p in parts:
        p.shape = p.shape.intersection(pane)
        p.details = [(d[0].intersection(pane), *d[1:]) for d in p.details]
    return [p for p in parts if not p.shape.is_empty]


def thread():
    """Two bands, so that every arm comes in from its own side of the frame."""
    half, k = H / 2, .46
    out = [Part("wall_t", rect(-20, -20, W + 40, half + 20), fill=OCHRE_L, stroke=0), Part("wall_b", rect(-20, half, W + 40, half + 20), fill=INDIGO_L, stroke=0)]
    out += within(offering(400, 270, k, gift=[]) + place(offering(0, 0, k, gift=quid(), sleeve=INK_L), 1520, 270, flip=True, prefix="t_"), -20, half)
    out += within(place(offering(400, half + 270, k, gift=quid()), prefix="r_") + place(refusing(1500, half + 320, .46, 6), prefix="r_"), half, H + 20)
    out.append(free("bond", (line((270, 350), (560, 450), (960, 485), (1360, 450), (1650, 350), smooth=True), OUTLINE, RED)))
    out.append(free("dropped", (line((270, half + 350), (440, half + 455), (700, half + 470), (820, half + 400), (760, half + 350), (700, half + 400), (800, half + 480), (1080, half + 440), (1200, half + 480), smooth=True), OUTLINE, RED)))
    return out + [free("divide", (line((-20, half), (W + 20, half)), OUTLINE, INK))]


# ---------- 10: just the leaf ----------

def cup(x, y, w, h, pid, fill=SHELL):
    return [Part(pid, blob([(x - w / 2, y - h, 1), (x + w / 2, y - h, 1), (x + w * .44, y - h * .3), (x + w * .3, y, 1), (x - w * .3, y, 1), (x - w * .44, y - h * .3)]), fill=fill)]


def just_the_leaf():
    """A long low lacquered box about twice as long as deep, holding leaves and three silver cups: nut, lime, gambier."""
    L, R, top, base = 430, 1290, 640, 900
    out = [WALL, Part("table", rect(-20, base - 30, W + 40, H), fill=OCHRE)]
    for i, (x, deg) in enumerate(((530, 168), (600, 180), (670, 192))):
        out += small(leaf(), x, 600, .46, f"l{i}", deg)
    out += small(areca_half(), 800, 560, .40, "n0") + small(areca_half(), 888, 566, .40, "n1", 70)
    out += cup(845, 700, 210, 110, "cup_nut")
    out += small(lime_dab(), 1030, 580, .62, "lime") + cup(1030, 700, 150, 100, "cup_lime")
    out += [Part("gambier", blob([(1130, 606), (1150, 556), (1186, 540), (1228, 560), (1244, 606)]), fill=INK_L, stroke=DETAIL)] + cup(1188, 700, 150, 100, "cup_gambier")
    box = Part("box", poly([(L, top), (R, top), (R - 16, base), (L + 16, base)]), fill=INK, details=[(line((L + 44, top + 48), (R - 44, top + 48), (R - 56, base - 48), (L + 56, base - 48), (L + 44, top + 48)), DETAIL, OCHRE),
              *[(line((x, top + 128 - 34), (x + 42, top + 128), (x, top + 128 + 34), (x - 42, top + 128), (x, top + 128 - 34)), DETAIL, OCHRE) for x in range(L + 130, R - 80, 120)]])
    out += [Part("box_foot", poly([(L + 30, base - 4), (R - 30, base - 4), (R - 44, base + 34), (L + 44, base + 34)]), fill=INK, stroke=DETAIL), box]
    # the guest's hand, from above, holds one leaf by its stalk
    gx, gy = 1500, 250
    back, front = pinch(0, 0)
    flip = lambda ps: place(turn(ps, 180), gx, gy, .62, flip=True)
    out += recolour(flip(back), sleeve=INK_L)
    out += place(leaf(), gx + 24, gy + 188, .62, prefix="held_")
    out += recolour(flip(front), sleeve=INK_L)
    # the host's hand, at ease on the table
    return out + place(turn(place(open_hand("host", thumb=.6, sleeve=INDIGO, arm=900, back=True), flip=False), 84), 150, 990, .38)


# ---------- 11: nobody offered ----------

def figure(pid, jacket, cloth, back=False, tilt=0):
    """Sitting on the floor with a head, front or back view. Plain top, plain wrap, hair knotted: a guess, kept plain."""
    from characters import arm, shoulder_seam
    lap = blob([(-78, -84, 1), (-130, -82), (-170, -56), (-172, -24), (-140, -2), (0, 4), (140, -2), (172, -24), (170, -56), (130, -82), (78, -84, 1), (0, -76)])
    pale = PAPER if cloth in (INDIGO, INK, INK_L) else INK
    body = blob([(-28, -262, 1), (-64, -246), (-70, -170), (-76, -60, 1), (76, -60, 1), (70, -170), (64, -246), (28, -262, 1), (0, -256 if back else -246)])
    neck = blob([(-17, -290, 1), (17, -290, 1), (18, -262), (24, -258, 1), (0, -246), (-24, -258, 1), (-18, -262)])
    ps = [Part("lap", lap, fill=cloth, details=[(line((-40, -70), (-90, -40), (-140, -34), smooth=True), DETAIL, pale), (line((50, -68), (96, -42), (142, -36), smooth=True), DETAIL, pale)]), Part("body", body, fill=jacket), Part("neck", neck, stroke=DETAIL)]
    a, b = arm(-1, (-52, -230), (-98, -160), (-88, -96), jacket, w=(44, 38, 40)), arm(1, (52, -230), (98, -160), (88, -96), jacket, w=(44, 38, 40))
    for q, side in ((a, -1), (b, 1)):  # real fingers, as in the close-ups
        q[0] = place(turn(place(open_hand("hand", thumb=.5, sleeve=None, back=True), flip=side > 0), 180 + side * 14), side * 84, -62, .088, prefix=f"s{side}_", stroke=DETAIL)[0]
    ps = (a + b + ps if back else ps + a + b)
    for q, sx in ((a, -1), (b, 1)):
        seam = shoulder_seam([p for p in ps if p.id == "body"][0], q[-1], (sx * 44, -232), 40)
        seam.shape = seam.shape.difference(neck.buffer(3))
        ps.append(seam)
    if back:  # the back of a head is all hair
        hd = [Part("ears", unary_union([ellipse(s * 172, 24, 24, 42) for s in (-1, 1)]), stroke=DETAIL), Part("hair", blob([(-172, 20), (-186, -90), (-120, -204), (0, -236), (120, -204), (186, -90), (172, 20), (116, 150), (0, 196), (-116, 150)]), fill=INK, stroke=DETAIL),
              Part("knot", ellipse(0, -20, 86, 74), fill=INK, stroke=DETAIL, color=PAPER)]
    else:
        hd = [Part("knot", ellipse(20, -262, 74, 62), fill=INK, stroke=DETAIL)] + [p for p in head(None, eye="down", small=True, style="short") if not p.id.startswith("mouth")]
    for p in hd:
        if p.id == "head_face":
            p.details = p.details[:2]  # the eyes only: the small nose arc reads as a mouth
    ps += [p.moved(lambda g: affinity.translate(affinity.rotate(affinity.scale(g, .25, .25, origin=(0, 0)), tilt, origin=(0, 50)), 0, -334)) for p in hd]
    for p in ps:
        p.id = f"{pid}_{p.id}"
    return ps


def forgotten():
    mat = poly([(120, 800), (1800, 800), (1930, 1020), (-10, 1020)])
    out = [Part("floor", rect(-20, 690, W + 40, H), fill=OCHRE_L), Part("mat", mat, fill=SHELL, details=[(line((120 + 84 * i, 800), (-10 + 97 * i, 1020)), DETAIL, INK) for i in range(1, 20)])]
    return out + place(figure("host", INDIGO, INK_L, tilt=5), 420, 910, 1.85) + place(figure("guest", OCHRE, INDIGO_L, back=True, tilt=7), 1500, 910, 1.85) + place(tray(empty=True), 960, 880, 1.15)


# ---------- 14: a wedding promise ----------

def grip(x, y, fill, flip=False):
    """A hand that holds a tray at its right rim, thumb over it: (behind the tray, in front of it)."""
    f = lambda ps: place(ps, x, y, 1, flip=flip, prefix="l_" if flip else "r_")
    under = [Part("fingers", limb([(64, 10), (-16, 60), (-116, 76)], 92, 52))]
    hand = unary_union([limb([(190, -40), (96, -10), (52, 16)], 92, 106), limb([(84, -26), (24, -14), (-60, 0)], 72, 46)]).buffer(10).buffer(-10)
    return f(under), f([Part("hand", hand), Part("sleeve", poly([(150, -104), (210, 34), (900, -60), (900, -330)]), fill=fill)])


def promise(fruit=OCHRE_L):
    cx, cy, k = 960, 800, 1.55
    half = 224 * k
    ub, uf = grip(cx + half + 26, cy - 36, OCHRE)
    lb, lf = grip(cx - half - 26, cy - 36, INDIGO, True)
    # the cloth lifted off by its middle, its hem still over one side
    px, py = 800, 150
    cloth = blob([(px, py + 10, 1), (px - 66, py + 120), (px - 150, py + 260), (px - 300, py + 372, 1), (px - 210, py + 400), (px - 130, py + 352), (px - 50, py + 396), (px + 40, py + 348), (px + 130, py + 392), (px + 250, py + 340, 1), (px + 130, py + 230), (px + 62, py + 110)])
    folds = [(line((px - 4, py + 30), (px - 60, py + 190), (px - 130, py + 340), smooth=True), DETAIL, INK), (line((px + 4, py + 30), (px + 20, py + 180), (px - 30, py + 370), smooth=True), DETAIL, INK), (line((px + 12, py + 40), (px + 70, py + 190), (px + 120, py + 360), smooth=True), DETAIL, INK)]
    back, front = pinch(0, 0)
    lift = lambda ps: recolour(place(turn(ps, 180), px + 6, py + 20, .5, flip=True, prefix="p_"), sleeve=OCHRE)
    return [WALL] + ub + lb + place(tray(fruit=fruit), cx, cy, k) + uf + lf + lift(back) + [Part("cloth", cloth, fill=RED, details=folds)] + lift(front)


# ---------- 15: the swap ----------

def packet():
    """A cigarette packet, open, three cigarettes up. No brand, no writing."""
    sticks = [Part(f"cig{i}", rect(x, y, 34, 200), fill=SHELL, stroke=DETAIL, details=[(rect(x, y, 34, 200).intersection(rect(x, y, 34, 58)), 0, OCHRE), (line((x, y + 58), (x + 34, y + 58)), DETAIL, INK)]) for i, (x, y) in enumerate(((-62, -250), (-18, -300), (26, -236)))]
    return sticks + [Part("packet", rect(-110, -130, 220, 300), fill=INDIGO, details=[(line((-110, -62), (110, -62)), DETAIL, PAPER), (rect(-110, 10, 220, 70), 0, SHELL)])]


def small_box():
    return [Part("sb", blob([(-100, -26, 1), (100, -26, 1), (94, 50), (60, 72, 1), (-60, 72, 1), (-94, 50)]), fill=OCHRE, details=[(line((-98, 6), (98, 6)), DETAIL, INK)]), Part("sb_lid", blob([(-108, -26, 1), (-88, -66), (0, -86), (88, -66), (108, -26, 1)]), fill=OCHRE), Part("sb_knob", ellipse(0, -92, 17, 15), fill=OCHRE, stroke=DETAIL)]


def swap():
    shelf = 760
    out = [Part("shelf", rect(-20, shelf, W + 40, H), fill=OCHRE_L)]
    out += place(tray(), 150, 690, .95, prefix="a_") + place(packet(), 470, 590, 1.12)
    out.append(free("arrow", (line((330, 300), (150, 300)), OUTLINE, INK), (line((190, 264), (150, 300), (190, 336)), OUTLINE, INK)))
    # her own box, kept in both hands
    x = 980
    out += place(small_box(), x, 610, 1.2)
    for s in (-1, 1):
        palm = unary_union([limb([(s * 190, 130), (s * 150, 40), (s * 100, -30)], 96, 62), limb([(s * 150, 60), (s * 70, 52), (s * 14, 46)], 74, 54), limb([(s * 160, 90), (s * 76, 104), (s * 20, 100)], 70, 52)]).buffer(8).buffer(-8)
        out += place([Part(f"her{s}", palm, details=[(line((s * 96, 78), (s * 20, 74)), OUTLINE, INK)]), Part(f"her_sleeve{s}", poly([(s * 128, 128), (s * 250, 84), (s * 330, 420), (s * 110, 420)]), fill=INK_L)], x, 610, 1.1)
    return out + place(tray(), 1580, 690, 1.15, prefix="b_")


# ---------- 16: the schoolroom ----------

def schoolroom():
    board = Part("board", rect(300, 60, 980, 430), fill=INK)
    frame = Part("frame", rect(270, 30, 1040, 490), fill=OCHRE)
    desk = [Part("desk", poly([(-20, 690), (W + 20, 690), (W + 20, 860), (-20, 860)]), fill=OCHRE_L), Part("front", rect(-20, 860, W + 40, H), fill=OCHRE, details=[(line((x, 860), (x, H)), DETAIL, INK) for x in (480, 1440)])]
    book = Part("book", poly([(250, 730), (600, 716), (660, 810), (270, 826)]), fill=SHELL, details=[(line((270 + 12 * i, 750 + 20 * i), (590 + 14 * i, 738 + 19 * i)), DETAIL, INDIGO_L) for i in range(4)])
    ink = [Part("well", blob([(150, 740, 1), (220, 740, 1), (232, 800), (210, 816, 1), (160, 816, 1), (138, 800)]), fill=INDIGO), Part("well_ink", ellipse(185, 740, 35, 9), fill=INK, stroke=DETAIL)]
    finger = place(turn(pointing_hand(sleeve=SHELL), 205), 1130, 640, .74)
    recolour(finger, sleeve=SHELL)
    return [frame, board] + desk + [book] + ink + place(quid(), 960, 748, 1.0) + finger


# ---------- 17: a very good answer ----------

def good_answer():
    shadow = Part("shadow", nut_shape(600, 560, 3.1), fill=INK_L, stroke=0)
    dark = place(tray(), 600, 720, 1.5)
    for p in dark:  # inside the shadow everything is one grey, drawn in paper lines
        p.fill, p.color = INK_L, PAPER
        p.details = [(g, w, PAPER) for g, w, *_ in p.details if g.geom_type not in ("Polygon", "MultiPolygon")]
    return [shadow] + dark + refusing(1500, 660, .98, 4, spread=.25)


# ---------- 18: the wedding tray ----------

def wedding_tray(fruit=OCHRE_L):
    """The fruit is a pale yellow: it is green in life, but green belongs to the leaf."""
    cx, cy = 690, 800
    out = [Part("table", rect(-20, 860, W + 40, H), fill=OCHRE_L)]
    for i in range(9):
        u = (i - 4) / 4
        out += small(leaf(), cx + u * 330, cy - 120 + 40 * abs(u), .46, f"bk{i}", 180 + u * 62)
    br = place(areca_branch(), cx, cy - 50, 1.25)
    recolour_fruit(br, fruit)
    out += br
    for i in range(8):
        out += small(leaf(), cx - 315 + i * 90, cy - 20, .33, f"fr{i}", 8 * (1 if i < 4 else -1))
    dish = blob([(cx - 450, cy, 1), (cx + 450, cy, 1), (cx + 400, cy + 60), (cx + 300, cy + 84, 1), (cx - 300, cy + 84, 1), (cx - 400, cy + 60)])
    out += [Part("dish", dish, fill=RED), Part("dish_foot", poly([(cx - 170, cy + 80), (cx + 170, cy + 80), (cx + 200, cy + 130), (cx - 200, cy + 130)]), fill=RED)]
    share = place(open_hand("kin", thumb=.5, curl=.1, sleeve=INK_L), flip=True)
    out += place(turn(share, -90), 1560, 520, .62)
    gift = areca_whole()
    gift[0].fill = fruit
    return out + place(turn(leaf(), 70), 1500, 510, .42, prefix="g_") + place(gift, 1560, 530, .42, prefix="g_")


# ---------- 19: the coffee ----------

def paper_cup():
    body = poly([(-92, -110), (92, -110), (66, 170), (-66, 170)]).buffer(-8).buffer(8)
    band = poly([(-86, -44), (86, -44), (73, 92), (-73, 92)])
    lid = unary_union([rect(-106, -140, 212, 34).buffer(6), poly([(-88, -144), (88, -144), (78, -182), (-78, -182)]).buffer(4)])
    return [Part("cup", body, fill=SHELL), Part("band", band, fill=OCHRE), Part("lid", lid, fill=INK_L, details=[(line((-106, -142), (106, -142)), DETAIL, PAPER)])]


def coffee():
    return [WALL] + offering(720, 560, .95, gift=paper_cup())


if __name__ == "__main__":
    for n, f in ((3, feast), (4, alone), (6, warm_chest), (7, long_shadow), (9, thread), (10, just_the_leaf), (11, forgotten), (13, traders), (14, promise), (15, swap), (16, schoolroom), (17, good_answer), (18, wedding_tray), (19, coffee)):
        scene(f"beat{n:02}", f())
    scene("beat18_green_fruit", wedding_tray(LEAF_L))
    scene("beat14_green_fruit", promise(LEAF_L))
