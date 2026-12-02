"""Synthetic-only integration checks; run from an initialized, active lab.
Stops/restarts only the four named local test containers; never removes data.
Checks indexed results/convergence, not independent cryptographic proof verification.
"""
import base64
import hashlib
import itertools
import json
import os
import subprocess
import time
import urllib.request
import uuid
from pathlib import Path

os.chdir(Path(__file__).resolve().parent)
NODES = tuple(range(4))

def rpc(node, method, params=None):
    body = json.dumps({"jsonrpc":"2.0","id":1,"method":method,"params":params or {}}).encode()
    request = urllib.request.Request(f"http://127.0.0.1:{27657+node}", data=body,
                                     headers={"Content-Type":"application/json"})
    with urllib.request.urlopen(request, timeout=6) as response:
        data = json.load(response)
    if data.get("error"):
        raise RuntimeError(str(data["error"]))
    return data["result"]

def wait(label, check, seconds=120):
    deadline = time.monotonic() + seconds
    last_error = None
    while time.monotonic() < deadline:
        try:
            value = check()
            if value:
                print("PASS:", label, flush=True)
                return value
        except (OSError, RuntimeError, KeyError, ValueError) as exc:
            last_error = repr(exc)
        time.sleep(1)
    raise AssertionError(f"Timed out: {label}; last RPC error: {last_error}")

def status(i):
    return rpc(i, "status")["sync_info"]

def height(i):
    return int(status(i)["latest_block_height"])

def healthy(ids):
    return all(not status(i)["catching_up"] and height(i) > 0 for i in ids)

def same_block(ids):
    h = min(height(i) for i in ids)
    if h <= 0:
        return False
    blocks = [rpc(i, "block", {"height":str(h)}) for i in ids]
    hashes = {b["block_id"]["hash"] for b in blocks}
    apphashes = {b["block"]["header"]["app_hash"] for b in blocks}
    return len(hashes) == len(apphashes) == 1

def compose(*args):
    subprocess.run(["docker","compose",*args], check=True)

def toggle(action, ids):
    compose(action, *(f"node{i}" for i in ids))

def submit(i):
    tx = ("nextledger-synthetic-" + uuid.uuid4().hex + "=fixture").encode()
    digest = hashlib.sha256(tx).hexdigest().upper()
    r = rpc(i,"broadcast_tx_sync",{"tx":base64.b64encode(tx).decode()})
    assert int(r.get("code",0)) == 0 and r["hash"].upper() == digest
    return digest

def final(ids, digest):
    results = [rpc(i,"tx",{"hash":base64.b64encode(bytes.fromhex(digest)).decode(),"prove":True}) for i in ids]
    return (all(int(r["tx_result"].get("code",0)) == 0 and r["hash"].upper() == digest
                for r in results) and len({r["height"] for r in results}) == 1)

def test():
    wait("all validators synchronized", lambda: healthy(NODES))
    wait("same committed block and app hash", lambda: same_block(NODES))
    first = submit(0)
    wait("fixture committed and indexed at all four", lambda: final(NODES,first))
    for stopped in NODES:
        alive = tuple(i for i in NODES if i != stopped)
        print(f"Isolating node{stopped}", flush=True)
        toggle("stop",(stopped,))
        digest = None
        try:
            digest = submit(alive[0])
            wait("three of four commit fixture", lambda: final(alive,digest))
            wait("three agree", lambda: same_block(alive))
        finally:
            toggle("start",(stopped,))
        wait("returned node catches up", lambda: healthy(NODES) and final(NODES,digest) and same_block(NODES))
    for pair in itertools.combinations(NODES,2):
        alive = tuple(i for i in NODES if i not in pair)
        print("Isolating pair", pair, flush=True)
        toggle("stop",pair)
        try:
            time.sleep(6)  # allow already-signed blocks to settle
            before = [height(i) for i in alive]
            wait("old receipt remains readable", lambda: final(alive,first))
            digest = submit(alive[0])
            time.sleep(8)
            assert [height(i) for i in alive] == before, "New block finalized without quorum"
            try:
                for i in alive:
                    try:
                        rpc(i,"tx",{"hash":base64.b64encode(bytes.fromhex(digest)).decode(),"prove":True})
                    except RuntimeError as exc:
                        assert "not found" in str(exc).lower(), str(exc)
                    else:
                        raise AssertionError("Unexpected committed fixture")
            except AssertionError:
                raise
            print("PASS: two online; no new final block", flush=True)
        finally:
            toggle("start",pair)
        wait("four restored and agree", lambda: healthy(NODES) and same_block(NODES))
        # Mempool is not durable; only this in-memory fixture is observed, not a durable API promise.
        wait("pending synthetic transaction commits after quorum", lambda: final(NODES,digest))
    print("PASS: four individual outages and six paired outages with recovery")

if __name__ == "__main__":
    try:
        test()
    finally:
        # Restore lab availability even if any assertion fails; no deletion.
        toggle("start",NODES)
