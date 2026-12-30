"""Audit the complete selection table against the local MEVIEW release."""
import hashlib
import json
from pathlib import Path
import sys
import zipfile

import openpyxl

root = Path(__file__).resolve().parents[1]
archive, workbook = map(Path, sys.argv[1:])
assert hashlib.sha256(archive.read_bytes()).hexdigest() == (
    "83710110d7cacfac8a4a43cf79321dc46f2d33daa1076c821e8999d1c5fd298a"
)
assert hashlib.sha256(workbook.read_bytes()).hexdigest() == (
    "720d96686a753f3ea89bb328838d558a801f574e51a99af0e935e33044ec0f1d"
)
with zipfile.ZipFile(archive) as z:
    names = {Path(p).stem for p in z.namelist() if p.endswith(".mp4")}
sheets = openpyxl.load_workbook(workbook, data_only=True).worksheets
first, second = [list(sheet.values)[2:] for sheet in sheets[:2]]
table = {}
for line in (root / "authoring/SELECTION.md").read_text().splitlines():
    if line.startswith("| sub"):
        name, code, label, _ = [v.strip() for v in line.strip("|").split("|")]
        table[name] = (code, label)
assert len(names) == 40 and len(first) == len(table) == 20
records = {}
for row in first:
    name = f"sub{row[0]:02}-{row[1]}"
    assert name in names and table[name][1] == row[19]
    records[name] = row
assert records.keys() == table.keys()
print("Outside first sheet:", sorted(names - records.keys()))
gt = json.loads((root / "tests/gt.json").read_text())
for clip, name in zip("ABC", ["sub14-1", "sub05-2", "sub02-1"]):
    row = records[name]
    assert row[19] == gt[clip]
    assert any(r[:2] == row[:2] and r[5:7] == row[13:15] and r[13] == row[19]
               for r in second)
    code = table[name][0]
    peers = [r[19] for k, r in records.items()
             if r[0] != row[0] and table[k][0] == code]
    print(clip, name, row[13:15], gt[clip], code, "other-subject events", peers)
