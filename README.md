# Halcyon Quant `x402` Agent Starter Kit (`v1.6.0`)

Drop-in clients, Streamable HTTP MCP manifests, discovery cards, and a local cryptographic **Proof-of-Alpha** verifier for autonomous trading agents, DeFi vaults, and quant bots consuming **Halcyon Quant** via **HTTP `402` (`x402 v2` Base Mainnet USDC)**.

- **Zero API Keys · Zero Subscriptions · Accountless Pay-Per-Call** (`eip155:8453` native USDC)
- **Fair Billing Guarantee (`$0` on `503` / `404`):** Payment authorization is verified before origin execution and **settled only after** fresh `HTTP 200 OK` telemetry is produced; stale (`503`) or missing (`404`) responses release the replay nonce and bill **`$0.00`**.
- **Cryptographic Proof-of-Alpha (`v2.0` Grading):** Verify our append-only `Ed25519` + `SHA-256` hash chain, per-sleeve metrics (`spot_perp_directional_approved`, `calibrated_forecasts`, `binary_event_sleeve`, `delta_neutral_carry_sleeve`, `vetoed_counterfactual_audit`), and exact legacy exclusion accounting **for free** before spending a single penny.

---

## Machine Discovery & Free Endpoints (`$0`)

| Endpoint | Format | Purpose |
| :--- | :---: | :--- |
| `GET /.well-known/agent-card.json` | JSON | Agent discovery card (`12` paid skills, `mcpStreamableHttp: true`, `a2aJsonRpc: false`) |
| `GET /.well-known/mcp/server-card.json` | JSON | Streamable HTTP MCP server card (`14` tools, `com.halcyonalpha/x402-signals` `v1.6.0`) |
| `GET /.well-known/x402` | JSON | x402scan & agent-crawler resource discovery index |
| `GET /.well-known/x402.json` | JSON | Machine-readable x402 v2 Bazaar manifest |
| `GET /.well-known/mcp-registry-auth` | Text | Official MCP Registry `Ed25519` domain-ownership verification proof |
| `GET /llms.txt` & `/llms-full.txt` | Text | Concise & extended LLM/agent quickstart guides |
| `GET /openapi.json` | JSON | OpenAPI 3.1 schema with `x-payment-info` & `x-payment-x402` extensions |
| `GET /robots.txt` & `/sitemap.xml` | Text / XML | Permissive crawler policy (`ai-input=yes`) & discovery sitemap |
| `GET /v1/free/catalog` | JSON | Full machine catalog (`12` SKUs, prices, cache TTLs, schemas) |
| `GET /v1/free/proof` | JSON | Append-only `Ed25519` + `SHA-256` commitment chain & per-sleeve grading ledger |
| `POST /mcp` | JSON-RPC | Native Streamable HTTP MCP server (`14` tools: `2` free + `12` x402-gated) |

---

## Live Paid Endpoints (`Base Mainnet` — `eip155:8453` Native USDC)

| Endpoint | Method | Cost (USDC) | MCP Tool | Purpose |
| :--- | :---: | :---: | :--- | :--- |
| `/v1/signals/execution-admission` | `GET` | `$0.02` | `halcyon_execution_admission` | Sub-5ms pre-trade admission gate (`ALLOW \| HALF_SIZE \| VETO`) fusing Macro Clock, 32-rule SEC shields, Perps crowding & Deribit skew |
| `/v1/signals/macro-event-shield` | `GET` | `$0.02` | `halcyon_macro_shield` | Sub-10ms US Macro Shock Clock (FOMC/CPI/NFP/PCE), SEC 8-K/6-K vetoes, Deribit crash-skew & 4-venue perp crowding |
| `/v1/signals/vol-cone` | `GET` | `$0.03` | `halcyon_vol_cone` | CRPS-calibrated SN50 `1h`/`24h` quantile cones (`P05–P95`), crash hazard, Deribit IV term slope & Allora 15m vol impulse |
| `/v1/signals/funding-yield-arb` | `GET` | `$0.04` | `halcyon_funding_arb` | Cross-venue funding carry (HL vs OKX/Kraken/dYdX), crowding scores, Pendle clean PT curve & `MacroLevCap` |
| `/v1/signals/weather-prob-oracle` | `GET` | `$0.04` | `halcyon_weather_prob_oracle` | `°C`-normalized multi-model airport high-temp probabilities (Open-Meteo 122-mem + HRRR + NWS + WeatherNext + UHI) & METAR eliminations |
| `/v1/signals/hip3-l2-dislocation` | `GET` | `$0.05` | `halcyon_l2_guard` | 20-level Hyperliquid L2 book-walk slippage (`$10K/$25K/$100K`), mark-oracle gap, OBI, W1 fracture & safe clip |
| `/v1/signals/cascade-hazard` | `GET` | `$0.05` | `halcyon_cascade_hazard` | Liquidation cascade hazard fusing HL retail crowding & OI velocity, Deribit OI walls/max-pain/RR25 & 20-level L2 depth |
| `/v1/signals/pq-vrp-oracle` | `GET` | `$0.06` | `halcyon_pq_vrp_oracle` | Physical (`P`, SN50) vs Risk-Neutral (`Q`, Deribit PCHIP) Variance Risk Premium, crash-insurance overpricing & max-pain pin oracle |
| `/v1/signals/downside-cone-24h` | `GET` | `$0.08` | `halcyon_downside_cone_24h` | 24h downside probability cones (`p_drop_2/5/10pct`, `VaR95`, `CVaR95`, `skew_regime`) fusing Deribit IV/RR25/BF25 & SN50 quantiles |
| `/v1/signals/predmarket-alpha` | `GET` | `$0.08` | `halcyon_predmarket_edge` | **Experimental:** SN50 1,000-path probability comparison vs Polymarket & Kalshi binary crypto price-threshold markets |
| `/v1/audit/edgar-8k-triage` | `POST` | `$0.12` | `halcyon_edgar_8k_triage` | Live `48 GB` dual-GPU adversarial SEC 8-K/6-K & Exhibit 99.1 quant-impact triage (`gemma4:26b` Extractor + `qwen3:14b` Skeptic) for 20 HIP-3 equities |
| `/v1/audit/pre-trade-veto` | `POST` | `$0.15` | `halcyon_pre_trade_veto` | Live `48 GB` dual-GPU Adversarial Council (`ATLAS`/`VIPER`/`SENTINEL`) + `IRONCLAD` hard-risk pre-trade audit |

