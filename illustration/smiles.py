"""Heads with mouths, teeth, and seated women in northern Vietnamese village dress, about 1900.

Head units: origin between the eyes' line and the nose, face about 340 wide and 410 high. At scale .25 a head
fits the 400-unit figures in characters.py. Skin is never filled; mouths are used in this set only.
"""
from shapely import affinity
from shapely.geometry import LineString
from shapely.ops import unary_union

from svgkit import (DETAIL, INDIGO, INK, INK_L, OCHRE, OCHRE_L, OUTLINE, PAPER, SHELL, Part, blob, curve, ellipse,
                    limb, line, place, poly, rect, tint)

LIP = tint("vermilion")
WHITE, BLACK = [SHELL] * 8, [INK] * 8


# ---------- mouth ----------

def arc(cx, cy, w, h, n=9):
    """A shallow bow, h > 0 sagging in the middle."""
    return line(*[(cx + w * (i / (n - 1) - .5), cy + h * (1 - (2 * i / (n - 1) - 1) ** 2)) for i in range(n)])


def mouth(teeth=None, prefix="mouth", drop=0, small=False, lip=LIP):
    """A smile about 260 wide, upper teeth only. teeth: one colour per tooth, left to right; None is a closed smile.
    drop opens the lips further. small: for figures, no lips. Black and white use exactly the same shapes."""
    if teeth is None:
        return [Part(f"{prefix}_line", rect(0, 0, .1, .1), stroke=0, details=[(arc(0, -8, 150, 26), DETAIL if small else OUTLINE, INK, "free")])]
    if teeth == "flat":
        return [Part(f"{prefix}_line", rect(0, 0, .1, .1), stroke=0, details=[(line((-48, 4), (48, 4)), DETAIL if small else OUTLINE, INK, "free")])]
    d = drop
    outer = blob([(-134, -46, 1), (-84, -40), (-32, -36), (0, -27), (32, -36), (84, -40), (134, -46, 1),
                  (116, 4 + d * .5), (70, 46 + d * .9), (0, 67 + d), (-70, 46 + d * .9), (-116, 4 + d * .5)])
    inner = blob([(-116, -36, 1), (-60, -22), (0, -12), (60, -22), (116, -36, 1), (97, 0 + d * .5), (57, 32 + d * .9), (0, 49 + d), (-57, 32 + d * .9), (-97, 0 + d * .5)])
    ps = [] if small else [Part(f"{prefix}_lips", outer, fill=lip, stroke=DETAIL if lip == PAPER else OUTLINE)]
    ps.append(Part(f"{prefix}_inside", inner, fill=INK, stroke=DETAIL if small else OUTLINE))
    n = len(teeth)
    ws = [25 + 12 * (1 - abs(i - (n - 1) / 2) / (n / 2)) for i in range(n)]
    x, gaps = -sum(ws) / 2, []
    bite = inner if d < 10 else inner.intersection(blob([(-150, -60), (150, -60), (117, 0), (60, 36), (0, 43), (-60, 36), (-117, 0)]))
    for i, (c, w) in enumerate(zip(teeth, ws)):
        t = rect(x, -60, w, 160).intersection(bite.buffer(-.5))
        gap = PAPER if c == INK else INK
        if i < n - 1 and not (small and i % 2 == 0):
            gaps.append((LineString([(x + w, -60), (x + w, 100)]).intersection(bite.buffer(-3 if small else -1)), DETAIL, gap, "free"))
        det = []
        if c == INK and i in (2, 3, 5) and not small:  # the shine: a slim mark high on a few teeth
            det.append((affinity.rotate(ellipse(x + w * .36, 6, 3.2, 10), 6), 0, SHELL))
        ps.append(Part(f"{prefix}_tooth{i}", t, fill=c, stroke=0, details=det))
        x += w
    # the gaps go on last, over both neighbours
    return ps + [Part(f"{prefix}_gaps", rect(0, 0, .1, .1), stroke=0, details=gaps)]


# ---------- heads ----------

