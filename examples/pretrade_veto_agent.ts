/**
 * Halcyon x402 Pre-Trade Veto ("Skeptic-as-a-Service") Client for TypeScript / ElizaOS / AgentKit.
 *
 * Sends any proposed trade to Halcyon's 48 GB Dual-GPU Adversarial Council (ATLAS / VIPER / SENTINEL)
 * + IRONCLAD hard risk governor ($0.15 USDC via x402 v2).
 * Fair-Billing Guarantee: returns HTTP 503 ($0 billed) if GPU or live L2 is unavailable.
 */

export const HALCYON_X402_BASE_URL =
  "https://x402.halcyonalpha.com";

export interface PreTradeVetoProposal {
  asset: string;
  venue?: "hyperliquid" | "polymarket" | "kalshi" | "okx" | "kraken" | "dydx";
  direction: "LONG" | "SHORT" | "BUY_YES" | "BUY_NO";
  strategy_type?:
    | "DIRECTIONAL_PERP"
    | "MEAN_REVERSION"
    | "WEEKEND_REOPEN"
    | "FUNDING_CARRY"
    | "BINARY_EVENT"
    | "L2_DISLOCATION";
  notional_usd: number;
  leverage?: number;
  horizon_sec?: number;
  stop_distance_bps?: number;
  max_acceptable_slip_bps?: number;
}

export interface PreTradeVetoResult {
  ok: boolean;
  verdict: "APPROVE" | "SHRINK_50" | "VETO";
  council_mode: string;
  total_latency_ms: number;
  max_safe_clip_usd: number;
  recommended_leverage_cap: number;
  l2_slippage_bps: number;
  tail_crash_hazard: number;
  failure_modes: string[];
  hard_blocks: string[];
}

export type X402Signer = (paymentRequiredChallenge: unknown) => Promise<string>;

export async function requestHalcyonPreTradeVeto(
  proposal: PreTradeVetoProposal,
  signX402Payment: X402Signer,
  baseUrl: string = HALCYON_X402_BASE_URL
): Promise<PreTradeVetoResult> {
  const endpoint = `${baseUrl.replace(/\/+$/, "")}/v1/audit/pre-trade-veto`;
  const r1 = await fetch(endpoint, {
    method: "POST",
    headers: { "content-type": "application/json" },
    body: JSON.stringify(proposal),
  });

  if (r1.status === 200) {
    return (await r1.json()) as PreTradeVetoResult;
  }
  if (r1.status !== 402) {
    throw new Error(`Unexpected HTTP ${r1.status}: ${await r1.text()}`);
  }

  const hdr = r1.headers.get("PAYMENT-REQUIRED");
  if (!hdr) {
    throw new Error("402 response missing PAYMENT-REQUIRED header");
  }
  const challenge = JSON.parse(atob(hdr));
  const paymentSignature = await signX402Payment(challenge);

  const r2 = await fetch(endpoint, {
    method: "POST",
    headers: {
      "content-type": "application/json",
      "PAYMENT-SIGNATURE": paymentSignature,
    },
    body: JSON.stringify(proposal),
  });
  if (!r2.ok) {
    throw new Error(`Halcyon veto failed (${r2.status}): ${await r2.text()}`);
  }
  return (await r2.json()) as PreTradeVetoResult;
}
