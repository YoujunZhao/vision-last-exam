"""Audit the fixed batch and 100 score-independent resamples of the SAME scans.

Usage: python -B authoring/check_selection.py /path/to/hisfrag20_test
Only the local unpacked archive is used. No task files are modified.
"""

import hashlib
from io import BytesIO
import json
from pathlib import Path
import random
import sys

import numpy as np
from PIL import Image
from scipy.optimize import linear_sum_assignment

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "solution"))
from recover import sim  # noqa: E402

SCALES = ((10, 63), (16, 90), (18, 135))
BATCHES = ("I", "II", "III")
RUNS = 100


def matrix(images):
    return np.stack([sim(images, step, reach) for step, reach in SCALES])


def score(m, labels):
    # Normalization and max over each scan's three exemplars follow recover.py.
    m = m / m.mean(axis=(1, 2), keepdims=True)
    scores = m[:, 12:, :12].reshape(len(m), 12, 4, 3).max(3).mean(0)
    _, choice = linear_sum_assignment(-scores.repeat(3, axis=1))
    ordered = np.sort(scores, axis=1)
    return {
        "nearest": int(np.sum(scores.argmax(1) == labels)),
        "balanced": int(np.sum(choice // 3 == labels)),
        "min_top_two_gap": round(float(np.min(ordered[:, -1] - ordered[:, -2])), 5),
    }


def recode(file):
    with Image.open(file) as original:
        rgb = original.convert("RGB")
        buf = BytesIO()
        rgb.save(buf, format="JPEG", quality=97, subsampling=0)
    buf.seek(0)
    with Image.open(buf) as clean:
        return np.asarray(clean.convert("L"))


def main(directory):
    manifest = json.loads((ROOT / "authoring/manifest.json").read_text())
    gt = json.loads((ROOT / "tests/gt.json").read_text())
    observed = {}
    totals = np.zeros(RUNS, dtype=int)
    sizes = {}
    for batch in BATCHES:
        inputs = sorted((ROOT / "environment/assets").glob(f"{batch}_*.jpg"))
        assert len(inputs) == 24
        images = [np.asarray(Image.open(f).convert("L")) for f in inputs]
        labs = np.array(["ABCD".index(c) for c in gt[batch]])
        observed[batch] = score(matrix(images), labs)
        pools = []
        files = []
        for letter in "ABCD":
            anchor = manifest[f"{batch}_{letter}1.jpg"]
            prefix = anchor["file"].rsplit("_", 1)[0]
            candidates = sorted(directory.glob(prefix + "_*.jpg"))
            assert len(candidates) >= 6
            assert (
                hashlib.sha256((directory / anchor["file"]).read_bytes()).hexdigest()
                == anchor["sha256"]
            )
            sizes[prefix] = len(candidates)
            pools.append(list(range(len(files), len(files) + len(candidates))))
            files.extend(candidates)

        # Freeze all selections before computing the full pool's contact matrix.
        draws = []
        for seed in range(RUNS):
            rng = random.Random(f"same-source-v1/{seed}/{batch}")
            groups = [rng.sample(pool, 6) for pool in pools]
            anchors = [n for group in groups for n in group[:3]]
            queries = [(n, k) for k, group in enumerate(groups) for n in group[3:]]
            rng.shuffle(queries)
            draws.append(
                (anchors + [n for n, _ in queries], np.array([k for _, k in queries]))
            )
        # Cache pairwise scores, then normalize within each 24-piece batch.
        all_scores = matrix([recode(f) for f in files])
        for seed, (order, labels) in enumerate(draws):
            trial = all_scores[:, order][:, :, order]
            totals[seed] += score(trial, labels)["balanced"]
    return {
        "selected": observed,
        "same_scan_pool_sizes": sizes,
        "draws": RUNS,
        "mean_correct_out_of_36": float(totals.mean()),
        "minimum": int(totals.min()),
        "maximum": int(totals.max()),
        "perfect_draws": int(np.count_nonzero(totals == 36)),
        "counts_by_seed": totals.tolist(),
    }


if __name__ == "__main__":
    print(json.dumps(main(Path(sys.argv[1])), indent=2))
