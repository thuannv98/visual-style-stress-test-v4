"""Beat 18: rain runs off the sail into a gourd; food goes from fresh to dried to fermented."""
import math

import cargo as goods
from svgkit import (DETAIL, H, INDIGO, INDIGO_L, INK, INK_L, OCHRE, OCHRE_L, OUTLINE, PAPER, RED, SHELL, W, Part, blob, curve, ellipse, hatch, limb, line, place, poly, rect, unary_union, write_layers)

DECK, WATER = 780, 900


def boat():
    twin = blob([(158, 660, 1), (262, 756), (470, 790), (1940, 790, 1), (1940, 960, 1), (520, 960), (300, 890)])
    hull = blob([(120, 690, 1), (230, 790), (450, 818), (1940, 818, 1), (1940, 1010, 1), (520, 1010), (270, 930)])
    return [Part("far_hull", twin, fill=OCHRE_L), Part("hull", hull, fill=OCHRE, details=[(line((190, 790), (430, 862), (1940, 862), smooth=True), DETAIL, INK)]),
            Part("deck", rect(400, DECK, 1560, 34), fill=OCHRE_L, details=[(line((x, DECK), (x, DECK + 34)), DETAIL, INK) for x in range(480, 1930, 88)])]


FOOT = (800, 716)


def sail():
    """The sail of the voyaging canoe, close up: a standing mast, the straight spar lashed along it, a curved boom."""
    edge = curve([FOOT, (560, 560), (400, 330), (330, -60)])
    s = poly(edge + [(850, -60)])
    seams = [(line((FOOT[0] - 6, FOOT[1] - 30), (x + 20, 330), (x, -60), smooth=True), DETAIL, INK) for x in (450, 590, 720)]
    spar, mast = [FOOT, (850, -60)], [(872, DECK), (914, -60)]
    at = lambda p, y: p[0][0] + (p[1][0] - p[0][0]) * (p[0][1] - y) / (p[0][1] - p[1][1])
    out = [Part("shroud", rect(0, 0, 1, 1), stroke=0, details=[(line((914, -60), (948, DECK)), DETAIL, INK, "free")]),
           Part("sail", s, fill=OCHRE_L, details=seams), Part("boom", limb(edge[::12] + [edge[-1]], 24), fill=OCHRE), Part("spar", limb(spar, 22), fill=OCHRE), Part("mast", limb(mast, 28), fill=OCHRE)]
    for i, y in enumerate((70, 250, 430, 610)):
        a, b = at(spar, y) - 17, at(mast, y) + 20
        out.append(Part(f"tie_{i}", poly([(a, y - 20), (b, y - 20), (b, y + 20), (a, y + 20)]), fill=SHELL, stroke=DETAIL,
                        details=[(line((a - 2, y + d + 4), (b + 2, y + d - 4)), DETAIL, INK) for d in (-10, 0, 10)]))
    cords = unary_union([line((FOOT[0] + d, FOOT[1] + 6), (FOOT[0] + 4 + d, DECK)) for d in (-6, 6)] + [line((430, 372), (452, DECK))])
    return out + [Part("tack", limb([(FOOT[0] - 22, FOOT[1]), (FOOT[0] + 26, FOOT[1])], 26), fill=SHELL, stroke=DETAIL), Part("cords", rect(0, 0, 1, 1), stroke=0, details=[(cords, DETAIL, INK, "free")])]


def rain():
    """Slanting rain. It repeats every 240 px down, so it can fall without a seam."""
    ls = []
    for r in range(-2, 8):
        for c in range(-1, 17):
            x, y = c * 125 + (r % 2) * 62, r * 120
            ls.append(line((x, y), (x - 16, y + 52)))
    return [Part("rain", rect(0, 0, 1, 1), stroke=0, details=[(unary_union(ls), DETAIL, INDIGO, "free")])]


def runoff():
    """Water runs down the sail, spills over its lower edge and falls into the gourd."""
    edge = curve([(350, 60), (372, 190), (430, 350), (556, 520)])
    fall = curve([(edge[-1][0] + 22, edge[-1][1] - 20), (592, 560), (590, 620), (590, DECK - 58)])
    return [Part("runoff", unary_union([limb([(x + 22, y - 20) for x, y in edge[::10]] + [fall[0]], 8, 20), limb(fall, 20, 16)]), fill=INDIGO, stroke=0)]


