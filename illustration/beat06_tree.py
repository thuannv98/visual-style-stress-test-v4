"""Beat 6: a family tree of languages, read from the many leaves down to one root.

The shape is made up from a fixed random seed. It is not the published tree.
"""
import random

from svgkit import DETAIL, INK, INDIGO, OCHRE, OUTLINE, PAPER, RED, Part, ellipse, line, rect, unary_union, write_layers

LEAVES, X0, X1, TOP, ROOT, BANDS = 84, 170, 1750, 300, 850, 6


def tree():
    rnd = random.Random(7)
    step = (X1 - X0) / (LEAVES - 1)
    nodes = [(X0 + i * step, TOP) for i in range(LEAVES)]
    leaves, bands = list(nodes), []
    for b in range(1, BANDS + 1):
        y = TOP + (ROOT - TOP) * (b / BANDS) ** .9
        target = max(1, round(LEAVES / (LEAVES ** (b / BANDS))))
        groups = [[n] for n in nodes]
        while len(groups) > target:                 # join neighbours, small groups first
            i = min(range(len(groups) - 1), key=lambda k: len(groups[k]) + len(groups[k + 1]) + rnd.random() * 1.6)
            groups[i:i + 2] = [groups[i] + groups[i + 1]]
        lines, nxt = [], []
        for g in groups:
            x = sum(n[0] for n in g) / len(g) if target > 1 else 960
            bar = y - 26
            for n in g:
                lines.append(line(n, (n[0], bar)))
            if len(g) > 1 or g[0][0] != x:
                lines.append(line((min(n[0] for n in g + [(x, 0)]), bar), (max(n[0] for n in g + [(x, 0)]), bar)))
            lines.append(line((x, bar), (x, y)))
            nxt.append((x, y))
        bands.append(lines)
        nodes = nxt
    return leaves, bands


if __name__ == "__main__":
    leaves, bands = tree()
    free = lambda pid, g, w, c: Part(pid, rect(0, 0, 1, 1), stroke=0, details=[(unary_union(g), w, c, "free")])
    layers = {"leaves": [Part(f"leaf_{i}", ellipse(x, y - 8, 7, 7), fill=OCHRE, stroke=DETAIL) for i, (x, y) in enumerate(leaves)]}
    for i, g in enumerate(bands):
        layers[f"band_{i + 1}"] = [free(f"band_{i + 1}", g, DETAIL if i < 3 else OUTLINE, INK)]
    layers["root"] = [Part("root", ellipse(960, ROOT + 14, 30, 30), fill=RED)]
    write_layers("beats/beat06", layers, amp=.3)