FACE = blob([(-163, -70), (-166, 30), (-140, 124), (-78, 200), (0, 226), (78, 200), (140, 124), (166, 30), (163, -70), (110, -160), (0, -190), (-110, -160)])


def eyes(kind="open", look=0):
    if kind == "open":
        return [(ellipse(s * 72 + look, 2, 10, 17), 0, INK) for s in (-1, 1)]
    if kind == "shut":  # a blink
        return [(arc(s * 72, 8, 50, 7), "eye", INK) for s in (-1, 1)]
    return [(arc(s * 72, 0, 62, 15 if kind == "down" else -15), "eye", INK) for s in (-1, 1)]


def head(teeth, wrap=INDIGO, eye="open", smile=.8, small=False, drop=0, tail=False, kerchief=False, older=False, lip=LIP, style="wrap", hair_colour=INK, gape=1.0, look=0):
    """Front view. The wrap is a cloth tube with the hair inside, wound once round the crown (khan van).
    kerchief: a stiff black square folded to a triangle and tied at the nape (khan mo qua).
    gape: how far a smile is open, 0 to 1. look: the eyes' sideways glance, in head units.
    style: "wrap", "bob" (a child, or short hair with a fringe), "bun" (side parting, low bun), "short" (a man's cropped hair)."""
    fine = DETAIL if small else OUTLINE
    marks = [(g, fine if w == "eye" else w, c) for g, w, c in eyes(eye, look)]
    marks.append((arc(0, 62, 28, 9), DETAIL, INK))
    if older:
        marks += [(arc(s * 118, 88, 1, 0).union(line((s * 112, 84), (s * 122, 106), (s * 118, 130), smooth=True)), DETAIL, INK) for s in (-1, 1)]
    ears = unary_union([ellipse(s * 170, 28, 24, 42) for s in (-1, 1)])
    brow = blob([(0, -158, 1), (-60, -122), (-128, -70), (-170, 4, 1), (-150, 240), (150, 240), (170, 4, 1), (128, -70), (60, -122)])
    cap = unary_union([blob([(-168, 6, 1), (-184, -90), (-124, -196), (0, -228), (124, -196), (184, -90), (168, 6, 1), (0, -60)]), FACE.intersection(rect(-200, -230, 400, 236))])
    cap = max(getattr(cap.difference(brow).buffer(-1.5), "geoms", [cap.difference(brow).buffer(-1.5)]), key=lambda g: g.area)
    hair = Part("head_hair", cap, fill=hair_colour, stroke=DETAIL, details=[] if small else [(line((s * 14, -170), (s * 88, -138), (s * 146, -76), smooth=True), DETAIL, INK_L) for s in (-1, 1)])
    if style in ("bob", "bun", "short", "waves"):
        crown = blob([(-172, 8, 1), (-188, -90), (-136, -190), (0, -232), (136, -190), (188, -90), (172, 8, 1), (0, -20)])
        if style == "bob":
            bell = blob([(-178, 128, 1), (-204, 60), (-200, -60), (-150, -186), (0, -234), (150, -186), (200, -60), (204, 60), (178, 128, 1), (0, 200)])
            opening = blob([(-134, 260, 1), (-134, 120, 1), (-152, 30), (-146, -62, 1), (-70, -76), (0, -72), (70, -76), (146, -62, 1), (152, 30), (134, 120, 1), (134, 260, 1)])
            shape, back = bell.difference(opening).difference(FACE.intersection(rect(-200, 60, 400, 300))), None
        elif style == "waves":  # a grown woman: side parting, hair waved to the shoulders behind the neck
            cut = blob([(-150, 240, 1), (-158, 20, 1), (-140, -60), (70, -158, 1), (112, -110), (146, -50), (158, 20, 1), (150, 240, 1)])
            shape = crown.difference(cut)
            back = Part("head_long", blob([(-150, -120), (-196, -40), (-186, 40), (-214, 110), (-196, 180), (-216, 250), (-150, 284), (0, 270), (150, 284), (216, 250), (196, 180), (214, 110), (186, 40), (196, -40), (150, -120)]).difference(rect(-68, 120, 136, 220)), fill=hair_colour, stroke=DETAIL)
        elif style == "bun":
            cut = blob([(-150, 240, 1), (-166, 0, 1), (-140, -70), (-60, -160, 1), (30, -112), (138, -70), (166, 0, 1), (150, 240, 1)])
            shape, back = crown.difference(cut), Part("head_bun", ellipse(168, 128, 62, 56), fill=hair_colour, stroke=DETAIL)
        else:
            cut = blob([(-150, 240, 1), (-164, -30, 1), (-140, -96), (0, -124), (140, -96), (164, -30, 1), (150, 240, 1)])
            shape, back = crown.difference(cut).difference(rect(-300, -22, 600, 300)), None
        shape = max(getattr(shape, "geoms", [shape]), key=lambda g: g.area)
        cut_hair = [Part("head_ears", ears, stroke=DETAIL), Part("head_face", FACE, stroke=OUTLINE, details=marks), Part("head_hair", shape, fill=hair_colour, stroke=DETAIL)]
        k = smile
        return ([back] if back else []) + cut_hair + [p.moved(lambda g: affinity.translate(affinity.scale(affinity.scale(g, 1, gape, origin=(0, -30)), k, k, origin=(0, 0)), 0, 128)) for p in mouth(teeth, drop=drop, small=small, lip=lip)]
    ps = [Part("head_ears", ears, stroke=DETAIL), Part("head_face", FACE, stroke=OUTLINE, details=marks), hair]
    if kerchief:
        outer = blob([(0, -290, 1), (-60, -236), (-140, -192), (-206, -96), (-206, 30), (-168, 130), (-112, 206, 1), (112, 206, 1), (168, 130), (206, 30), (206, -96), (140, -192), (60, -236)])
        opening = blob([(0, -168, 1), (-66, -122), (-126, -54), (-148, 36), (-126, 122), (-78, 190), (0, 230), (78, 190), (126, 122), (148, 36), (126, -54), (66, -122)])
        folds = [(line((s * 14, -258), (s * 110, -168), (s * 176, -50), (s * 176, 50), smooth=True), DETAIL, PAPER) for s in (-1, 1)]
        ps.append(Part("head_kerchief", outer.difference(opening), fill=INK, stroke=DETAIL, details=folds))
    else:
        bow = curve([(-184, 30), (-206, -60), (-186, -152), (-112, -222), (0, -248), (112, -222), (186, -152), (206, -60), (184, 30)], step=6)
        coil = limb(bow[::8] + [bow[-1]], 58)
        turns = []
        for i in range(24, len(bow) - 16, 19):
            (x, y), (a, b) = bow[i], bow[min(i + 7, len(bow) - 1)]
            L = max(1e-6, ((a - x) ** 2 + (b - y) ** 2) ** .5)
            nx, ny = -(b - y) / L, (a - x) / L
            turns.append((line((x + nx * 32, y + ny * 32), (a - nx * 32, b - ny * 32)), DETAIL, PAPER))
        ps.append(Part("head_wrap", coil.difference(unary_union([ears, FACE.intersection(rect(-200, -40, 400, 300))])), fill=wrap, stroke=fine, details=turns))  # its ends pass behind the ears
        if tail:  # the free end of the hair, worn hanging at one side
            ps.insert(0, Part("head_tail", limb([(196, -20), (236, 40), (228, 104), (250, 160)], 34, 5), fill=INK, stroke=DETAIL))
    ps += [p.moved(lambda g: affinity.translate(affinity.scale(affinity.scale(g, 1, gape, origin=(0, -30)), smile, smile, origin=(0, 0)), 0, 128)) for p in mouth(teeth, drop=drop, small=small, lip=lip)]
    return ps


