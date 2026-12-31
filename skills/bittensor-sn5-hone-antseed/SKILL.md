---
name: bittensor-sn5-hone-antseed
description: Benchmark, deploy, and optimize a Zero-KYC Bittensor SN5 (Hone — RLVR git diff patches) CPU miner powered by AntSeed P2P LLM inference (KBF=SAME), verifying local patch pass rates on v3 fixtures BEFORE paying the ~0.46 TAO registration burn.
version: 1.0.0
network: Bittensor Mainnet — Subnet 5 (Hone, dTAO)
tags: [bittensor, dtao, sn5-hone, antseed, zero-kyc, cashflow]
---

# Bittensor `SN5 Hone` + `AntSeed` — Zero-KYC CPU Cashflow Miner

## When to Use
- Launching a **0-GPU, 0-KYC, Day-1 liquid `$TAO`** miner on Bittensor Subnet 5 (`Hone` — deterministic Docker RLVR `git diff` / CLI patch evaluation, `247/247` miners earning, `0%` burn, median `~$20.20/day`, Top-20% `~$29.20/day` as of Dec 31, 2026).
- Using **AntSeed (`-64%..-85%` vs OpenRouter)** to turn SN5 unit economics from break-even into **`~$450–$770/mo` net profit per CPU UID** (3–5 day burn payback).

## Prerequisites & Economics Gate
- **Zero GPU required:** `4–8 vCPU / 16 GB RAM / 100 GB NVMe` (`$15–$40/mo`), Docker Engine (for local deterministic grading).
- **AntSeed Buyer Gateway:** Local OpenAI-compatible gateway (`http://127.0.0.1:8377/v1`) funded with Base USDC, **strictly pinned to `KBF=SAME` peers** (filters out `14.7%` spoofing peers).
- **Registration Burn Check:** Always query live burn cost (`btcli query subnet-registration-cost --netuid 5 --json`) — ~`0.46 TAO` (`~$72` at `$157.45/TAO`), `72h` immunity (`21,600` blocks).

## Step 1 — Mandatory Local Benchmark BEFORE Paying Burn!
**Golden Rule:** NEVER pay registration burn until your agent beats median pass rates locally on real V3 fixtures:
```bash
# 1. Verify Docker and local AntSeed KBF=SAME endpoint
docker info --format '{{.ServerVersion}}'
curl -sf http://127.0.0.1:8377/v1/models | head -c 400

# 2. Run local SN5 Hone extraction and deterministic grading on V3 fixtures
#    Target benchmarks: v3-yamlcpp and v3-terminal-urlooker
python3 scripts/try_task.py extract --fixture v3-yamlcpp
python3 scripts/try_task.py grade   --fixture v3-yamlcpp
python3 scripts/try_task.py extract --fixture v3-terminal-urlooker
python3 scripts/try_task.py grade   --fixture v3-terminal-urlooker
```
Confirm unit cost per solved task (`target <= $0.09–$0.19/task` using AntSeed `claude-sonnet-5` / `gpt-5.4` / `deepseek-v4-pro` cascade) vs live SN5 daily reward per UID (`taostats.io` metagraph).

## Step 2 — Production Deployment & Unit-Economics Guard
1. Point your SN5 agent's OpenAI-compatible base URL strictly at your local AntSeed `KBF=SAME` proxy (cascade cheap `deepseek-v4-pro` first for draft/lint, escalate to `claude-sonnet-5` / `gpt-5.4` only on failing Docker tests).
2. Enforce strict per-task token/dollar budgets (`MAX_USD_PER_TASK`) so an infinite agent loop can never drain your Base USDC buyer balance.
3. Monitor `immunity` countdown (`72h`), validator score EMA, daily Alpha-to-TAO realized revenue vs Base USDC spent on AntSeed.

## Step 3 — Verification Checklist
- [ ] Local `try_task.py` benchmark passed on V3 fixtures BEFORE mainnet UID burn.
- [ ] `KBF=SAME` peer filter verified (zero `DIFF` spoofed models).
- [ ] Hard per-task spend cap (`MAX_USD_PER_TASK`) enabled.
- [ ] Coldkey kept strictly offline; only funded hotkey deployed on the mining host.

## Safety Boundaries
- Never store Bittensor `coldkey` mnemonics on the mining VPS.
- Never register a default un-tuned README template on mainnet (you will lose your burn after the 72h immunity window).
- Do NOT blindly copy this workflow to `SN62 Ridges` without first checking `GET /competitions?accepting=true` (as of Dec 31, 2026 `SN62` had `incentive_burn = 1.0`, paying 0 to external miners).
