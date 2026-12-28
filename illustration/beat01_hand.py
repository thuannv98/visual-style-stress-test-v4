"""Beat 1: an open hand, palm to the viewer. The fingers fill with colour as they are counted."""
from shapely import affinity
from shapely.ops import unary_union

from svgkit import DETAIL, INK, OCHRE, OUTLINE, PAPER, RED, Part, blob, limb, line, write_layers

# base, tip, width at the base and tip: thumb first, then index to little finger
FINGERS = [((812, 742), (612, 560), 104, 78), ((862, 560), (800, 226), 92, 74), ((956, 540), (950, 160), 96, 76),
           ((1048, 556), (1100, 214), 92, 72), ((1126, 616), (1232, 352), 82, 62)]


def finger(i, trim=0.0):
    (x0, y0), (x1, y1), w0, w1 = FINGERS[i]
    a = (x0 + (x1 - x0) * trim, y0 + (y1 - y0) * trim)
    return limb([a, (x1, y1)], w0 + (w1 - w0) * trim, w1)


PALM = blob([(822, 560), (900, 520), (1010, 512), (1100, 540), (1166, 610), (1172, 740), (1130, 872), (1100, 960), (1100, 1140, 1), (870, 1140, 1), (870, 980), (806, 880), (770, 760), (786, 640)])
HAND = unary_union([PALM] + [finger(i) for i in range(5)]).buffer(14).buffer(-14)


def creases():
    out = [((840, 800), (900, 700), (886, 610), (846, 580)), ((816, 640), (930, 690), (1060, 720), (1130, 712)), ((1150, 640), (1060, 630), (980, 590), (962, 552))]
    ls = [(line(*c, smooth=True), DETAIL, INK) for c in out]
    for i in range(5):
        (x0, y0), (x1, y1), w0, _ = FINGERS[i]
        d = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** .5
        nx, ny = -(y1 - y0) / d, (x1 - x0) / d
        for t in ((.52,) if i == 0 else (.34, .66)):
            cx, cy, h = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, w0 * .27
            ls.append((line((cx - nx * h, cy - ny * h), (cx + nx * h, cy + ny * h)), DETAIL, INK))
    return ls


def filled(i, colour):
    """A finger's colour only. The hand's own lines are printed on top."""
    g = finger(i, .5 if i == 0 else .16).intersection(HAND).buffer(-3)
    return [Part(f"finger_{i}", g, fill=colour, stroke=0)]


if __name__ == "__main__":
    layers = {"hand": [Part("hand_paper", HAND, fill=PAPER, stroke=0)],
              "hand_lines": [Part("hand", HAND.buffer(-1), stroke=0, details=[(HAND.boundary, OUTLINE, INK, "free")] + creases())]}
    for i in range(5):
        layers[f"finger_{i}_new"] = filled(i, RED)
        layers[f"finger_{i}"] = filled(i, OCHRE)
    write_layers("beats/beat01", layers)
