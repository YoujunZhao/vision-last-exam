"""Score contact across each scan's missing strips. Reads only public JPEGs."""

import sys
import itertools
import json
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import fft, ndimage
from scipy.optimize import linear_sum_assignment


def desc(a, s, delta):
    m = np.pad(a.astype("f") > 35, 1)
    h, w = m.shape
    # average occupancy pooling
    im = Image.fromarray(m.astype("uint8") * 255).resize(
        (round(w / s), round(h / s)), Image.Resampling.BOX
    )
    m = np.pad(np.array(im) > 114, 8)
    d = ndimage.distance_transform_edt(~m)
    return m.astype("f"), np.clip(1 - d / (delta / s), 0, 1).astype("f")


def sim(ims, s, delta):
    L = [desc(a, s, delta) for a in ims]
    size = [fft.next_fast_len(2 * max(a.shape[i] for a, b in L)) for i in range(2)]
    X = [(fft.rfft2(a, s=size), fft.rfft2(b, s=size)) for a, b in L]
    M = np.zeros((len(ims), len(ims)))
    # All pair scores set a single scale factor for each pooling resolution.
    for i, j in itertools.combinations(range(len(ims)), 2):
        a, b = X[i]
        c, d = X[j]
        # Reward proximity of soft margins but penalize overlapping paper.
        r = fft.irfft2(b * d.conj() - 6 * a * c.conj(), s=size)
        M[i, j] = M[j, i] = r.max() / (L[i][0].sum() * L[j][0].sum()) ** 0.25
    return M


def solve(folder):
    results = {}
    for block in ("I", "II", "III"):
        ims = [
            np.asarray(Image.open(p).convert("L"))
            for p in sorted(folder.glob(f"{block}_*.jpg"))
        ]
        mats = []
        for scale, reach in [(10, 63), (16, 90), (18, 135)]:
            matrix = sim(ims, scale, reach)
            mats.append((matrix / matrix.mean())[12:, :12].reshape(12, 4, 3).max(2))
        scores = np.mean(mats, 0)

        def assign(score):
            # Three interchangeable capacity slots per source scan.
            rows, cols = linear_sum_assignment(-np.repeat(score, 3, axis=1))
            return "".join("ABCD"[i // 3] for i in cols), score[rows, cols // 3].sum()

        result, total = assign(scores)
        results[block] = result
        print(block, "per scale", *[assign(m)[0] for m in mats], file=sys.stderr)
        gaps = []
        for i, ch in enumerate(result):
            s = scores.copy()
            s[i, "ABCD".index(ch)] = -1e6
            gaps.append(total - assign(s)[1])
        print(block, "best alternative gap", min(gaps), file=sys.stderr)
    return results


if __name__ == "__main__":
    print(json.dumps(solve(Path(sys.argv[1])), indent=2))