def bust(jacket=OCHRE):
    """Neck and shoulders to go under a head: open jacket over a white bodice tied at the neck (yem)."""
    torso = blob([(-74, 266, 1), (-190, 304), (-290, 362), (-330, 480), (-340, 700, 1), (340, 700, 1), (330, 480), (290, 362), (190, 304), (74, 266, 1), (0, 330)])
    bodice = blob([(-150, 720, 1), (-128, 430), (-72, 300, 1), (-40, 338), (0, 350), (40, 338), (72, 300, 1), (128, 430), (150, 720, 1)])
    edge = [(line((s * 74, 268), (s * 134, 420), (s * 156, 720), smooth=True), OUTLINE, INK) for s in (-1, 1)]
    shade = [(line((s * 216, 420), (s * 236, 540), (s * 232, 700), smooth=True), DETAIL, INK) for s in (-1, 1)]
    ties = [(line((s * 70, 306), (s * 58, 244), smooth=True), DETAIL, INK, "free") for s in (-1, 1)]
    return [Part("torso", torso, fill=jacket, details=shade), Part("chest", poly([(-61, 150), (-64, 256), (-75, 300), (-60, 372), (60, 372), (75, 300), (64, 256), (61, 150)]), fill=PAPER, stroke=0), Part("neck", rect(0, 0, .1, .1), stroke=0, details=[(line((s * 62, 150), (s * 65, 256), (s * 76, 300), smooth=True), OUTLINE, INK, "free") for s in (-1, 1)]),
            Part("bodice", bodice, fill=SHELL, stroke=OUTLINE, details=ties)] + [Part("lapels", rect(0, 0, .1, .1), stroke=0, details=[(g, w, c, "free") for g, w, c in edge])]


