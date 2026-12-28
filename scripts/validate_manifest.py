import json
from pathlib import Path

m = json.loads(Path("manifest/style_manifest.json").read_text())
text = "".join(m["segments"])
missing = [s for s in m["required_strings"] if s not in text]

if missing:
    raise SystemExit(f"QA_FAIL: missing required brand strings -> {missing}")
print(f"QA_PASS: {m['style_handle']} ({m['collection_id']}) verified.")
