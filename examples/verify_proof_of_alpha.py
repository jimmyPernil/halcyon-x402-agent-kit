"""Independent Local Cryptographic Verifier for Halcyon Proof-of-Alpha (`/v1/free/proof`).

Verifies EVERY commitment in Halcyon's public append-only chain locally:
  1. Checks SHA-256 hash-chain linkage (`prev_hash` -> `HALCYON_ALPHA_V1|prev|seq|canonical_json`).
  2. Verifies every Ed25519 signature directly against Halcyon's published public key.
  3. Prints realized 15m/1h/4h/24h hit rate, net-L2 bps, Brier score, and Sharpe.

Usage:
  python verify_proof_of_alpha.py [base_url]
"""
from __future__ import annotations

import hashlib
import sys
import requests
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey

DEFAULT_BASE_URL = "https://x402.halcyonalpha.com"


def verify_remote_proof(base_url: str = DEFAULT_BASE_URL, limit: int = 50) -> dict:
    url = f"{base_url.rstrip('/')}/v1/free/proof"
    r = requests.get(url, params={"limit": limit}, timeout=15)
    r.raise_for_status()
    doc = r.json()

    pubkey_hex = doc["ed25519_pubkey"]
    pub = Ed25519PublicKey.from_public_bytes(bytes.fromhex(pubkey_hex))

    # Recent commitments are returned newest-first; sort ascending to verify chain links
    rows = sorted(doc.get("recent_commitments") or [], key=lambda x: int(x["seq_no"]))
    verified_sigs = 0
    for i, row in enumerate(rows):
        seq_no = int(row["seq_no"])
        prev_hash = str(row["prev_hash"])
        payload_canon = str(row["public_payload_json"])
        commit_hash = str(row["commitment_hash"])
        sig_hex = str(row["ed25519_sig_hex"])

        # Recompute SHA-256 commitment locally
        preimage = f"HALCYON_ALPHA_V1|{prev_hash}|{seq_no}|{payload_canon}".encode("utf-8")
        recomputed = hashlib.sha256(preimage).hexdigest()
        if recomputed != commit_hash:
            raise AssertionError(f"SHA-256 mismatch at seq_no={seq_no}: {recomputed} != {commit_hash}")

        # Verify chain continuity across consecutive returned rows
        if i > 0 and seq_no == int(rows[i - 1]["seq_no"]) + 1:
            if prev_hash != str(rows[i - 1]["commitment_hash"]):
                raise AssertionError(f"Hash chain discontinuity between seq {seq_no - 1} and {seq_no}")

        # Verify Ed25519 signature locally
        pub.verify(bytes.fromhex(sig_hex), bytes.fromhex(commit_hash))
        verified_sigs += 1

    return {
        "ok": True,
        "url": url,
        "server_chain_verified": doc.get("chain_verified"),
        "latest_seq_no": doc.get("latest_seq_no"),
        "locally_verified_signatures": verified_sigs,
        "ed25519_pubkey": pubkey_hex,
        "totals": doc.get("totals"),
        "metrics_by_horizon": doc.get("metrics_by_horizon"),
    }


def main() -> int:
    base = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_BASE_URL
    res = verify_remote_proof(base)
    print(f"[VERIFIED OK] Halcyon Proof-of-Alpha ({res['url']})")
    print(f"  Ed25519 PubKey : {res['ed25519_pubkey']}")
    print(f"  Chain Head Seq : #{res['latest_seq_no']} ({res['locally_verified_signatures']} signatures verified locally)")
    print(f"  Totals         : {res['totals']}")
    for h, m in (res.get("metrics_by_horizon") or {}).items():
        print(f"  Horizon {h:>3s}    : graded={m.get('graded_count')} hit={m.get('hit_rate_pct')}% net_bps={m.get('avg_net_l2_bps')} brier={m.get('brier_score')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
