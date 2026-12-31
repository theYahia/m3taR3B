---
name: genlayer-antseed-validator
description: Deploy, harden, and troubleshoot a GenLayer Testnet Clarke (v0.6.1+) validator powered 100% by AntSeed P2P LLM inference (zero OpenRouter fallback), enforcing KBF=SAME anti-spoofing filtering, Docker socket-proxy isolation, WebDriver SSRF egress guard, and Grafana Alloy restart hooks.
version: 1.1.0
network: GenLayer Testnet Clarke (chain_id 4221)
tags: [genlayer, antseed, validator, ai-consensus, clarke, kbf]
---

# GenLayer Testnet Clarke Validator — Pure AntSeed P2P Inference

## When to Use
- Deploying a fresh GenLayer Testnet Clarke (`v0.6.1+`) validator without relying on OpenRouter or centralized single-provider API keys.
- Hardening an existing Clarke node against model-spoofing peers (`14.7%` of AntSeed offers tested `DIFF` in live Dec 2026 KBF audits) and quarantine/ban triggers (`17.7%` of Clarke nodes were quarantined/banned in Epoch 22).
- Maintaining 30-day `>=95%` uptime telemetry for GenLayer Foundation Delegation (`116/400` slots allocated).

## Hardware & Isolation Prerequisites
- **Dedicated host only:** Do NOT co-locate noisy testnet workloads on the same server (OOM/CPU spikes trigger missed votes and quarantine).
- **Recommended spec:** `8 vCPU / 16–32 GB RAM / 128+ GB NVMe` (e.g., Netcup RS 4000 NL/AT), Ubuntu 24.04 LTS, strict NTP (`timedatectl` synchronized).
- **Required external inputs (never commit to git):**
  - Conduit RPC/WS key for Testnet Clarke (`https://app.conduit.xyz/rpc-keys`).
  - Funded operator wallet + testnet `$GEN` faucet/Discord role.
  - Local AntSeed buyer gateway (`http://127.0.0.1:8377/v1`, Base USDC funded) or `unhardcoded` AntSeed-only router (`http://127.0.0.1:8787/v1`).

## Step 1 — Preflight Checks & Mandatory `KBF=SAME` Anti-Spoofing Filter
```bash
# 1. Verify clock sync & available resources
timedatectl status | grep -E "synchronized|NTP"
nproc && free -h && df -h /

# 2. Verify AntSeed local OpenAI-compatible endpoint responds and lists models
curl -sf http://127.0.0.1:8377/v1/models | head -c 400
```
- **Critical AntSeed Rule (`KBF=SAME`):** Always restrict AntSeed peer selection to peers verified **`KBF=SAME`** (or `AIP-3 TEE` attested providers). Unfiltered peers include `~14.7%` model-spoofing offers (`DIFF`), which degrade Optimistic Democracy vote equivalence and trigger validator disagreement penalties.

## Step 2 — Pure AntSeed GenVM LLM Configuration (Zero OpenRouter)
Configure `genvm-module-llm.yaml` so **all** GenVM LLM calls route exclusively through your local AntSeed P2P gateway (with fallback strictly between AntSeed-served frontier models like `claude-sonnet-5`, `gpt-5.4`, `deepseek-v4-pro`, never silently hitting `openrouter.ai`):
- Sync active AntSeed peer model IDs before starting `genlayer-node` so no stale model string causes `404` execution timeouts.
- Set deterministic request timeouts (`<=25s` per attempt) so a slow P2P peer triggers immediate failover to the next healthy `KBF=SAME` peer.

## Step 3 — Mandatory Security Hardening
1. **Docker Socket Proxy:** Proxy minimal Docker API calls via `tecnativa/docker-socket-proxy` bound strictly to `127.0.0.1:2375` — never mount raw `/var/run/docker.sock`.
2. **WebDriver SSRF Egress Guard:** Bind Selenium/WebDriver strictly to `127.0.0.1:4444` and block outbound traffic to RFC1918, loopback, link-local (`169.254.169.254`), and IPv6 ULA (`fc00::/7`, `fe80::/10`) via `iptables`/`ip6tables`.
3. **Grafana Alloy Restart Hook:** Restart `alloy.service` via `systemd` `ExecStartPost` on every `genlayer-node` restart to avoid silent telemetry gaps.

## Step 4 — Verification Checklist
- [ ] `genlayer-node` synced to latest Clarke epoch with zero `context deadline exceeded` LLM errors.
- [ ] Zero egress/DNS hits to `openrouter.ai`; all AntSeed peers pinned to `KBF=SAME`.
- [ ] WebDriver cannot curl `169.254.169.254` or host private interfaces.
- [ ] Both `genlayer-node` and `alloy` report `active (running)` after restart.
- [ ] On-chain `IGenLayerStaking` status verified (`quarantine == false`, `banned == false`).

## Safety Boundaries
- Never commit operator private keys, mnemonics, Base USDC buyer keys, or Conduit RPC keys to git.
- Never run unverified third-party install scripts as root without inspecting mounts and bindings.
