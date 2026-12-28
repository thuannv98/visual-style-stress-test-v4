# Visual style stress test

Four test frames for the channel style (a map, a ship cutaway, a scene with people, a building) and the first animated scenes. All artwork is SVG made by code.

## Run

```bash
npm install
pip install shapely numpy
npm run build       # build every SVG and check the style rules
npm run check       # measure labels on real rendered frames
npm run render      # stills, 360 px phone checks and videos, into out/. Add names to render only those
```

Set `BROWSER=/path/to/chrome` to use an installed Chrome instead of the one Remotion downloads.

## Where things are

| Path | What |
|---|---|
| `config/style-tokens.json` | Colours, line widths, type, motion. Nothing specific to one map |
| `data/map_*.json` | One file per map: area, coastline, stops, routes, labels, camera |
| `data/scenes.json` | Labels for Frames 2 to 4 and the character sheet |
| `data/beats.json` | Animated scenes: which layers appear, move or leave, and when. Map scenes have their own `beat*.json` |
| `illustration/` | Drawing code. `svgkit.py` is the kit, `characters.py` the people |
| `frames/` | Built SVG: `_fill`, `_line` and combined, plus `rig/` for animation. Sources in `NOTES.md` |
| `REPORT.md` | Full checker output, including the run on v10 |
| `EXCEPTIONS.md` | Deliberate exceptions and rules not met |

New map: copy a file in `data/`, set the projection, then run `python3 scripts/build_land.py data/your_map.json` to fill in the coastline. Add it to `remotion/Root.tsx`.
