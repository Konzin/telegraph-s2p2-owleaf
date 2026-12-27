#!/usr/bin/env python3
"""Upload eval-pool material / truth sources to Telegraph devnode, signed EIP-191.
Usage: upload.py INTENT file.jsonl [--dry-run]
Key: ../.contributor-key (mode 600, never printed)."""
import hashlib, json, os, secrets, sys, urllib.request
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "pylibs"))
from eth_account import Account
from eth_account.messages import encode_defunct

NODE = "https://devnode.telegraphprotocol.com"
CHAIN_ID = 11155111

def main():
    intent, path = sys.argv[1], sys.argv[2]
    dry = "--dry-run" in sys.argv
    body = open(path, "rb").read()
    rows = [json.loads(l) for l in body.decode().splitlines() if l.strip()]
    for r in rows:
        if r.get("label_kind") == "preference_pair":
            assert r["prompt"] and r["truth"] and r["chosen"] and r["rejected"]
            assert r["chosen"] != r["rejected"] and r["truth"] != r["rejected"]
    key = open(os.path.join(os.path.dirname(__file__), "..", ".contributor-key")).read().strip()
    acct = Account.from_key(key)
    nonce = secrets.token_hex(16)
    msg = (f"Telegraph eval-pool submission v1\nintent_id: {intent}\n"
           f"body_sha256: {hashlib.sha256(body).hexdigest()}\nnonce: {nonce}\nchain_id: {CHAIN_ID}")
    sig = acct.sign_message(encode_defunct(text=msg)).signature.hex()
    if not sig.startswith("0x"):
        sig = "0x" + sig
    print(f"intent={intent} rows={len(rows)} submitter={acct.address} bytes={len(body)}")
    if dry:
        print("dry-run ok"); return
    req = urllib.request.Request(
        f"{NODE}/api/evalpool/submissions?intent_id={intent}&submitter={acct.address}",
        data=body, method="POST",
        headers={"Content-Type": "application/x-ndjson",
                 "X-Evalpool-Signature": sig, "X-Evalpool-Nonce": nonce})
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            print(resp.status, resp.read().decode()[:3000])
    except urllib.error.HTTPError as e:
        print(e.code, e.read().decode()[:3000])

if __name__ == "__main__":
    main()
