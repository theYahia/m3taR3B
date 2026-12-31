---
name: flop-validator-ops
description: Deploy, qualify, and protect a FLOP Network (flop_testnet) bare-metal CPU Validator and DA-Worker (Substrate BABE + AlephBFT), covering non-Hetzner/OVH host diversity, qualify-rpc receipt verification, 5-minute Pre-Jail slashing guards (>300 blocks = 1% slash), and DA-provider outage monitoring (#4743).
version: 1.1.0
network: FLOP Network Testnet (flop_testnet)
tags: [flop, substrate, validator, da-worker, poui, watchdog]
---

# FLOP Network — Bare-Metal CPU Validator & DA-Worker Operations (`flop_testnet`)

## When to Use
- Onboarding a FLOP Network CPU Validator candidate (`flop.finance/apply/validator` + 1 ticket per team in `flop-labs/network`) — **no GPU is required for validators**.
- Passing strict host-policy & keyless sync qualification (`qualify-rpc.mjs` / `flop validator host-check`).
- Protecting an active validator against **FLOP's aggressive 5-minute liveness slash** (`>300` missed blocks at 1s/block = `1%` slash + jail; `>24h` = `5%` + ejection) and DA-provider blob stalls (`#4743`).

## Verified Hardware & Provider Policy (Dec 2026)
- **Bare-Metal Required (No shared VPS!):** Dedicated physical Linux `amd64` host:
  - **CPU:** `>=8 physical cores` (`>=3.4 GHz`; 8 HT vCPUs on 4 physical cores fail policy).
  - **RAM:** `>=32 GB RAM` (`64 GB ECC` strongly recommended).
  - **Storage:** `>=1.8 TB` local NVMe/SSD (`df -B1 >= 1.8e12`; network/block-attached volumes fail policy; `4 TB` NVMe recommended for top-30 model weights).
  - **Network:** Static IPv4, `1 Gbps unmetered`, **no public/archive RPC on the validator box**, strict NTP (`<50 ms` drift).
- **Provider Diversity Rule (Avoid Hetzner & OVH!):** Hetzner (`~13%`) and OVH (`~11%`) sit near the `<15%` additional-seat cap. Prefer **Worldstream NL, LeaseWeb, Cherry Servers, Vultr Bare Metal, or InterServer** for higher geographic/ASN scoring toward Top-1,000 mainnet seats.

## Step 1 — Preflight & Keyless Qualification (`OPERATOR-INTAKE.md`)
```bash
# 1. Verify physical cores, RAM, local NVMe >= 1.8 TB, and NTP sync
lscpu | grep -E "Core\(s\) per socket|Socket\(s\)|Model name"
free -h && df -B1 / && lsblk -o NAME,SIZE,ROTA,MOUNTPOINT
timedatectl status | grep -E "synchronized|NTP"
```
1. Launch a **keyless node** on the latest `flop_testnet` release (`v0.1.925+`), no Tailscale, RPC/metrics strictly on `127.0.0.1`, public `TCP 30333` (P2P) and `TCP 7001` (filtered DA after join).
2. Run `node qualify-rpc.mjs --profile public-testnet` (or `flop validator host-check`) and record in your single `flop-labs/network` issue:
   - SHA-256 chain-spec/file hashes, exact image digest, genesis hash, Multiaddr/PeerID.
   - **2 observations `>=60s` apart** confirming `local_finalized == reference_finalized` + full block hash.
   - **Container restart with persisted volume** + 3rd observation proving unchanged `PeerID` and advancing finalization.

## Step 2 — Mandatory Pre-Jail & DA-Worker Watchdog (Targeting `#391` & `#4743`)
Because `daRegistry.reassignBlob` only reassigns blobs on active-set churn (causing `#4743` timeouts when DA providers silently fail) and **>300 missed blocks (~5 min) triggers 1% slash + jail**:
1. **Pre-Jail Alarm (60-block trigger = 4 minutes before slash!):** Alert immediately if local head lags reference RPC by `>5` blocks or `local_best_block` stalls for `>30s`; auto-check `validator` vs `da-validator` container health independently so restarts take `<60s`.
2. **DA-Worker Liveness Probe:** Poll local `TCP 7001` + `GET /shard/<commitment>/0/<index>` + `/health`, monitoring `429`/timeout/`404`, `huggingface.co` self-ingest queue (`CustodyRequired`), and NVMe free space (`WARN 75%`, `CRIT 85%`).
3. **Never run hot-standby:** Double-signing triggers **`100%` slash + permanent ban**.

## Step 3 — Verification Checklist
- [ ] Physical cores `>=8`, local NVMe `>=1.8 TB` (`ROTA=0`), non-Hetzner/OVH ASN verified.
- [ ] `qualify-rpc` receipt posted with persisted `PeerID` across restart.
- [ ] Zero unsafe RPC exposed publicly (`ss -tulpn` checked; `author_rotateKeys` localhost only).
- [ ] Pre-Jail 60s alert and `da-validator` custody monitor active.

## Safety Boundaries
- Never run two validator instances with the same session keys simultaneously (100% double-sign slash).
- Never expose `--rpc-methods=Unsafe` or Substrate RPC port `9944` on `0.0.0.0`.
- Remember: under ratified rules, **50% of validator block rewards carry a 10-year linear unlock** and operators outside the Top-1,000 cutover receive `0 $FLOP` — size CAPEX to **1 dedicated seat** until per-seat vs per-team rules (`#4097`) finalize.