def gourd():
    x, y = 590, DECK
    body = blob([(x - 16, y - 66, 1), (x - 22, y - 58), (x - 58, y - 36), (x - 50, y - 4), (x, y), (x + 50, y - 4), (x + 58, y - 36), (x + 22, y - 58), (x + 16, y - 66, 1)])
    return [Part("gourd", body, fill=RED), Part("gourd_mouth", ellipse(x, y - 66, 26, 8), fill=INDIGO, stroke=DETAIL)]


def bowl(pid, x):
    y = DECK
    return Part(pid, blob([(x - 128, y - 62, 1), (x + 128, y - 62, 1), (x + 104, y - 16), (x + 70, y), (x - 70, y), (x - 104, y - 16)]), fill=OCHRE, details=[(line((x - 118, y - 40), (x + 118, y - 40)), DETAIL, INK)])


def fresh(x=1075):
    nuts = [Part(f"coconut_{i}", ellipse(x + a, DECK - 76 - b, 36, 34), fill=INDIGO_L, stroke=DETAIL, details=[(line((x + a - 10, DECK - 92 - b), (x + a + 8, DECK - 84 - b)), DETAIL, INK)]) for i, (a, b) in enumerate(((-66, 0), (4, 14)))]
    return nuts + place(goods.bananas(), x + 82, DECK - 44, .82) + [bowl("bowl_fresh", x)]


def dried(x=1395):
    """Split fish and strips of dried fruit."""
    out = []
    for i, (a, r) in enumerate(((-62, -16), (0, 2), (62, 18))):
        g = blob([(x + a, DECK - 176, 1), (x + a + 24, DECK - 142), (x + a + 14, DECK - 86), (x + a + 26, DECK - 50, 1), (x + a - 26, DECK - 50, 1), (x + a - 14, DECK - 86), (x + a - 24, DECK - 142)])
        ribs = [(line((x + a, DECK - 166), (x + a, DECK - 60)), DETAIL, INK)] + [(line((x + a - 14, DECK - y), (x + a, DECK - y + 8), (x + a + 14, DECK - y)), DETAIL, INK) for y in (146, 124, 102)]
        p = Part(f"fish_{i}", g, fill=INK_L if i == 1 else OCHRE_L, stroke=DETAIL, details=ribs)
        from shapely import affinity
        out.append(p.moved(lambda s, r=r, a=a: affinity.rotate(s, r, origin=(x + a, DECK - 50))))
    return out + [bowl("bowl_dried", x)]


def fermented(x=1715):
    """Paste wrapped in leaves and tied."""
    out = []
    for i, (a, b) in enumerate(((-58, 0), (58, 0), (0, 54))):
        cx, cy = x + a, DECK - 84 - b
        g = blob([(cx - 60, cy + 6), (cx - 42, cy - 28), (cx + 42, cy - 28), (cx + 60, cy + 6), (cx + 40, cy + 30), (cx - 40, cy + 30)])
        out.append(Part(f"parcel_{i}", g, fill=INDIGO, stroke=DETAIL, details=[(line((cx, cy - 34), (cx, cy + 34)), DETAIL, SHELL), (line((cx - 64, cy + 2), (cx + 64, cy + 2)), DETAIL, SHELL)]))
    return out + [bowl("bowl_fermented", x)]


K = .84


def sea(front):
    level = -60 + K * (WATER + 60)
    pts = [(x, level + (8 if (x // 80) % 2 else -8)) for x in range(-80, W + 120, 80)]
    top = line(*pts, smooth=True)
    region = poly(list(top.coords) + [(W + 60, H + 30), (-80, H + 30)])
    return [Part("sea", region, fill=PAPER, stroke=0, details=[(hatch(region, 34), DETAIL, INDIGO), (top, OUTLINE, INDIGO, "free")])]


def smaller(parts):
    """Everything on the canoe, drawn smaller toward the top right, which leaves open sea behind the stern."""
    from shapely import affinity
    return [p.moved(lambda g: affinity.scale(g, K, K, origin=(1940, -60))) for p in parts]


def fishing():
    g = line((440, 556), (330, 640), (200, 740), (92, 850), smooth=True)
    hook = line((92, 850), (76, 880), (92, 896), (106, 878), smooth=True)
    return [Part("line", rect(0, 0, 1, 1), stroke=0, details=[(g, DETAIL, INK, "free"), (hook, OUTLINE, INK, "free")])]


if __name__ == "__main__":
    write_layers("beats/beat18", {"sail": smaller(sail()), "rain": rain(), "boat": smaller(boat()), "sea": sea(True), "runoff": smaller(runoff()), "gourd": smaller(gourd()), "fresh": smaller(fresh()), "dried": smaller(dried()), "fermented": smaller(fermented()), "fishing": fishing()}, pad={"rain": 240})
