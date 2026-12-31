---
name: zcash-crosslink-finalizer
description: Deploy, mine, stake, and safeguard a Zcash Crosslink Feature Net (v23 / Round 4) Hybrid PoW/PoS Finalizer (Shielded Labs), covering 100% Zero-KYC ZEC reward eligibility (UFVK + shielded address), internal_miner + autoconvert/autostake automation, and tenderlink.wal double-sign prevention.
version: 1.0.0
network: Zcash Crosslink Feature Net (v23 / Round 4)
tags: [zcash, crosslink, finalizer, hybrid-pos, privacy, zero-kyc]
---

# Zcash Crosslink Feature Net (`v23` / Round 4) — Finalizer Operations

## When to Use
- Joining **Round 4** (launching early January 2027 on a fresh genesis after Round 3's Dec 31, 2026 snapshot at block `320,000`) as one of ~36 global finalizers.
- Earning **100% Zero-KYC liquid `$ZEC`** from Shielded Labs' `500 ZEC` Feature Net pool (`~450 ZEC` remaining plus discretionary bug/tooling bounties — verified across all 136 posts of Zcash Forum topic `#55210`).
- Running both `internal_miner` (`cTAZ` PoW) and BFT finalizer staking (`40%` miners / `40%` stakers+finalizers) on a clean CPU host.

## Hardware & OS Prerequisites
- **OS:** **Ubuntu 24.04 LTS** strictly (`glibc >= 2.39`, `GLIBCXX_3.4.32` required by `zebrad` releases).
- **Recommended spec:** `4–8 vCPU` (extra CPU threads directly mine `cTAZ` via `internal_miner = true`), `16–64 GB RAM`, `50–100 GB NVMe` (`~$15–$40/mo`).
- **Ports:** Public `TCP 8788` (Zebra P2P) and `TCP 12002` (Crosslink BFT); keep `TCP 8790` (RPC) strictly on `127.0.0.1` or private WireGuard/Tailscale.

## Step 1 — Preflight & Round 4 Onboarding
```bash
# Verify Ubuntu 24.04 glibc >= 2.39, CPU cores, RAM, and NTP clock sync
ldd --version | head -n 1
nproc && free -h && df -h /
timedatectl status | grep -E "synchronized|NTP"
```
1. Register on `forum.zcashcommunity.com` (track topic `#55210`) and DM `@aquietinvestor` with your Signal handle to join **Crosslink Updates** and request Day-1 Round 4 starter `cTAZ`.
2. Deploy via `encapsulate-xyz/zcash-ansible` using the exact Round 4 `zebrad` binary release from `ShieldedLabs/crosslink_monolith/releases`.

## Step 2 — Maximize Earned `cTAZ` (Zero-KYC `$ZEC` Payout Mechanics)
**Critical Payout Rule:** Only **earned** `cTAZ` (from mining, staking yield, or finalizer `10%` commission) counts toward `$ZEC` rewards — faucet/gifted `cTAZ` is seed stake only and is excluded during UFVK verification.
1. Enable `internal_miner = true` so idle vCPUs continuously mine earned `cTAZ`.
2. Enable `setup_autoconvert.yml` to compound earned finalizer commissions into `1 cTAZ` bonds.
3. Enable `setup_autostake.yml` to stake automatically during active staking windows (`block_height % 10368 < 3456`, roughly 1 day out of every 3, in `10^k` zats increments).
4. Monitor roster rank and finality gap against live explorers (e.g., `holdfast.crosslink.encapsulate.xyz/api/snapshot`) and report reproducible bugs/PRs to `ShieldedLabs/crosslink_monolith` for discretionary `$ZEC` awards.

## Step 3 — Zero-KYC Reward Claim Workflow
At the end of each Round:
- Submit **ONLY**: (1) your Crosslink wallet **UFVK** (Unified Full Viewing Key, proving earned `cTAZ`), and (2) your **mainnet shielded `$ZEC` (Orchard / Ironwood) address** via Signal or Zcash Forum DM to `@aquietinvestor`. Zero personal ID or KYC portal required.

## Safety Boundaries
- **NEVER roll back `tenderlink.wal` or `tenderlink.aside`:** Always keep `secret.seed`, `tenderlink.wal`, and `tenderlink.aside` together on atomic storage — restoring an outdated WAL causes a double-sign equivocation.
- Never share spending keys (only the read-only UFVK is used for payout verification).
- Never expose Zebra RPC port `8790` to the public internet.
