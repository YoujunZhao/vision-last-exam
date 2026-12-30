"""Post-hoc visual checks. Run from the task root with OpenCV and NumPy.

The regions were inspected with knowledge of the labels. No label lookup,
threshold classifier or annotation file is used by this diagnostic.
"""
from pathlib import Path

import cv2
import numpy as np


def frames(name):
    video = cv2.VideoCapture(str(Path("environment/assets") / (name + ".mp4")))
    images = []
    while True:
        ok, frame = video.read()
        if not ok:
            break
        images.append(cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY))
    video.release()
    return images


def lip_motion(images, seeds, size):
    # Image-left corner, lip center, image-right corner, two outer eye anchors.
    points = [np.float32(seeds)]
    for previous, current in zip(images, images[1:14]):
        nxt, status, _ = cv2.calcOpticalFlowPyrLK(
            previous, current, points[-1], None, winSize=(size, size), maxLevel=2
        )
        if not status.all():
            raise ValueError("Lost a tracking point")
        points.append(nxt)
    p = np.stack(points)
    axis = p[:, 4] - p[:, 3]
    axis /= np.linalg.norm(axis, axis=1, keepdims=True)
    up = np.stack([axis[:, 1], -axis[:, 0]], axis=1)
    corners = p[:, [0, 2]] - p[:, 1:2]
    height = (corners * up[:, None]).sum(axis=2)
    return height[8:14].mean(axis=0) - height[:4].mean(axis=0)


def main():
    print("OpenCV", cv2.__version__, "NumPy", np.__version__)
    for name, count, seeds, sizes in [
        ("A", 27, [(133,158), (150,158), (168,160), (128,103), (188,106)], [11,15,19]),
        ("C", 21, [(216,413), (253,411), (300,407), (183,274), (334,257)], [21,27,33]),
    ]:
        images = frames(name)
        assert len(images) == count
        for size in sizes:
            left, right = lip_motion(images, seeds, size)
            print(f"{name} window {size}: left {left:.2f}, right {right:.2f}, gap {right-left:.2f} px")

    images = frames("B")
    assert len(images) == 21
    # Horizontal furrows produce a vertical luminance change over six rows.
    for start, stop in [(0, 4), (8, 11), (12, 15)]:
        region = np.float32(images[start:stop])[:, 175:245, 205:290]
        contrast = np.abs(region[:, 6:] - region[:, :-6]).mean()
        print(f"B frames {start}-{stop-1}: forehead contrast {contrast:.2f}")


if __name__ == "__main__":
    main()
