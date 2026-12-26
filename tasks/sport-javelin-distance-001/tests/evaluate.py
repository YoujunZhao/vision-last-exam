"""Grade three attempt marks offline, with inclusive decimal limits."""

import argparse
import json
import stat
from decimal import Decimal, InvalidOperation, Overflow, localcontext
from pathlib import Path

MAX_BYTES = 4096
TOLERANCE = Decimal("2.00")


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate key")
        result[key] = value
    return result


def reject_constant(value):
    raise ValueError("nonstandard number")


def load_prediction(path):
    info = path.lstat()
    if not stat.S_ISREG(info.st_mode) or info.st_size > MAX_BYTES:
        raise ValueError("invalid file")
    with path.open("rb") as stream:
        raw = stream.read(MAX_BYTES + 1)
    if len(raw) > MAX_BYTES:
        raise ValueError("oversize file")
    return json.loads(
        raw.decode("utf-8"),
        object_pairs_hook=unique_object,
        parse_int=Decimal,
        parse_float=Decimal,
        parse_constant=reject_constant,
    )


def grade(prediction, marks):
    report = {"reward": 0, "questions": {k: {"pass": False} for k in marks}}
    try:
        answer = load_prediction(prediction)
    except (OSError, ValueError, InvalidOperation, RecursionError):
        report["error"] = "missing or invalid answer file"
        return report
    if not isinstance(answer, dict) or answer.keys() != marks.keys():
        report["error"] = "expected exactly q1_m, q2_m and q3_m"
        return report
    for key, target in marks.items():
        entry = report["questions"][key]
        value = answer[key]
        if not isinstance(value, Decimal) or not value.is_finite() or value < 0:
            entry["error"] = "expected a finite nonnegative number"
            continue
        # Compare directly with exact endpoints. Rounding the difference first
        # can incorrectly accept a value just beyond the boundary.
        entry["pass"] = target - TOLERANCE <= value <= target + TOLERANCE
        with localcontext() as ctx:
            ctx.prec = MAX_BYTES + 8
            ctx.traps[Overflow] = False
            error = abs(value - target)
        if error.is_finite():
            entry["absolute_error_m"] = str(error)
        else:
            entry["error"] = "distance exceeds diagnostic range"
    report["reward"] = int(all(q["pass"] for q in report["questions"].values()))
    return report


def main():
    parser = argparse.ArgumentParser()
    for arg in ("gt", "pred", "report", "reward"):
        parser.add_argument("--" + arg, type=Path, required=True)
    args = parser.parse_args()
    marks = json.loads(
        args.gt.read_text(encoding="utf-8"), parse_float=Decimal, parse_int=Decimal
    )
    report = grade(args.pred, marks)
    args.report.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    args.reward.write_text(str(report["reward"]) + "\n", encoding="ascii")


if __name__ == "__main__":
    main()
