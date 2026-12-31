"""First stills of the tooth-blackening set: two smiles, white teeth in mist, a doorway, the red strip, soldiers."""
import math

from shapely import affinity
from shapely.ops import unary_union

from smiles import BLACK, LIP, WHITE, bowl, bust, head, mouth, seated
from svgkit import (DETAIL, H, INDIGO, INDIGO_L, INK, INK_L, OCHRE, OCHRE_L, OUTLINE, PAPER, RED, SHELL, W, Part, blob,
                    curve, ellipse, limb, line, place, poly, rect, write)


def scene(name, parts, amp=1.0):
    for p in parts:  # skin is bare paper, but it must still hide what is behind it
        if not p.fill and p.stroke and p.shape.area > 1 and not p.dashed:
            p.fill = PAPER
    write(name, parts, amp, folder="frames/teeth")


# ---------- 1: two smiles ----------

def two_smiles():
    out = []
    for i, (x, teeth) in enumerate(((500, WHITE), (1420, BLACK))):
        out += place(bust() + head(teeth), x, 510, 1.62, prefix=f"w{i}_")
    return out


# ---------- 5: long white teeth in mist ----------

def tooth(cx, top, w, h, up=False):
    """A long rounded tooth, not a fang. up: root at the bottom."""
    g = blob([(-w * .40, 0, 1), (-w * .5, h * .5), (-w * .47, h * .86), (-w * .2, h), (w * .2, h), (w * .47, h * .86), (w * .5, h * .5), (w * .40, 0, 1)])
    if up:
        g = affinity.scale(g, 1, -1, origin=(0, 0))
    return affinity.translate(g, cx, top)


def mist(streaks, fill, pid):
    """Flat drifting streaks with round ends, as woodblock prints draw mist. streaks: (x0, x1, y, thickness)."""
    g = unary_union([limb([(a, y), (b, y)], t) for a, b, y, t in streaks])
    return Part(pid, g.buffer(9).buffer(-18).buffer(9), fill=fill, stroke=0)


def spirit_teeth():
    ps = [Part("night", rect(-10, -10, W + 20, H + 20), fill=INDIGO, stroke=0),
          mist([(90, 700, 130, 44), (260, 980, 170, 40), (-60, 330, 210, 34)], INDIGO_L, "mist_far_a"),
          mist([(1290, 1830, 300, 40), (1500, 2000, 338, 40), (1600, 1790, 262, 34)], INDIGO_L, "mist_far_b"),
          mist([(-60, 250, 610, 40), (40, 360, 648, 34)], INDIGO_L, "mist_far_c"),
          mist([(1560, 1840, 700, 40), (1650, 2000, 738, 40)], INDIGO_L, "mist_far_d")]
    n = 8
    for i in range(n):
        u = (i - (n - 1) / 2) / ((n - 1) / 2)
        ps.append(Part(f"upper{i}", tooth(960 + u * 440, 190 - 26 * u * u, 134 - 22 * abs(u), 448 - 110 * u * u), fill=SHELL, stroke=OUTLINE))
    for i in range(n):
        u = (i - (n - 1) / 2) / ((n - 1) / 2)
        ps.append(Part(f"lower{i}", tooth(960 + u * 376, 960 - 54 * u * u, 112 - 18 * abs(u), 272 - 40 * u * u, True), fill=SHELL, stroke=OUTLINE))
    ps += [mist([(300, 1420, 190, 74), (440, 1660, 238, 66), (700, 1180, 282, 44), (900, 1560, 160, 56)], PAPER, "mist_top"),
           mist([(420, 1500, 930, 64), (240, 1120, 976, 56), (900, 1700, 884, 50), (1180, 1420, 842, 34)], PAPER, "mist_low")]
    return ps


# ---------- 9: the girl in the doorway ----------

def thatch():
    edge = [(-20, 236)]
    for i in range(0, 78):  # bundles of straw cut roughly level
        x, y = i * 25.5, 236 + 9 * math.sin(i * 2.3) + 5 * math.sin(i * 5.1)
        edge += [(x, y), (x + 22, y + 3), (x + 24, y - 4)]
    roof = poly([(-20, -20)] + edge + [(W + 60, -20)])
    straw = [(line((x, 18 + (x * 7) % 60), (x - 8, 96 + (x * 5) % 50)), DETAIL, INK) for x in range(20, W, 62)]
    straw += [(line((x, 158), (x - 6, 226)), DETAIL, INK) for x in range(40, W, 48)]
    return Part("thatch", roof, fill=OCHRE, details=straw)


