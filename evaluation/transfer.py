"""Check the exact tyre ensemble consumed by the suspension study."""
from hashlib import sha256
import json
from pathlib import Path

root = Path(__file__).resolve().parents[2]
source = (root / "tyre-mechanics/studies/ME-01/result.json").read_bytes()
expected = json.loads(source)["exchange"]
expected["source_result_sha256"] = sha256(source).hexdigest()
actual = json.loads((root / "suspension-dynamics/studies/ME-02/ME-01.json").read_bytes())
if expected != actual:
    raise ValueError("tyre ensemble, provenance or units changed")
print("Confirmed", len(actual["models"]), "tyre laws")
