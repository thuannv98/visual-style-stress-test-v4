"""Beats 19 and 25: people waiting on deck, and two groups meeting."""
from shapely import affinity

import crew
from svgkit import (DETAIL, H, INDIGO, INK, OCHRE, OCHRE_L, OUTLINE, PAPER, RED, SHELL, W, Part, blob, curve, ellipse, hatch, limb, line, place, poly, rect, unary_union, write_layers)

DECK, SEA = 800, 640


def seated(prop, hands, down=False):
    """A seated silhouette, side view, both hands busy. Only what they hold has colour. Origin: the seat."""
    head = [p.moved(lambda g: affinity.translate(affinity.rotate(g, 14 if down else 0, origin=(0, -310)), 0, 142)) for p in crew.head()]
    body = blob([(-14, -164, 1), (-42, -146), (-46, -70), (-36, 0, 1), (32, 0, 1), (38, -70), (34, -146), (16, -164, 1)])
    thigh = blob([(-34, -46, 1), (30, -48), (96, -42), (100, 2, 1), (-34, 2, 1)])
    legs = [Part("shin", limb([(80, -8), (82, 74)], 32, 26)), Part("foot", blob([(64, 92, 1), (68, 70), (92, 70), (118, 86), (118, 92, 1)]))]
    (ax, ay), (bx, by) = hands
    far = [Part("arm_far", limb([(12, -132), (bx * .6, (by - 132) / 2 + 18), (bx, by)], 26, 21))]
    near = [Part("arm", limb([(-4, -128), (ax * .55, (ay - 128) / 2 + 24), (ax, ay)], 28, 22))]
    return [crew.silhouette(legs + [Part("body", body), Part("thigh", thigh)] + head + far, "figure")] + prop + [crew.silhouette(near, "arm_near")]


def rope():
    coil = curve([(60, -66), (92, -92), (132, -80), (150, -40), (176, 10), (170, 74), (120, 88), (150, 60), (200, 66), (214, 88)])
    twist = [(line((x, y), (x + 7, y - 7)), DETAIL, INK) for x, y in coil[6::9]]
    return [Part("rope", limb(coil[::5] + [coil[-1]], 16), fill=OCHRE_L, stroke=DETAIL, details=twist)]


def small_guitar():
    body = unary_union([ellipse(34, -76, 36, 31), ellipse(74, -90, 27, 24)])
    neck = affinity.rotate(rect(90, -100, 104, 13), -16, origin=(90, -94))
    parts = [Part("neck", neck, fill=OCHRE_L, stroke=DETAIL), Part("guitar", body, fill=OCHRE, stroke=DETAIL, details=[(ellipse(72, -90, 9, 9).boundary, DETAIL, INK)])]
    return [p.moved(lambda g: affinity.translate(affinity.scale(g, 1.2, 1.2, origin=(34, -76)), 30, -8)) for p in parts]


def looking_back():
    """A silhouette at the stern, one hand on the rail. The red scarf is the focal point."""
    parts = [p for p in crew.steering(SHELL) if not p.id.startswith("arm")]
    scarf = Part("scarf", blob([(-26, -310, 1), (20, -308, 1), (26, -286), (0, -276), (-22, -282), (-46, -262, 1), (-52, -284, 1), (-34, -296)]), fill=RED, stroke=DETAIL)
    arm = [Part("arm", limb([(8, -258), (52, -204), (92, -142)], 28, 22))]
    return [crew.silhouette(parts + arm, "figure"), scarf]


def deck():
    hull = blob([(330, 700, 1), (440, 826), (640, 850), (1960, 850, 1), (1960, 1120, 1), (720, 1120), (470, 1010)])
    posts = [Part(f"post_{i}", rect(x, DECK - 128, 15, 130), fill=OCHRE, stroke=DETAIL) for i, x in enumerate((560, 900, 1240, 1580, 1890))]
    return ([Part("hull", hull, fill=OCHRE, details=[(line((400, 820), (640, 900), (1960, 900), smooth=True), DETAIL, INK)]),
             Part("deck", rect(520, DECK, 1440, 36), fill=OCHRE_L, details=[(line((x, DECK), (x, DECK + 36)), DETAIL, INK) for x in range(600, 1930, 88)])]
            + posts + [Part("rail", limb([(540, DECK - 128), (1960, DECK - 128)], 17), fill=OCHRE, stroke=DETAIL)])


def sea_back():
    return [Part("sea_line", rect(0, 0, 1, 1), stroke=0, details=[(line((-20, SEA), (W + 20, SEA)), OUTLINE, INDIGO, "free"), (hatch(rect(-20, SEA, W + 40, H - SEA + 20), 34), DETAIL, INDIGO, "free")])]


def sea_front():
    pts = [(x, 966 + (8 if (x // 80) % 2 else -8)) for x in range(-80, W + 120, 80)]
    top = line(*pts, smooth=True)
    region = poly(list(top.coords) + [(W + 60, H + 30), (-80, H + 30)])
    return [Part("sea", region, fill=PAPER, stroke=0, details=[(hatch(rect(-20, SEA, W + 40, H - SEA + 20), 34).intersection(region), DETAIL, INDIGO), (top, OUTLINE, INDIGO, "free")])]


def box_seat(x, pid):
    return Part(pid, rect(x - 74, DECK - 92 * .92, 130, 92 * .92), fill=SHELL, stroke=DETAIL, details=[(line((x - 74, DECK - 58), (x + 56, DECK - 58)), DETAIL, INK)])


# ---------- beat 25 ----------
GROUND = 800


def group(flip):
    """Three people. The other group is this one mirrored: same height, same detail, no clothing shown."""
    xs = ((0, 1.0), (-180, .96), (-355, 1.0))
    out = []
    for i, (x, k) in enumerate(xs):
        out += place([crew.plain_silhouette(f"person_{i}")], (W - 640 - x) if flip else 640 + x, GROUND, k * .95, flip=flip)
    return out


if __name__ == "__main__":
    k = .92
    write_layers("beats/beat19", {
        "sea_back": sea_back(), "sun": [Part("sun", ellipse(300, 330, 66, 66), fill=OCHRE)], "deck": deck(),
        "looking": place(looking_back(), 668, DECK, 1.0, flip=True),
        "mending": [box_seat(1130, "seat_1")] + place(seated(rope(), ((76, -74), (92, -88)), True), 1130, DECK - 92 * k, k, prefix="mend_"),
        "singing": [box_seat(1560, "seat_2")] + place(seated(small_guitar(), ((48, -66), (176, -118))), 1560, DECK - 92 * k, k, prefix="sing_"),
        "sea_front": sea_front()}, pad={"sun": 200})
    floor = rect(-20, GROUND - 6, W + 40, H)
    write_layers("beats/beat25", {
        "ground": [Part("ground", floor, fill=OCHRE_L, stroke=0, details=[(line((-20, GROUND - 6), (W + 20, GROUND - 6)), OUTLINE, INK, "free")])],
        "left": group(False), "right": group(True),
        "space": [Part("space", rect(0, 0, 1, 1), stroke=0, details=[(line((790, GROUND - 6), (1130, GROUND - 6)), OUTLINE, RED, "free")])]}, pad={"left": 300, "right": 300})
