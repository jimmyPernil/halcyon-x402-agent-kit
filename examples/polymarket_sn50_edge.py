"""Drop-In Polymarket & Kalshi Probability Edge Client via Halcyon x402 v2.

Consumes Halcyon's CRPS-calibrated SN50 1,000-path binary price-threshold probabilities
compared live against Polymarket Gamma and Kalshi v2 market odds ($0.08 USDC via x402).
"""
from __future__ import annotations

import json
from typing import Any, Callable

from hyperliquid_l2_guard import DEFAULT_BASE_URL, call_x402_endpoint


def fetch_predmarket_edges(
    signer: Callable[[dict[str, Any]], str],
    min_net_edge: float = 0.06,
    base_url: str = DEFAULT_BASE_URL,
) -> list[dict[str, Any]]:
    doc = call_x402_endpoint(f"{base_url.rstrip('/')}/v1/signals/predmarket-alpha", signer=signer)
    opps = doc.get("opportunities") or []
    return [o for o in opps if float(o.get("net_edge_after_fee") or 0.0) >= min_net_edge and o.get("actionable")]


if __name__ == "__main__":
    preview = call_x402_endpoint(f"{DEFAULT_BASE_URL}/v1/signals/predmarket-alpha")
    print(json.dumps(preview, indent=2))