# ---------- seated women ----------

def seated(jacket, skirt, head_parts, tilt=0, arms="lap", prefix=""):
    """Front view, sitting on a step. Origin: the middle of the seat; feet about 100 below. 370 high above the seat."""
    from characters import arm, shoulder_seam
    feet = [Part(f"foot_{i}", blob([(x - 21, 120, 1), (x - 17, 90), (x + 17, 90), (x + 21, 120, 1), (x, 128)]), stroke=DETAIL) for i, x in enumerate((-36, 36))]
    cloth = blob([(-66, -66, 1), (-96, -44), (-108, -6), (-104, 60), (-98, 98, 1), (0, 104), (98, 98, 1), (104, 60), (108, -6), (96, -44), (66, -66, 1)])
    knees = [(line((-84, -18), (-44, -30), (-10, -10), (-6, 60), smooth=True), DETAIL, PAPER), (line((84, -18), (44, -30), (14, -14), smooth=True), DETAIL, PAPER)]
    body = blob([(-26, -262, 1), (-62, -246), (-68, -170), (-76, -46, 1), (76, -46, 1), (68, -170), (62, -246), (26, -262, 1), (0, -250)])
    bodice = blob([(-24, -262, 1), (0, -240), (24, -262, 1), (30, -170), (28, -47, 1), (-28, -47, 1), (-30, -170)])
    neck = blob([(-17, -286, 1), (17, -286, 1), (18, -262), (24, -254, 1), (0, -236), (-24, -254, 1), (-18, -262)])
    ps = [Part("body", body, fill=jacket), Part("bodice", bodice, fill=SHELL, stroke=DETAIL), Part("neck", neck, stroke=DETAIL)]
    left, right = {"lap": (((-88, -160), (-36, -84)), ((88, -160), (36, -84))),
                   "bowl": (((-90, -156), (-40, -108)), ((90, -156), (40, -108)))}[arms]
    al, ar = arm(-1, (-52, -230), *left, jacket, w=(42, 38, 44)), arm(1, (52, -230), *right, jacket, w=(42, 38, 44))
    ps += al + ar
    for a, sx in ((al, -1), (ar, 1)):
        seam = shoulder_seam(ps[0], a[-1], (sx * 44, -232), 40)
        seam.shape = seam.shape.difference(unary_union([bodice, neck]).buffer(3))
        ps.append(seam)
    hd = [p.moved(lambda g: affinity.translate(affinity.rotate(affinity.scale(g, .25, .25, origin=(0, 0)), tilt, origin=(0, 50)), 0, -330)) for p in head_parts]
    out = feet + [Part("skirt", cloth, fill=skirt, details=knees)] + ps + hd
    for p in out:
        p.id = prefix + p.id
    return out


