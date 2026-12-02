"""Validate generated synthetic network configuration without exposing keys."""
import hashlib
import json
from pathlib import Path

root = Path(__file__).resolve().parent / ".runtime" / "nodes"
digests, nodes, addresses = set(), set(), set()
for i in range(4):
    conf = root / f"node{i}" / "config"
    raw = (conf / "genesis.json").read_bytes()
    digests.add(hashlib.sha256(raw).hexdigest())
    doc = json.loads(raw)
    validators = doc["validators"]
    assert len(validators) == 4, "Expected four validators"
    assert all(int(v["power"]) == 1 for v in validators), "Non-equal voting power"
    ids = {v["address"] for v in validators}
    assert len(ids) == 4
    validator = json.loads((conf / "priv_validator_key.json").read_text())
    assert validator["address"] in ids
    addresses.add(validator["address"])
    key = json.loads((conf / "node_key.json").read_text())["priv_key"]["value"]
    nodes.add(hashlib.sha256(key.encode()).hexdigest())
assert len(digests) == 1, "Genesis files differ"
assert len(addresses) == 4 and len(nodes) == 4, "Duplicate keys"
print("PASS: four unique validators, four distinct P2P keys, identical genesis, equal power")
