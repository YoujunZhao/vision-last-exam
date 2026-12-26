"""Hand-tracked masks for the three source videos. Frame indices start at zero."""

import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

TRACKS = json.loads(Path(__file__).with_name("tracks.json").read_text())
# Q2 face and bib landmarks were marked on a 75% preview of an offset crop.
times = list(range(0, 100, 3)) + list(range(100, 106))
heads, chests, backs = [TRACKS["q2"][name] for name in ("heads", "chests", "backs")]


def interp(t, a, p):
    return [
        round(np.interp(t, a, col) / 0.75) + c for col, c in zip(zip(*p), [300, 100])
    ]


def mask_q2(a, i):
    rgb = np.frombuffer(a, dtype="uint8").reshape(720, 1276, 3)
    im = Image.fromarray(rgb).convert("L")
    soft = im.filter(ImageFilter.GaussianBlur(22))
    hx, hy = interp(i, times, heads)
    cx, cy = interp(i, times, chests)
    bx, by = interp(i, [b[0] for b in backs], [b[1:] for b in backs])
    m = Image.new("L", im.size, 0)
    ink = ImageDraw.Draw(m)

    def ellipse(x, y, rx, ry):
        ink.ellipse((x - rx, y - ry, x + rx, y + ry), fill=255)

    ink.rectangle((0, 0, 358, 156), fill=255)
    # Stadium advertising outside the player. Keep yellow shaft visible.
    left = np.interp(
        i,
        [0, 17, 33, 45, 54, 66, 81, 90, 99, 105],
        [400, 402, 396, 379, 355, 332, 374, 390, 377, 350],
    )
    right = np.interp(
        i,
        [0, 17, 33, 45, 54, 66, 81, 90, 99, 105],
        [660, 655, 613, 589, 586, 539, 570, 607, 583, 680],
    )
    ink.rectangle((0, 280, round(left), 575), fill=255)
    ink.rectangle((round(right), 280, 1275, 575), fill=255)
    if i >= 90:
        ink.rectangle(
            (
                round(right) - int(np.interp(i, [90, 98, 102, 105], [0, 23, 49, 48])),
                354,
                1275,
                500,
            ),
            fill=255,
        )
    if i >= 49:
        b = np.asarray(m).copy()
        rr, gg, bb = (
            rgb[260:500, :, 0].astype("int16"),
            rgb[260:500, :, 1].astype("int16"),
            rgb[260:500, :, 2].astype("int16"),
        )
        yellow = (
            (gg - bb > 23)
            & (rr - bb > 16)
            & (gg > 108)
            & (gg > rr - 18)
            & (np.arange(1276)[None, :] > 520)
        )
        shaft = Image.fromarray((yellow * 255).astype("uint8")).filter(
            ImageFilter.MaxFilter(9)
        )
        b[260:500][np.array(shaft) > 0] = 0
        m = Image.fromarray(b)
        ink = ImageDraw.Draw(m)
    # Keep torso outlines. Hide chest/back tags and face in every frame.
    ellipse(hx, hy, 39 if i < 101 else 46, 48 if i < 101 else 41)
    if i < 51:
        ellipse(cx, cy, 66, 67)
    elif i < 101:
        ellipse(cx, cy, 30 if i > 53 else 44, 46)
        ellipse(bx, by, 27, 44)
    else:
        ellipse(cx, cy, 55, 45)
    mask = m.filter(ImageFilter.GaussianBlur(4))
    out = Image.composite(soft, im, mask).crop((126, 0, 1086, 720))
    return out.tobytes()


# The two DLV tracks use a 320 x 180 reference frame.
def mask_dlv(im, n, question):
    w, h = im.size
    f = w // 320

    def blur(x, y, xx, yy, r, ellipse=False):
        rect = (
            max(0, round(x * f)),
            max(0, round(y * f)),
            min(w, round(xx * f)),
            min(h, round(yy * f)),
        )
        if rect[2] <= rect[0] or rect[3] <= rect[1]:
            return
        a = im.crop(rect)
        v = a.filter(ImageFilter.GaussianBlur(r * f))
        if ellipse:
            m = Image.new("L", a.size, 0)
            ImageDraw.Draw(m).ellipse((0, 0, a.width - 1, a.height - 1), 255)
            im.paste(v, rect, m.filter(ImageFilter.GaussianBlur(0.65 * f)))
        else:
            im.paste(v, rect)

    blur(0, 0, 46, 31, 8)
    blur(249, 0, 320, 30, 9)
    frames, xs, ys = zip(*TRACKS[question])
    x, y = np.interp(n, frames, xs), np.interp(n, frames, ys)
    if question == "q1":
        if n <= 110:
            blur(56, 130, 264, 169 if n <= 89 else 158, 13)
        if n >= 236:
            blur(0, 62, 38, 125, 10)
        blur(x - 7, y - 7, x + 7, y + 7, 4, True)
        bx = x + np.interp(
            n, [0, 110, 170, 197, 230, 245, 251], [4, 3, 2, 4, 2, -3, -6]
        )
        blur(bx - 9, y + 6, bx + 9, y + 24, 5, True)
    elif question == "q3":
        bx = x + np.interp(
            n,
            [70, 140, 230, 248, 256, 274, 295, 307, 315, 320],
            [-2, 1, 2, -4, -6, 4, 2, -3, -9, -6],
        )
        by = y + np.interp(
            n,
            [70, 125, 190, 228, 249, 274, 292, 302, 311, 320],
            [35, 35, 39, 39, 36, 32, 30, 30, 27, 19],
        )
        blur(bx - 14, by - 15, bx + 14, by + 15, 7, True)
        blur(x - 11, y - 13, x + 11, y + 13, 6, True)
    return im.crop((40 * f, 0, 280 * f, h))