def bowl(x, y):
    b = blob([(x - 44, y - 20, 1), (x - 32, y + 14), (x - 14, y + 26, 1), (x + 14, y + 26, 1), (x + 32, y + 14), (x + 44, y - 20, 1)])
    return [Part("bowl", b, fill=SHELL, stroke=OUTLINE), Part("bowl_rim", ellipse(x, y - 20, 44, 8), fill=INK_L, stroke=DETAIL)]


def standing(parts_head, tunic, lower, trousers=False, heels=False, prefix=""):
    """Front view, 400 high, origin between the feet. lower: skirt or wide trousers under a long tunic slit at the sides."""
    from characters import arm
    if heels:
        # feet turned out, so the raised heel shows from the side
        turn = lambda g, s: affinity.translate(affinity.scale(g, s, 1, origin=(0, 0)), s * 26, 0)
        ankle = unary_union([limb([(-3, -70), (-2, -38)], 18, 17), limb([(-2, -38), (24, -12)], 17, 12)])
        pump = poly([(-14, -44), (-6, -34), (10, -22), (26, -18), (42, -8), (45, 1), (22, 1), (4, -16), (-5, -20), (-7, 1), (-13, 1)])
        shoes = [p for s in (-1, 1) for p in (Part(f"foot_{s}", turn(ankle, s), stroke=DETAIL), Part(f"shoe_{s}", turn(pump, s), fill=INK, stroke=DETAIL))]
    else:
        shoes = [Part(f"foot_{i}", blob([(x - 17, 0, 1), (x - 14, -22), (x + 14, -22), (x + 17, 0, 1), (x, 6)]), stroke=DETAIL) for i, x in enumerate((-26, 26))]
    hem = -48 if heels else -14
    if trousers:
        legs = [Part(f"leg_{i}", poly([(x - 24, -150), (x + 24, -150), (x + 29, hem), (x - 29, hem)]), fill=lower, stroke=OUTLINE) for i, x in enumerate((-29, 29))]
    else:
        legs = [Part("skirt", poly([(-52, -150), (52, -150), (64, -20), (-64, -20)]), fill=lower, stroke=OUTLINE)]
    waist, foot = (44, -96) if trousers else (56, -72)
    body = blob([(-24, -302, 1), (-56, -288), (-54, -240), (-waist, -204), (-60, -140), (-66, foot, 1), (66, foot, 1), (60, -140), (waist, -204), (54, -240), (56, -288), (24, -302, 1), (0, -292)])
    neck = blob([(-15, -326, 1), (15, -326, 1), (17, -302), (0, -286), (-17, -302)])
    arms = arm(-1, (-48, -274), (-74, -220), (-78, -164), tunic, w=(34, 30, 34)) + arm(1, (48, -274), (74, -220), (78, -164), tunic, w=(34, 30, 34))
    hd = [p.moved(lambda g: affinity.translate(affinity.scale(g, .25, .25, origin=(0, 0)), 0, -370)) for p in parts_head]
    front = Part("body", body, fill=tunic)
    if trousers:  # closed on one side to a small standing collar
        front.details = [(line((0, -292), (-24, -272), (-50, -250), smooth=True), DETAIL, INK)]
        top = [Part("neck", neck, stroke=DETAIL), Part("collar", rect(-18, -306, 36, 13), fill=tunic, stroke=DETAIL)]
    else:  # open over a white bodice
        top = [Part("bodice", blob([(-22, -302, 1), (0, -280), (22, -302, 1), (24, -210, 1), (-24, -210, 1)]), fill=SHELL, stroke=DETAIL), Part("sash", poly([(-waist, -214), (waist, -214), (waist, -196), (-waist, -196)]), fill=INDIGO, stroke=DETAIL), Part("neck", neck, stroke=DETAIL)]
        front.details = [(line((0, -196), (0, -74)), DETAIL, INK)]
    out = shoes + legs + arms + [front] + top + hd
    for p in out:
        p.id = prefix + p.id
    return out
