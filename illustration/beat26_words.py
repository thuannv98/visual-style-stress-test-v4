"""Beat 26: the hand of beat 1 in front of a map. Each finger fills as a place says its word for five."""
from shapely import affinity

from beat01_hand import HAND, creases, filled
from geo import projector
from svgkit import DETAIL, INK, OCHRE, OUTLINE, PAPER, RED, Part, ellipse, write_layers

SHIFT = 300
PLACES = {"taiwan": (120.8, 22.8), "malay": (102.4, 3.2), "madagascar": (46.8, -19.5), "rapa_nui": (-109.35, -27.1)}


def moved(parts):
    return [p.moved(lambda g: affinity.translate(g, SHIFT, 0)) for p in parts]


if __name__ == "__main__":
    P = projector("beat26")
    layers = {"hand": moved([Part("hand_paper", HAND, fill=PAPER, stroke=0)]),
              "hand_lines": moved([Part("hand", HAND.buffer(-1), stroke=0, details=[(HAND.boundary, OUTLINE, INK, "free")] + creases())])}
    for i in range(5):
        layers[f"finger_{i}_new"] = moved(filled(i, RED))
        layers[f"finger_{i}"] = moved(filled(i, OCHRE))
    for name, at in PLACES.items():
        x, y = P(*at)
        print(name, round(x), round(y))
        layers[f"place_{name}"] = [Part("place", ellipse(x, y, 17, 17), fill=OCHRE)]
    write_layers("beats/beat26", layers)
