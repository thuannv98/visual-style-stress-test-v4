"""Beat 27: a canoe's wake becomes the lines of the palm, then the fingers of beat 1 close."""
from beat01_hand import FINGERS, HAND, PALM, creases, finger
from beat12_star_path import affine, small_canoe
from svgkit import DETAIL, INK, OUTLINE, PAPER, RED, Part, ellipse, hatch, INDIGO, limb, line, rect, unary_union, write_layers, W, H

# the long crease of the palm in beat 1; the wake is drawn on exactly the same line
WAKE = line((816, 640), (930, 690), (1060, 720), (1130, 712), smooth=True)
SIDE = [line((840, 800), (900, 700), (886, 610), (846, 580), smooth=True), line((1150, 640), (1060, 630), (980, 590), (962, 552), smooth=True)]
FOLD = [((800, 742), (930, 800), 100), ((864, 590), (882, 700), 96), ((956, 572), (956, 690), 98), ((1046, 588), (1032, 700), 94), ((1122, 640), (1096, 736), 84)]
ORDER = (4, 3, 2, 1, 0)                         # little finger first, thumb last


def free(pid, *ls):
    return Part(pid, rect(0, 0, 1, 1), stroke=0, details=[(g, w, c, "free") for g, w, c in ls])


def hand(folded):
    """The hand with these fingers closed onto the palm."""
    up = [finger(i) for i in range(5) if i not in folded]
    knuckles = [ellipse(*FINGERS[i][0], FINGERS[i][2] / 2, FINGERS[i][2] / 2) for i in folded if i]
    shape = unary_union([PALM] + up + knuckles).buffer(14).buffer(-14)
    shape = max(getattr(shape, "geoms", [shape]), key=lambda g: g.area)
    parts = [Part("hand", shape, fill=PAPER, details=[c for n, c in enumerate(creases()) if n < 3 or not is_on(c[0], folded)])]
    parts.append(free("palm_line", (WAKE, OUTLINE, RED)))
    for i in sorted(folded, reverse=True):
        a, b, w = FOLD[i]
        nail = line((b[0] - 18, b[1] + 14), (b[0], b[1] + 24), (b[0] + 18, b[1] + 14), smooth=True)
        parts.append(Part(f"folded_{i}", limb([a, b], w, w * .9), fill=PAPER, details=[(nail, DETAIL, INK)] if i else []))
    return parts


def is_on(crease, folded):
    return any(finger(i, .2).intersects(crease) for i in folded)


if __name__ == "__main__":
    sea = rect(-20, -20, W + 40, H + 40)
    layers = {"sea": [Part("sea", sea, stroke=0, details=[(hatch(sea, 34), DETAIL, INDIGO)])],
              "wake": [free("wake", (WAKE, OUTLINE, RED), *[(g, DETAIL, INK) for g in SIDE])],
              "canoe": affine(small_canoe(1230, 712), .42, (1230, 712), 0)}
    for n in range(6):
        layers[f"hand_{n}"] = hand(ORDER[:n])
    write_layers("beats/beat27", layers, pad={"canoe": 900})
