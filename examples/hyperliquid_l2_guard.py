"""Drop-In Hyperliquid Pre-Trade L2 Slippage & Tail-Crash Guard via Halcyon x402 v2.

Costs $0.05 USDC (hip3-l2-dislocation) / $0.03 USDC (vol-cone) on Base via x402 v2.
Pass your own EIP-3009 signer callback (`sign_x402_payment(requirements) -> base64 PAYMENT-SIGNATURE`).
"""
from __future__ import annotations

import base64
import json
from typing import Any, Callable

import requests

DEFAULT_BASE_URL = "https://x402.halcyonalpha.com"


def call_x402_endpoint(
    url: str,
    *,
    method: str = "GET",
    json_body: dict[str, Any] | None = None,
    signer: Callable[[dict[str, Any]], str] | None = None,
    timeout: float = 20.0,
) -> dict[str, Any]:
    """Standard x402 v2 client flow: request -> 402 PAYMENT-REQUIRED -> sign -> retry."""
    r1 = requests.request(method, url, json=json_body, timeout=timeout)
    if r1.status_code == 200:
        return r1.json()
    if r1.status_code != 402:
        r1.raise_for_status()

    hdr = r1.headers.get("PAYMENT-REQUIRED")
    if not hdr:
        raise RuntimeError("402 response missing PAYMENT-REQUIRED header")
    challenge = json.loads(base64.b64decode(hdr).decode("utf-8"))

    if signer is None:
        return {"status": 402, "payment_required": challenge}

    payment_sig = signer(challenge)
    r2 = requests.request(
        method,
        url,
        json=json_body,
        headers={"PAYMENT-SIGNATURE": payment_sig},
        timeout=timeout,
    )
    r2.raise_for_status()
    return r2.json()


def check_hyperliquid_clip_safety(
    asset: str,
    clip_usd: float,
    signer: Callable[[dict[str, Any]], str],
    base_url: str = DEFAULT_BASE_URL,
) -> dict[str, Any]:
    """Pre-trade safety check before routing an order on Hyperliquid."""
    l2 = call_x402_endpoint(f"{base_url.rstrip('/')}/v1/signals/hip3-l2-dislocation", signer=signer)
    data = l2.get("data") or {}
    row = next((s for s in (data.get("symbols") or []) if s.get("symbol") == asset.upper()), None)
    if not row:
        return {"safe": False, "reason": f"Asset {asset} not present in live L2 feed"}
    safe_clip = float(row.get("max_safe_clip_usd") or 0.0)
    w1_fracture = bool(data.get("w1_fracture_alert", False))
    safe = (not w1_fracture) and (clip_usd <= safe_clip)
    return {
        "safe": safe,
        "asset": asset.upper(),
        "requested_clip_usd": clip_usd,
        "max_safe_clip_usd": safe_clip,
        "slip_10k_buy_bps": row.get("slip_10k_buy_bps"),
        "slip_10k_sell_bps": row.get("slip_10k_sell_bps"),
        "w1_fracture_alert": w1_fracture,
        "weekday_fade_banned": data.get("weekday_fade_banned"),
    }


if __name__ == "__main__":
    # Dry preview without a funded signer: prints exact x402 v2 payment challenge
    preview = call_x402_endpoint(f"{DEFAULT_BASE_URL}/v1/signals/hip3-l2-dislocation")
    print(json.dumps(preview, indent=2))
