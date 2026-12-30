"""Rebuild the three local evaluation clips from a user-provided MEVIEW ZIP."""
import argparse
import hashlib
from pathlib import Path
import subprocess
import tempfile
import zipfile

import imageio_ffmpeg

ARCHIVE = "83710110d7cacfac8a4a43cf79321dc46f2d33daa1076c821e8999d1c5fd298a"
# Source, first frame, exclusive end, crop side, left, top, reference SHA-256.
CLIPS = {
    "A": (
        "sub14-1", 25, 52, 320, 840, 54,
        "d161a757562879ea3a6a9b1f09a5422c3837f68feb7b6543e2599f098cf37217",
    ),
    "B": (
        "sub05-2", 64, 86, 606, 191, 11,
        "ee5f91bbc92ce11802683d6417208c81c7e73f56cf7ed76ca28925a990e534be",
    ),
    "C": (
        "sub02-1", 81, 102, 516, 422, 54,
        "7fa7515d1e91155817e3661e0df2b69eeea484b7f5332f3b4acd9e6e98cbf172",
    ),
}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    if digest(args.archive) != ARCHIVE:
        parser.error("unexpected archive SHA-256")
    if args.output.exists() and any(args.output.iterdir()):
        parser.error("choose a new or empty output directory")
    args.output.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(args.archive) as archive, tempfile.TemporaryDirectory() as tmp:
        for key, (source, start, end, side, x, y, expected) in CLIPS.items():
            video = Path(tmp) / "input.mp4"
            video.write_bytes(archive.read(f"me-cuts/cuts/{source}.mp4"))
            out = args.output / f"{key}.mp4"
            filters = (
                f"trim=start_frame={start}:end_frame={end},"
                f"setpts=PTS-STARTPTS,crop={side}:{side}:{x}:{y}"
            )
            subprocess.run([
                imageio_ffmpeg.get_ffmpeg_exe(), "-loglevel", "error", "-i", str(video),
                "-an", "-map_metadata", "-1", "-vf", filters, "-c:v", "libx264",
                "-crf", "10", str(out),
            ], check=True)
            if digest(out) != expected:
                raise SystemExit(f"{key}: different encoding. Check the FFmpeg build.")
            print(f"{key}: matched pilot SHA-256")


if __name__ == "__main__":
    main()
