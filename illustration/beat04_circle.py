"""Beat 4: the sea as seen from a canoe, a flat disc with nothing on it."""
import math

from beat12_star_path import affine, small_canoe
from svgkit import (DETAIL, INDIGO, INDIGO_L, INK, OUTLINE, PAPER, RED, Part, ellipse, hatch, line, poly, rect, unary_union, write_layers)

CX, CY, RX, RY, THICK = 960, 640, 780, 200, 150


def rim(a0, a1, dy=0):
    return [(CX + RX * math.cos(math.radians(a)), CY + dy + RY * math.sin(math.radians(a))) for a in range(a0, a1 + 1, 2)]


def disc():
    top = ellipse(CX, CY, RX, RY)
    side = poly(rim(0, 180) + rim(0, 180, THICK)[::-1])
    under = [(line(*rim(4 + k, 176 - k, d)), DETAIL, INDIGO_L) for k, d in ((0, 50), (0, 100))]
    return [Part("disc_side", side, fill=INDIGO, details=under), Part("disc_top", top, fill=PAPER, details=[(hatch(top, 34), DETAIL, INDIGO)])]


def course(x0, x1, y, colour, pid):
    marks = unary_union([line((x, y), (x + 24, y)) for x in range(x0, x1, 44)])
    return Part(pid, rect(0, 0, 1, 1), stroke=0, details=[(marks, OUTLINE, colour, "free")])


if __name__ == "__main__":
    end = CX + int(RX * math.sqrt(1 - (40 / RY) ** 2))
    cross = end - 52
    stop = unary_union([line((cross - 22, CY + 18), (cross + 22, CY + 62)), line((cross - 22, CY + 62), (cross + 22, CY + 18))])
    boat = affine(small_canoe(CX, CY + 40), .62, (CX, CY + 40), 0)
    for p in boat:
        if p.id == "hull":
            p.fill = RED
    water = poly([(700, CY + 46), (1220, CY + 46), (1220, CY + 110), (700, CY + 110)])
    front = [Part("near_water", water, fill=PAPER, stroke=0, details=[(hatch(ellipse(CX, CY, RX, RY), 34).intersection(water), DETAIL, INDIGO)])]
    write_layers("beats/beat04", {
        "disc": disc(), "canoe": boat, "front": front,
        "course": [course(1200, cross - 50, CY + 40, INK, "course")], "stop": [Part("stop", rect(0, 0, 1, 1), stroke=0, details=[(stop, OUTLINE, INK, "free")])],
        "onward": [course(1200, 1900, CY + 40, RED, "onward")]}, pad={"canoe": 60})
