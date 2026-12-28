"""Beat 27: a canoe's wake becomes the lines of the palm, then the fingers of beat 1 fill in turn. The hand stays open."""
from beat01_hand import HAND, creases, filled
from beat12_star_path import affine, small_canoe
from svgkit import DETAIL, INDIGO, INK, OCHRE, OUTLINE, PAPER, RED, Part, H, W, hatch, line, rect, write_layers

# the long crease of the palm in beat 1; the wake is drawn on exactly the same line
WAKE = line((816, 640), (930, 690), (1060, 720), (1130, 712), smooth=True)
SIDE = [line((840, 800), (900, 700), (886, 610), (846, 580), smooth=True), line((1150, 640), (1060, 630), (980, 590), (962, 552), smooth=True)]

def free(pid, *ls):
    return Part(pid, rect(0, 0, 1, 1), stroke=0, details=[(g, w, c, "free") for g, w, c in ls])


if __name__ == "__main__":
    sea = rect(-20, -20, W + 40, H + 40)
    layers = {"sea": [Part("sea", sea, stroke=0, details=[(hatch(sea, 34), DETAIL, INDIGO)])],
              "wake": [free("wake", (WAKE, OUTLINE, RED), *[(g, DETAIL, INK) for g in SIDE])],
              "canoe": affine(small_canoe(1230, 712), .42, (1230, 712), 0)}
    layers["hand"] = [Part("hand_paper", HAND, fill=PAPER, stroke=0)]
    for i in range(5):
        layers[f"finger_{i}"] = filled(i, OCHRE)
    layers["hand_lines"] = [Part("hand", HAND.buffer(-1), stroke=0, details=[(HAND.boundary, OUTLINE, INK, "free")] + creases())]
    layers["crease_red"] = [free("crease_red", (WAKE, OUTLINE, RED))]
    write_layers("beats/beat27", layers, pad={"canoe": 900})
