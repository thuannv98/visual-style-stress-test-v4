"""Beat 23: two cuts through the soil. The deeper a grain lies, the older it is.

The layers are a sketch. Depths are not measurements from either place.
"""
from shapely import affinity

from beat20_west import madagascar
from svgkit import DETAIL, INDIGO, INDIGO_L, INK, INK_L, OCHRE, OCHRE_L, OUTLINE, RED, SHELL, Part, ellipse, line, place, poly, rect, write_layers

UP = 60
TOPS = tuple(y - UP for y in (380, 500, 640, 790, 960))                   # the same four layers on both sides
FILLS = (INK_L, OCHRE, SHELL, OCHRE_L)
LEFT, RIGHT = (110, 900), (1020, 1810)


def edge(x0, x1, y, n):
    flat = 0 if y in (TOPS[0], TOPS[-1]) else 9
    return [(x0 + (x1 - x0) * k / 6, y + flat * ((k * 7 + n * 5) % 3 - 1)) for k in range(7)]


def section(x0, x1, pid):
    parts = []
    for i, fill in enumerate(FILLS):
        top, low = line(*edge(x0, x1, TOPS[i], i), smooth=True), line(*edge(x0, x1, TOPS[i + 1], i + 1), smooth=True)
        parts.append(Part(f"{pid}_{i}", poly(list(top.coords) + list(low.coords)[::-1]), fill=fill))
    return parts


def rice(x, y, r):
    g = ellipse(x, y, 25, 10, r)
    return Part("rice", g, fill=SHELL, stroke=DETAIL)


def mung(x, y):
    return Part("mung", ellipse(x, y, 16, 14), fill=INDIGO_L, stroke=DETAIL, details=[(line((x - 5, y - 6), (x + 5, y - 6)), DETAIL, INK)])


def older_layer():
    """Red lines above and below the layer that matters."""
    x0, x1 = LEFT
    return [Part("focus", rect(0, 0, 1, 1), stroke=0, details=[(line(*edge(x0, x1, TOPS[i], i), smooth=True), OUTLINE, RED, "free") for i in (2, 3)])]


MEET = (960, 560)


def ancestry(side):
    """One of two equal lines that meet at Madagascar. No arrowheads, no shares."""
    x, y = MEET
    g = line((x + side * 640, y - 90), (x + side * 330, y - 70), (x, y), smooth=True)
    return [Part("ancestry", rect(0, 0, 1, 1), stroke=0, details=[(g, OUTLINE, INDIGO, "free")])]


if __name__ == "__main__":
    a, b = LEFT[0], RIGHT[0]
    write_layers("beats/beat23", {
        **{f"soil_{i}": [section(*LEFT, "comoros")[i], section(*RIGHT, "madagascar")[i]] for i in range(4)},
        "island": [p.moved(lambda g: affinity.translate(g, 630, 0)) for p in madagascar()],
        "from_africa": ancestry(-1), "from_asia": ancestry(1), "meeting": [Part("meeting", ellipse(*MEET, 18, 18), fill=RED)],
        "rice_old": [rice(a + x, y - UP, r) for x, y, r in ((90, 700, 20), (210, 740, -30), (330, 690, 10), (470, 735, 35), (600, 695, -15), (710, 740, 15))],
        "mung_old": [mung(a + x, y - UP) for x, y in ((150, 745), (270, 695), (400, 740), (535, 690), (660, 735))],
        "rice_new": [rice(b + x, y - UP, r) for x, y, r in ((100, 560, 15), (240, 590, -25), (380, 555, 30), (520, 592, -10), (670, 565, 20))],
        "focus": older_layer()})
