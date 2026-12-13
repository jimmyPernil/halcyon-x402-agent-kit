# Halcyon Quant `x402` Agent Starter Kit

Drop-in clients, MCP definitions, and a local cryptographic **Proof-of-Alpha** verifier for autonomous trading agents, DeFi vaults, and quant bots consuming **Halcyon Quant** via **HTTP `402` (`x402 v2` USDC on Base Mainnet)**.

- **Zero API Keys · Zero Subscriptions · Accountless Pay-Per-Call**
- **Fair Billing Guarantee:** If upstream exchange L2 books or GPU council nodes are stale (`503`), your payment is **never settled** (`$0` charged).
- **Cryptographic Proof-of-Alpha:** Verify our append-only `Ed25519` + `SHA-256` hash chain and realized `1h / 24h` Brier & net-of-L2 markouts **for free** before spending a single penny.

---

## Live Endpoints (`Base Mainnet` — `eip155:8453` Native USDC)

| Endpoint | Cost (USDC) | Purpose |
| :--- | :---: | :--- |
| `GET /.well-known/x402` | `$0` | x402scan & agent-crawler resource discovery index |
| `GET /.well-known/x402.json` | `$0` | Machine-readable x402 v2 Bazaar manifest |
| `GET /llms.txt` | `$0` | LLM / agent crawler directory |
| `GET /openapi.json` | `$0` | OpenAPI 3.1 schema with `x-payment-info` & `x-payment-x402` extensions |
| `GET /v1/free/proof` | `$0` | Ed25519 + SHA-256 Proof-of-Alpha & markout scorecard |
| `POST /mcp` | `$0` / Paid | Native Streamable HTTP MCP server (`com.halcyonalpha/x402-signals`, `7` tools) |
| `GET /v1/signals/vol-cone` | `$0.03` | CRPS-calibrated SN50 `1h`/`24h` quantile cones, crash hazard & Deribit IV |
| `GET /v1/signals/hip3-l2-dislocation` | `$0.05` | 20-level Hyperliquid L2 book-walk slippage (`$10K/$25K/$100K`) & safe clip |
| `GET /v1/signals/funding-yield-arb` | `$0.04` | Cross-venue funding carry, crowding score, Pendle clean PT curve & `MacroLevCap` |
| `GET /v1/signals/predmarket-alpha` | `$0.08` | SN50 calibrated probabilities vs Polymarket & Kalshi binary strikes |
| `POST /v1/audit/pre-trade-veto` | `$0.15` | Live `48 GB` dual-GPU Adversarial Council (`ATLAS`/`VIPER`/`SENTINEL`) + `IRONCLAD` pre-trade veto |

> **Production Base URL:** `https://x402.halcyonalpha.com` (`eip155:8453`, Base Mainnet USDC `0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913`).

---

## Quickstart

### 1. Verify Our Cryptographic Proof-of-Alpha Locally (`$0`, Zero Trust Needed)
```bash
pip install requests cryptography
python examples/verify_proof_of_alpha.py
```

### 2. Plug Into Hyperliquid or Polymarket Bots
- Hyperliquid pre-trade L2 + crash guard: `examples/hyperliquid_l2_guard.py`
- Polymarket / Kalshi probability edge scanner: `examples/polymarket_sn50_edge.py`
- TypeScript / ElizaOS / Coinbase AgentKit GPU Pre-Trade Veto tool: `examples/pretrade_veto_agent.ts`

### 3. Connect Any MCP Agent (Claude, Cursor, LangGraph, CrewAI, ElizaOS)
Point your MCP client at:
```text
POST https://x402.halcyonalpha.com/mcp
```
Free discovery tools (`halcyon_list_skus`, `halcyon_get_proof`) work immediately; paid tools return a standard `x402 v2` `PAYMENT-REQUIRED` challenge for automatic Base Mainnet USDC signing.
