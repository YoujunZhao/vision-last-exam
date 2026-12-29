from pathlib import Path
from PIL import Image
import json
import sys
import hashlib

source, root = map(Path, sys.argv[1:3])
key = json.loads((root / "authoring/manifest.json").read_text())
gt = {}
for name, entry in key.items():
    path = source / entry["file"]
    assert hashlib.sha256(path.read_bytes()).hexdigest() == entry["sha256"]
    raw = Image.open(path).convert("RGB")
    clean = Image.frombytes("RGB", raw.size, raw.tobytes())
    clean.save(root / "environment/assets" / name, quality=97, subsampling=0)


def source_id(name):
    return key[name]["file"].rsplit("_", 1)[0]


for block in ["I", "II", "III"]:
    lookup = {}
    for group in "ABCD":
        pid = source_id(f"{block}_{group}1.jpg")
        assert all(source_id(f"{block}_{group}{i}.jpg") == pid for i in (2, 3))
        lookup[pid] = group
    assert len(lookup) == 4
    gt[block] = "".join(lookup[source_id(f"{block}_X{i:02}.jpg")] for i in range(1, 13))
    assert all(gt[block].count(k) == 3 for k in "ABCD")
(root / "tests/gt.json").write_text(json.dumps(gt, indent=2) + "\n")
