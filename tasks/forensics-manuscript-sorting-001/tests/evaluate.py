"""Strict offline scorer. Only aggregate diagnostic counts leave the verifier."""

import json
import os
import stat
import sys
from pathlib import Path


def unique(entries):
    out = {}
    for k, v in entries:
        if k in out:
            raise ValueError("duplicate key")
        out[k] = v
    return out


def invalid(token):
    raise ValueError("unexpected numeric token")


def read(path):
    fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    with os.fdopen(fd, "rb") as f:
        if not stat.S_ISREG(os.fstat(f.fileno()).st_mode):
            raise ValueError("expected regular file")
        raw = f.read(16385)
    if len(raw) > 16384:
        raise ValueError("answer too large")
    return json.loads(
        raw.decode("utf-8"),
        object_pairs_hook=unique,
        parse_float=invalid,
        parse_int=invalid,
        parse_constant=invalid,
    )


def score(submitted, gt):
    if type(submitted) is not dict or submitted.keys() != gt.keys():
        return {"reward": 0, "status": "invalid fields"}
    if not all(isinstance(v, str) and len(v) == 12 for v in submitted.values()):
        return {"reward": 0, "status": "invalid batch"}
    return {
        "reward": int(submitted == gt),
        "correct_assignments": sum(
            x == y for k, v in gt.items() for x, y in zip(v, submitted[k])
        ),
        "correct_batches": sum(submitted[k] == v for k, v in gt.items()),
    }


def main():
    gt = json.loads(Path(__file__).with_name("gt.json").read_text("utf-8"))
    report = {"reward": 0, "status": "invalid or missing answer"}
    try:
        report = score(read(Path(sys.argv[1]) / "answer.json"), gt)
    except (OSError, ValueError, OverflowError, RecursionError, TypeError):
        pass
    d = Path(sys.argv[2])
    d.mkdir(exist_ok=True, parents=True)
    (d / "reward.txt").write_text(str(report["reward"]) + "\n")
    (d / "report.json").write_text(json.dumps(report) + "\n")


if __name__ == "__main__":
    main()