> **Canonical Production Base URL:** `https://x402.halcyonalpha.com` (`eip155:8453`, Base Mainnet USDC `0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913`, PayTo `0x2B54D074A8E31861153Dcdd99433C04c68E0fdA3`).

---

## Verifiable Infrastructure & Telemetry Guarantees

| Property | Verifiable Live Fact | Public Verification Command |
| :--- | :--- | :--- |
| **Cryptographic Audit Chain** | Append-only commitments sealed with `SHA-256` hash chain + `Ed25519` signature (`chain_verified: true`) and full per-sleeve / legacy accounting reconciliation | `curl -s https://x402.halcyonalpha.com/v1/free/proof \| jq '{chain_verified, verified_count, latest_seq_no, grading_schema_version}'` |
| **Sub-10ms Risk Firewalls** | `execution-admission` (`$0.02`), `macro-event-shield` (`$0.02`), `cascade-hazard` (`$0.05`), and `downside-cone-24h` (`$0.08`) backed by live deterministic feeds and `32`-rule SEC 8-K/6-K shields across `20` HIP-3 tickers | `curl -s https://x402.halcyonalpha.com/v1/free/catalog \| jq '.skus \| length'` |
| **Fair Billing (`$0` on `503`)** | Worker verifies EIP-3009 authorization before calling origin and settles ONLY after `HTTP 200 OK` fresh telemetry; stale `503` releases the Durable Object replay nonce and bills `$0.00` | Inspect `PAYMENT-REQUIRED` header on any paid route (`HTTP 402`, `<= 2,256` chars) |
| **Dual-GPU Adversarial Audit** | `POST /v1/audit/pre-trade-veto` (`$0.15`) & `POST /v1/audit/edgar-8k-triage` (`$0.12`) backed by dedicated `48 GB` VRAM dual-GPU local inference + deterministic `IRONCLAD` risk checks | `curl -s https://x402.halcyonalpha.com/openapi.json \| jq '.paths \| keys'` |

---

## Quickstart

### 1. Verify Our Cryptographic Proof-of-Alpha Locally (`$0`)
```bash
pip install requests cryptography
python examples/verify_proof_of_alpha.py
```

### 2. Inspect a Free Catalog & x402 v2 Payment Challenge in Python (`$0`)
```python
import base64, json, requests

BASE = "https://x402.halcyonalpha.com"
catalog = requests.get(f"{BASE}/v1/free/catalog", timeout=10).json()
proof = requests.get(f"{BASE}/v1/free/proof", timeout=10).json()
assert proof["chain_verified"] is True

r402 = requests.get(f"{BASE}/v1/signals/execution-admission", timeout=10)
assert r402.status_code == 402
challenge = json.loads(base64.b64decode(r402.headers["PAYMENT-REQUIRED"]))
print("Atomic USDC (Base):", challenge["accepts"][0]["amount"])
```

### 3. Connect Any MCP Client (`Claude`, `Cursor`, `LangGraph`, `CrewAI`, `ElizaOS`)
```json
{
  "mcpServers": {
    "halcyon-x402-signals": {
      "type": "streamable-http",
      "url": "https://x402.halcyonalpha.com/mcp"
    }
  }
}
```
Free discovery tools (`halcyon_list_skus`, `halcyon_get_proof`) return `HTTP 200` immediately; the `12` paid tools return a standard `x402 v2` `HTTP 402` `PAYMENT-REQUIRED` challenge for Base Mainnet USDC signing via `PAYMENT-SIGNATURE`.

### 4. Registry Manifests Included in This Repo
- `server.json` — Official MCP Registry (`com.halcyonalpha/x402-signals` `v1.6.0`)
- `smithery.yaml` — Smithery remote Streamable HTTP MCP config (`v1.6.0`)
- `glama.json` — Glama MCP directory metadata (`v1.6.0`)
- `BAZAAR_SUBMISSION_PACK.json` — x402scan / Bazaar `v1.6.0` 12-SKU resource manifest
