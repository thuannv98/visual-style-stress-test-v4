"""Beats 7 and 8: pots and stone tools along a path, then the threads of ancient DNA."""
from geo import projector
from svgkit import DETAIL, INK, OCHRE, OCHRE_L, OUTLINE, RED, SHELL, Part, blob, ellipse, limb, line, place, rect, write_layers


def pot(fill):
    """A round pot with a flared rim. A general shape, not a copy of one find."""
    body = blob([(-26, -78, 1), (-58, -34), (-44, 6), (0, 22), (44, 6), (58, -34), (26, -78, 1)])
    marks = [(line((x, -46), (x + 8, -32), (x + 16, -46)), DETAIL, INK) for x in range(-48, 40, 16)]
    return [Part("pot", body, fill=fill, details=marks + [(line((-60, -54), (60, -54)), DETAIL, INK), (line((-60, -24), (60, -24)), DETAIL, INK)]),
            Part("rim", blob([(-46, -98, 1), (46, -98, 1), (28, -76, 1), (-28, -76, 1)]), fill=fill)]


def adze(fill):
    """A stone blade tied across the end of a bent wooden handle."""
    return [Part("handle", limb([(34, 24), (12, -40), (-4, -86)], 17, 22), fill=OCHRE_L),
            Part("blade", blob([(-66, -66, 1), (-58, -92, 1), (34, -108, 1), (36, -78, 1)]), fill=fill, details=[(line((-46, -62), (-40, -96)), DETAIL, INK)]),
            Part("lashing", rect(-12, -110, 24, 42), fill=SHELL, stroke=DETAIL, details=[(line((-14, y), (14, y - 5)), DETAIL, INK) for y in (-98, -88, -78)])]


# icon centres in canvas pixels, beside the path; spaced for reading, not at find sites
SPOTS = [(580, 190), (626, 352), (730, 486), (964, 536), (1140, 590), (1290, 700), (1450, 800), (1680, 730)]


def light(x, y, pid):
    return [Part(pid, ellipse(x, y, 17, 17), fill=OCHRE, stroke=DETAIL), Part(pid + "_core", ellipse(x, y, 6, 6), fill=SHELL, stroke=0)]


def rays(x, y, pid):
    import math
    return Part(pid, rect(0, 0, 1, 1), stroke=0, details=[(line((x + 25 * math.cos(a), y + 25 * math.sin(a)), (x + 36 * math.cos(a), y + 36 * math.sin(a))), DETAIL, INK, "free") for a in [k * math.pi / 4 for k in range(8)]])


if __name__ == "__main__":
    layers = {}
    for i, (x, y) in enumerate(SPOTS):
        for tag, fill in (("_new", RED), ("", OCHRE)):
            layers[f"icon_{i}{tag}"] = place((adze if i % 2 else pot)(fill), x, y + 36, .86)
    write_layers("beats/beat07", layers)

    P = projector("beat08")
    v, t = P(168.3, -17.8), P(-175.2, -21.1)
    ends = {"taiwan": P(121, 23.6), "luzon": P(121.2, 17.2)}
    spots = [(v[0] - 26, v[1] + 14), (v[0] + 26, v[1] + 14), (v[0], v[1] - 30), t]
    layers = {}
    for name, (ex, ey) in ends.items():
        threads = []
        for (sx, sy), lift in (((v[0], v[1]), 140), (t, 150)):
            mid = ((sx + ex) / 2 + lift * .6, (sy + ey) / 2 - lift)
            threads.append((line((sx, sy), mid, (ex, ey), smooth=True), OUTLINE, RED, "free"))
        layers[f"threads_{name}"] = [Part("threads", rect(0, 0, 1, 1), stroke=0, details=threads)]
        layers[f"end_{name}"] = [Part("end", ellipse(ex, ey, 11, 11), fill=RED, stroke=DETAIL)]
    for i, (x, y) in enumerate(spots):
        layers[f"light_{i}"] = light(x, y, "light")
    layers["glow"] = [rays(*t, "glow_t"), Part("glow_v", rect(0, 0, 1, 1), stroke=0, details=[(ellipse(v[0], v[1], 74, 74).boundary, DETAIL, INK, "free")])]
    write_layers("beats/beat08", layers)
