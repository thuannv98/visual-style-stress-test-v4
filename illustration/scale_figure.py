"""The one anonymous figure used for scale in cutaways and architecture. Origin at the feet."""
from svgkit import INK, Part, blob, ellipse, unary_union


def scale_figure(x, y, height, pid="scale_figure"):
    k = height / 100
    body = blob([(x - 17 * k, y - 70 * k), (x + 17 * k, y - 70 * k), (x + 21 * k, y - 34 * k), (x + 12 * k, y), (x - 12 * k, y), (x - 21 * k, y - 34 * k)])
    return Part(pid, unary_union([body, ellipse(x, y - 86 * k, 13 * k, 14 * k)]), fill=INK, stroke=0)
