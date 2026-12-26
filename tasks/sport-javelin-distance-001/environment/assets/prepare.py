"""Resolve, crop and mask the three trials in a disposable build stage."""

import hashlib
import json
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from urllib.request import urlopen

from masks import mask_dlv, mask_q2
from PIL import Image


def download(spec, path):
    for attempt in range(3):
        try:
            with urlopen(spec["url"], timeout=55) as response:
                payload = response.read(spec["size"] + 1)
            if (
                len(payload) != spec["size"]
                or hashlib.sha256(payload).hexdigest() != spec["sha256"]
            ):
                raise ValueError("source failed size or SHA-256 check")
            path.write_bytes(payload)
            return
        except (OSError, ValueError):
            if attempt == 2:
                raise
            time.sleep(2**attempt)


def prepare(question, spec, source, dest):
    first, last = spec["frames"]
    width, height = spec["width"], spec["height"]
    color = question == "q2"  # Preserve the yellow shaft while masking the advertising.
    out_width = 960 if color else width * 3 // 4
    in_bytes = width * height * (3 if color else 1)
    ffmpeg = ["ffmpeg", "-nostdin", "-v", "error", "-xerror"]
    decode = ffmpeg + [
        "-i",
        str(source),
        "-map",
        "0:v:0",
        "-vf",
        f"trim=start_frame={first}:end_frame={last + 1},setpts=PTS-STARTPTS",
        "-fps_mode",
        "passthrough",
        "-f",
        "rawvideo",
        "-pix_fmt",
        "rgb24" if color else "gray",
        "pipe:1",
    ]
    encode = ffmpeg + [
        "-f",
        "rawvideo",
        "-s",
        f"{out_width}x{height}",
        "-pix_fmt",
        "gray",
        "-r",
        str(spec["fps"]),
        "-i",
        "pipe:0",
        "-map_metadata",
        "-1",
        "-an",
        "-sn",
        "-dn",
        "-c:v",
        "libx264",
        "-preset",
        "medium" if color else "veryfast",
        "-crf",
        "15" if color else "16",
        "-pix_fmt",
        "yuv420p",
        "-movflags",
        "+faststart",
        "-y",
        str(dest),
    ]
    with (
        subprocess.Popen(decode, stdout=subprocess.PIPE) as reader,
        subprocess.Popen(encode, stdin=subprocess.PIPE) as writer,
    ):
        for n in range(first, last + 1):
            raw = reader.stdout.read(in_bytes)
            if len(raw) != in_bytes:
                raise ValueError(f"{question} missing frame {n}")
            if color:
                result = mask_q2(raw, n)
            else:
                image = Image.frombytes("L", (width, height), raw)
                result = mask_dlv(image, n, question).tobytes()
            writer.stdin.write(result)
        writer.stdin.close()
        if reader.wait() or writer.wait():
            raise RuntimeError(f"transcode failed for {question}")


def verify(question, spec, path):
    info = json.loads(
        subprocess.check_output(
            [
                "ffprobe",
                "-v",
                "error",
                "-count_frames",
                "-show_streams",
                "-show_format",
                "-of",
                "json",
                str(path),
            ]
        )
    )
    (stream,) = info["streams"]
    first, last = spec["frames"]
    expected = (
        "video",
        960 if question == "q2" else spec["width"] * 3 // 4,
        spec["height"],
        f"{spec['fps']}/1",
        str(last - first + 1),
    )
    actual = tuple(
        stream[key]
        for key in ("codec_type", "width", "height", "avg_frame_rate", "nb_read_frames")
    )
    if actual != expected:
        raise ValueError(f"unexpected stream for {question}: {actual}")
    for item in (stream, info["format"]):
        if set(item.get("tags", {})) - {
            "major_brand",
            "minor_version",
            "compatible_brands",
            "encoder",
            "language",
            "handler_name",
            "vendor_id",
        }:
            raise ValueError(f"unexpected metadata in {question}")


def main(folder):
    sources = json.loads(Path(__file__).with_name("sources.json").read_text())
    folder.mkdir(parents=True, exist_ok=True)
    for question in ("q1", "q2", "q3"):
        print("Preparing", question, flush=True)
        spec = sources[question]
        output = folder / (question + ".mp4")
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "source.mp4"
            download(spec, source)
            prepare(question, spec, source, output)
        verify(question, spec, output)


if __name__ == "__main__":
    main(Path(sys.argv[1]))
