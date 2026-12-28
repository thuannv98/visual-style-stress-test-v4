"""Puts art on top of a map: the same projection as MapScene, in canvas pixels."""
import json
import os

from svgkit import ROOT

MARGIN = 60


def projector(name):
    with open(os.path.join(ROOT, "data", f"{name}.json"), encoding="utf-8") as f:
        p = json.load(f)["projection"]
    kx = (p["canvas_width"] - 2 * MARGIN) / (p["lon_max"] - p["lon_min"])
    ky = (p["canvas_height"] - 2 * MARGIN) / (p["lat_max"] - p["lat_min"])
    return lambda lon, lat: (MARGIN + ((lon + 360 if lon < p["lon_min"] else lon) - p["lon_min"]) * kx, MARGIN + (p["lat_max"] - lat) * ky)
