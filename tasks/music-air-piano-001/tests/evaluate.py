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


def normalized(text):
    import unicodedata
    import re

    if type(text) is not str or len(text) > 220:
        raise ValueError("expected short identification")
    text = unicodedata.normalize("NFKD", text.casefold())
    text = "".join(c for c in text if not unicodedata.combining(c))
    text = text.replace("♯", "#").replace("№", "no")
    text = re.sub(r"c\s*#", "c sharp", text)
    text = re.sub(r"\bopus\b", "op", text)
    text = re.sub(r"\bnumber\b|#(?=\s*\d)", "no", text)
    text = re.sub(r"\bop\.?\s*28\s*[-/,.:]\s*4\b", "op 28 no 4", text)
    text = re.sub(r"\bbrown\b", "b", text)
    text = re.sub(r"\b(?:in|frederic|fryderyk|francois|franciszek|by)\b", "", text)
    return re.sub(r"[^a-z0-9]", "", text)


def matches(value, ref):
    from functools import lru_cache

    x = normalized(value)
    composer, work, key = [normalized(ref[k]) for k in ("composer", "work", "key")]
    ids = {normalized(t) for t in ref["ids"]}
    allowed = ids | {work, key, composer}

    @lru_cache(None)
    def parse(rest, used):
        if not rest:
            if composer not in used:
                return False
            if work == "prelude":
                return "op28no4" in used or (work in used and bool({key, "no4"} & used))
            # Two Chopin nocturnes share this key. Require a distinguishing label.
            return bool(
                {"b49", "kkiva16", "wn37", "lentocongranespressione"} & used
            ) or (
                work in used and ("no20" in used or (key in used and bool(ids & used)))
            )
        return any(
            rest.startswith(t) and parse(rest[len(t) :], used | {t})
            for t in allowed - used
        )

    return parse(x, frozenset())


def score(submitted, gt):
    if type(submitted) is not dict or set(submitted) != {"A", "B"}:
        raise ValueError("expected A and B")
    hits = {k: matches(submitted[k], v) for k, v in gt.items()}
    return {"reward": int(all(hits.values())), "correct": hits, "total": 2}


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