def doorway():
    step, ground = 838, 984
    wall = [Part("wall", rect(-20, 200, W + 40, step - 190), fill=PAPER, stroke=0,
                 details=[(line((x, y), (x + 26, y - 7)), DETAIL, INK) for x, y in ((130, 330), (250, 560), (90, 700), (300, 340), (210, 770), (1600, 330), (1740, 520), (1640, 690), (1820, 760), (1810, 360))])]
    room = [Part("room", rect(570, 200, 920, step - 200), fill=INDIGO_L, stroke=OUTLINE)]
    posts = [Part(f"post_{i}", rect(x, 200, 44, step - 200), fill=OCHRE, stroke=OUTLINE, details=[(line((x, y), (x + 44, y)), DETAIL, INK) for y in (400, 610)]) for i, x in enumerate((538, 1478))]
    base = [Part("step", rect(-20, step, W + 40, ground - step), fill=OCHRE_L, stroke=OUTLINE),
            Part("yard", rect(-20, ground, W + 40, H), fill=PAPER, stroke=OUTLINE, details=[(line((x, y), (x + 34, y)), DETAIL, INK) for x, y in ((150, 1040), (520, 1052), (1310, 1046), (1700, 1036))])]
    girl = seated(OCHRE, INK, head(None, wrap=INK, small=True, tail=True), tilt=4, prefix="girl_")
    older = seated(INK_L, INK, head(BLACK, eye="smile", small=True, kerchief=True, older=True, smile=.72), tilt=-5, arms="bowl", prefix="older_")
    older += [p.moved(lambda g: g) for p in bowl(0, -96)]
    k = 1.42
    return wall + room + posts + [thatch()] + base + place(older, 1230, step + 4, k) + place(girl, 860, step + 4, k * .94)


# ---------- 11: the red strip ----------

def red_strip():
    s, cx, cy = 3.5, 760, 80
    face = place(bust() + head([RED] * 4 + [SHELL] * 4, wrap=INK, eye="down", smile=.82, drop=16), cx, cy, s)
    sky = [Part("night", rect(-10, -10, W + 20, H + 20), fill=INDIGO, stroke=0)]
    moon = Part("moon", ellipse(1690, 190, 92, 92).difference(ellipse(1732, 160, 84, 84)), fill=SHELL, stroke=OUTLINE)
    # A strip cut from a palm leaflet, about to be pressed on: we see the side with the paste. Drawn level, then turned.
    leaf_g = blob([(0, 0, 1), (60, -46), (180, -66), (400, -64), (640, -56, 1), (640, 56, 1), (400, 66), (180, 66), (60, 46)])
    paste_g = blob([(26, 2), (74, -30), (150, -46), (240, -40), (330, -48), (420, -38), (452, -4), (424, 34), (340, 46), (250, 38), (160, 48), (80, 32)])
    veins = [(line((10, 0), (640, 0)), OUTLINE, INK)] + [(line((40, d * .7), (150, d), (640, d * .9), smooth=True), DETAIL, INK) for d in (-54, 54)]
    tip, turn = (850, 572), 13
    put = lambda g: affinity.translate(affinity.rotate(g, turn, origin=(0, 0)), *tip)
    leaf, paste = Part("leaf", leaf_g, fill=OCHRE_L, stroke=OUTLINE, details=veins).moved(put), Part("paste", paste_g, fill=RED, stroke=DETAIL).moved(put)
    gx, gy = put(line((560, 0), (561, 0))).coords[0]  # where she holds it
    # finger behind the leaf, thumb in front, the others curled
    fist = unary_union([ellipse(gx + 200, gy + 120, 118, 100, 30), limb([(gx + 210, gy + 150), (gx + 330, gy + 290), (gx + 420, gy + 420)], 150, 172),
                        limb([(gx + 190, gy + 60), (gx + 140, gy - 40), (gx + 20, gy - 62)], 84, 58)]).buffer(16).buffer(-16)
    curled = [(line((gx + 150 + 42 * i, gy + 206 + 14 * i), (gx + 118 + 46 * i, gy + 176 + 18 * i), (gx + 134 + 46 * i, gy + 142 + 22 * i), smooth=True), DETAIL, INK) for i in range(2)]
    hand = Part("hand", fist, stroke=OUTLINE, details=curled)
    thumb = Part("thumb", limb([(gx + 190, gy + 112), (gx + 100, gy + 76), (gx + 4, gy + 14)], 84, 60), stroke=OUTLINE)
    sleeve = Part("sleeve", poly([(gx + 250, gy + 330), (gx + 440, gy + 190), (gx + 640, gy + 330), (gx + 640, 1230), (gx + 340, 1230)]), fill=OCHRE, stroke=OUTLINE)
    return sky + [moon] + face + [hand, leaf, paste, thumb, sleeve]


