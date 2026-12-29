"""Checks every file in mechanics/ and writes mechanics.json. Needs: pip install pyyaml"""
import json
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
NEED = ("title", "category", "version", "edition", "setup", "result", "tries", "tested_by")
CATEGORIES = {"farms", "survival", "defence", "redstone", "mobs", "combat", "building"}
bad, out = [], []
for f in sorted((ROOT / "mechanics").iterdir()):
    if f.suffix != ".yml":
        bad.append(f"{f.name}: the file name must end with .yml")
        continue
    try:
        m = yaml.safe_load(f.read_text(encoding="utf-8"))
    except yaml.YAMLError as e:
        bad.append(f"{f.name}: cannot read it. Is there a missing quote? {e}")
        continue
    if not isinstance(m, dict):
        bad.append(f"{f.name}: the file is empty")
        continue
    bad += [f"{f.name}: '{k}' is missing" for k in NEED if m.get(k) in (None, "")]
    if m.get("category") not in CATEGORIES:
        bad.append(f"{f.name}: category must be one of {', '.join(sorted(CATEGORIES))}")
    if m.get("edition") not in ("java", "bedrock"):
        bad.append(f"{f.name}: edition must be java or bedrock")
    if not (m.get("tries") == "unknown" or isinstance(m.get("tries"), int) and m["tries"] > 0):
        bad.append(f"{f.name}: tries must be a number")
    if m.get("tested_by") == "your-github-name":
        bad.append(f"{f.name}: write your own name in tested_by")
    out.append({"id": f.stem, **m})
if bad:
    print("Please fix:")
    print("\n".join("- " + b for b in bad))
    sys.exit(1)
(ROOT / "mechanics.json").write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
print(f"{len(out)} mechanics, all good.")
