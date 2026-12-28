"""Plants and animals that Pacific voyagers carried. Used by beats 11 and 15.

Each function draws at the origin: x centred, y = 0 where it rests, about 100 units high.
"""
from shapely import affinity

from svgkit import DETAIL, INDIGO, INDIGO_L, INK, INK_L, OCHRE, OCHRE_L, OUTLINE, RED, SHELL, Part, blob, ellipse, limb, line, poly, rect, unary_union


def taro_shoot(wrap=OCHRE_L, tie=INK):
    """A taro planting piece: long bare stems, heart-shaped leaves that point down, base wrapped in moss."""
    parts = []
    # each leaf hangs from the top of its stem, notch up, tip down
    leaf = blob([(0, 10, 1), (-14, -8), (-36, 0), (-40, 26), (-22, 56), (0, 84, 1), (22, 56), (40, 26), (36, 0), (14, -8)])
    for i, (x, y, r, k) in enumerate(((-52, -168, 26, .82), (50, -158, -28, .78), (4, -206, -4, .95))):
        stem = limb([(x * .10, -44), (x * .35, (y - 44) / 2), (x, y + 8)], 11, 7)
        g = affinity.translate(affinity.rotate(affinity.scale(leaf, k, k, origin=(0, 0)), r, origin=(0, 0)), x, y)
        rib = affinity.translate(affinity.rotate(affinity.scale(line((0, 12), (0, 70)), k, k, origin=(0, 0)), r, origin=(0, 0)), x, y)
        parts += [Part(f"taro_stem_{i}", stem, fill=INDIGO_L, stroke=DETAIL), Part(f"taro_leaf_{i}", g, fill=INDIGO, stroke=DETAIL, details=[(rib, DETAIL, SHELL)])]
    moss = blob([(-30, -40), (-20, -62), (20, -62), (30, -40), (34, -14), (18, 0), (-18, 0), (-34, -14)])
    tufts = [(line((x, y), (x + 5, y - 9)), DETAIL, INK) for x, y in ((-20, -8), (-6, -14), (12, -8), (22, -18), (-24, -24), (2, -28))]
    parts.append(Part("taro_wrap", moss, fill=wrap, details=tufts + [(line((-40, -42), (40, -42)), OUTLINE, tie)]))
    return parts


def basket(roots):
    weave = [(line((-78 + 22 * k, -80), (-58 + 22 * k, 0)), DETAIL, INK) for k in range(8)] + [(line((-90, -38), (90, -38)), DETAIL, INK)]
    return roots + [Part("basket", poly([(-75, -78), (75, -78), (56, -2), (-56, -2)]), fill=OCHRE, details=weave)]


def taro_roots():
    """Round corms with rings and a cut stem on top."""
    out = []
    for i, (x, r) in enumerate(((-44, -14), (2, 6), (44, 14))):
        g = affinity.rotate(ellipse(x, -92, 25, 28), r, origin=(x, -92))
        stem = affinity.rotate(unary_union([limb([(x, -112), (x + a, -140)], 11, 9) for a in (-14, 0, 14)]), r, origin=(x, -92))
        out.append(Part(f"corm_stem_{i}", stem, fill=INDIGO, stroke=DETAIL))
        rings = [(affinity.rotate(line((x - 30, y), (x, y + 5), (x + 30, y), smooth=True), r, origin=(x, -92)), DETAIL, INK) for y in (-104, -90)]
        out.append(Part(f"corm_{i}", g, fill=OCHRE_L, stroke=DETAIL, details=rings))
    return out


def yams():
    out = []
    for i, (x, y, r) in enumerate(((-34, -26, 8), (36, -24, -10), (2, -62, 4))):
        g = affinity.rotate(blob([(x - 62, y), (x - 40, y - 24), (x + 10, y - 20), (x + 52, y - 24), (x + 66, y + 2), (x + 40, y + 22), (x - 10, y + 18), (x - 48, y + 22)]), r, origin=(x, y))
        hairs = [(line((x + a, y + b), (x + a + 8, y + b - 7)), DETAIL, SHELL) for a, b in ((-38, 4), (-12, -4), (16, 8), (38, -2))]
        out.append(Part(f"yam_{i}", g, fill=INK_L, stroke=DETAIL, details=hairs))
    return out


def bananas():
    out = []
    for i in range(5):
        a = -44 + 22 * i
        g = affinity.rotate(blob([(-7, -96, 1), (7, -96, 1), (17, -60), (20, -30), (8, -2), (-2, 0), (-9, -30), (-12, -62)]), -a * .8, origin=(0, -100))
        out.append(Part(f"banana_{i}", g, fill=OCHRE, stroke=DETAIL))
    return out + [Part("banana_stem", rect(-15, -118, 30, 26), fill=INK_L, stroke=DETAIL)]


def pig():
    body = blob([(-84, -62), (-56, -96), (4, -100), (50, -84), (78, -78), (84, -58), (56, -46), (30, -30), (-46, -28), (-78, -40)])
    legs = unary_union([rect(x, -44, 20, 44) for x in (-62, -34, 4, 28)])
    return [Part("pig_legs", legs, fill=INK_L, stroke=DETAIL),
            Part("pig", body, fill=INK_L, details=[(line((62, -72), (62, -66)), OUTLINE, INK), (line((-84, -66), (-98, -78), (-94, -60), smooth=True), DETAIL, INK, "free")]),
            Part("pig_ear", poly([(26, -92), (48, -114), (52, -82)]), fill=INK_L, stroke=DETAIL)]


def dog():
    body = blob([(-62, -64), (-20, -72), (30, -72), (44, -50), (30, -34), (-10, -38), (-52, -30), (-68, -44)])
    head = blob([(24, -84), (40, -108), (64, -104), (92, -88), (92, -76), (66, -70), (48, -56), (28, -62)])
    legs = unary_union([limb([(x, -44), (x - 2, -4)], 14, 11) for x in (-54, -38, 18, 34)])
    tail = limb([(-60, -58), (-84, -76), (-82, -100)], 13, 8)
    return [Part("dog_tail", tail, fill=OCHRE_L, stroke=DETAIL), Part("dog_legs", legs, fill=OCHRE_L, stroke=DETAIL),
            Part("dog", unary_union([body, head]), fill=OCHRE_L, details=[(line((62, -92), (62, -86)), OUTLINE, INK)]),
            Part("dog_ear", poly([(38, -102), (40, -130), (58, -106)]), fill=OCHRE_L, stroke=DETAIL)]


def chicken():
    body = blob([(-62, -84), (-40, -56), (-6, -58), (16, -84), (22, -110), (40, -112), (46, -92), (36, -60), (14, -30), (-22, -28), (-48, -46)])
    legs = [(line((x, -32), (x, -2), (x + 13, -2)), DETAIL, INK, "free") for x in (-14, 6)]
    wing = [(line((-34, -50), (-10, -40), (12, -56), smooth=True), DETAIL, INK), (line((34, -102), (34, -97)), OUTLINE, INK)]
    return [Part("chicken_comb", unary_union([ellipse(x, y, 7, 8) for x, y in ((24, -114), (32, -120), (41, -116))]), fill=INK_L, stroke=DETAIL),
            Part("chicken_beak", poly([(43, -104), (62, -96), (43, -92)]), fill=OCHRE, stroke=DETAIL),
            Part("chicken", body, fill=SHELL, details=wing + legs)]