# ---------- 16: soldiers ----------

def soldier(step=0, pole="spear", flag=RED):
    """Marching right. One solid shape: long hair wound into a knot, short jacket, wide trousers to the knee, bare feet."""
    face = blob([(-36, -372), (-38, -340), (-24, -312), (6, -302), (28, -310), (33, -328), (44, -337), (35, -350), (34, -374), (0, -396)])
    skull = blob([(-14, -318), (-40, -326), (-52, -366), (-36, -402), (4, -412), (34, -396), (37, -368), (0, -350)])
    knot = unary_union([ellipse(-54, -404, 25, 20, -38), limb([(-46, -396), (-24, -384)], 22, 34)])
    # a grown man's head is a little smaller against the body than in the seated figures
    small = lambda g: affinity.scale(g, .88, .88, origin=(0, -304))
    face, skull, knot = small(face), small(skull), small(knot)
    neck = rect(-14, -318, 27, 34)
    body = blob([(-14, -304, 1), (-42, -286), (-44, -210), (-54, -138, 1), (46, -138, 1), (38, -210), (34, -284), (14, -304, 1)])
    if step == 0:
        legs = [[(-16, -150), (-34, -92), (-46, -58)], [(16, -150), (38, -98), (44, -58)]]
        shins = [[(-44, -72), (-64, -40), (-82, -14)], [(44, -72), (50, -40), (52, -10)]]
    else:
        legs = [[(-12, -150), (-16, -92), (-20, -60)], [(12, -150), (24, -96), (28, -60)]]
        shins = [[(-20, -72), (-40, -44), (-60, -26)], [(28, -72), (24, -40), (22, -10)]]
    solid = [face, skull, knot, neck, body] + [limb(l, 48, 40) for l in legs] + [limb(l, 23, 16) for l in shins]
    for (x, y), r in ((shins[0][-1], 34), (shins[1][-1], 0)):
        solid.append(affinity.rotate(unary_union([ellipse(x - 2, y, 11, 10), ellipse(x + 13, y + 4, 22, 7)]), r, origin=(x, y)))
    solid += [limb([(8, -270), (44, -222), (76, -236)], 30, 21), limb([(-18, -272), (-26, -206), (72, -186)], 30, 21), ellipse(79, -237, 13, 13), ellipse(75, -187, 13, 13)]
    solid = unary_union([g.buffer(0) for g in solid]).buffer(3).buffer(-3)
    hairline = line((36, -372), (12, -366), (-10, -352), (-16, -326), smooth=True)
    hairline = small(hairline)
    out = [Part("shaft", limb([(74, -120), (88, -640)], 10), fill=INK, stroke=0)]
    if pole == "flag":
        g = blob([(86, -634, 1), (20, -642), (-50, -620), (-128, -630, 1), (-116, -566), (-130, -502, 1), (-50, -494), (16, -514), (84, -506, 1)])
        out.append(Part("flag", g, fill=flag, stroke=OUTLINE, details=[(line((44, -616), (-30, -604), (-100, -604), smooth=True), DETAIL, INK), (line((44, -532), (-30, -518), (-104, -520), smooth=True), DETAIL, INK)]))
    else:
        out.append(Part("blade", blob([(90, -712, 1), (76, -670), (81, -634, 1), (95, -634, 1), (104, -670)]), fill=INK, stroke=0))
    knot_line = small(line((-40, -418), (-30, -400), (-38, -380), smooth=True))
    out.append(Part("figure", solid, fill=INK, stroke=0, details=[(hairline, DETAIL, PAPER), (knot_line, DETAIL, PAPER)]))
    return out


def march():
    ground = 900
    ps = [Part("ground", rect(-20, ground, W + 40, H), fill=OCHRE_L, stroke=OUTLINE)]
    for i, (x, pole) in enumerate(((150, "spear"), (420, "flag"), (690, "spear"), (960, "spear"))):
        ps += place(soldier(i % 2, pole, LIP), x, ground + 6, 1.12, prefix=f"s{i}_")
    return ps + place(soldier(0, "flag"), 1650, ground + 56, 1.42, prefix="front_")


if __name__ == "__main__":
    scene("beat01", two_smiles())
    scene("beat05", spirit_teeth())
    scene("beat09", doorway())
    scene("beat11", red_strip())
    scene("beat16", march())
