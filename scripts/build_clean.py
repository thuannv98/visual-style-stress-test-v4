"""Joins the clips in order with no stamp and no subtitles, and adds a finished sound mix as it is.

    python3 scripts/build_clean.py <video with the finished sound, or none> <output file> [frames file] [clip name stem]

Audio is copied, not re-encoded. Colours are converted to BT.709 and tagged, which is what HD players
expect. A clip whose length differs from data/timed/frames.json stops the build.
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

from build_draft import VERSION


def main(sound, out, plan_file="data/timed/frames.json", stem="beat"):
    plan = json.loads(Path(plan_file).read_text())
    audio = ([], ["-an"], []) if sound == "none" else (["-i", sound], ["-map", "1:a"], ["-c:a", "copy"])
    clips = []
    for n, want in ((int(k), v) for k, v in plan["frames"].items()):
        f = Path(f"out/{stem}{VERSION.get(n, f'{n:02d}') if stem == 'beat' else f'{n:02d}'}.mp4").resolve()
        frames = int(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "stream=nb_frames", "-of", "csv=p=0", f]).decode().strip(",\n "))
        assert frames == want, f"beat {n}: {frames} frames, expected {want}"
        clips.append(f)
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", suffix=".txt") as lst:
        lst.write("".join(f"file '{f}'\n" for f in clips))
        lst.flush()
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst.name, *audio[0], "-map", "0:v", *audio[1],
                        "-vf", "scale=in_range=full:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709:flags=accurate_rnd+full_chroma_int,format=yuv420p,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709",
                        "-c:v", "libx264", "-preset", "medium", "-crf", "14", "-profile:v", "high", "-g", "15", "-bf", "2",
                        "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
                        *audio[2], "-movflags", "+faststart", out], check=True)
    print(len(clips), "clips", sum(plan["frames"].values()), "frames ->", out)


if __name__ == "__main__":
    main(*sys.argv[1:5])
