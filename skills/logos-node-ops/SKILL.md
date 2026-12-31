---
name: logos-node-ops
description: Preflight, deploy, and monitor a Logos / Nomos Testnet v0.4 node (Cryptarchia Private PoS + Blend Network + EmPoWering PoW stake bootstrap), preventing the #1 deployment failure modes (missing CPU ADX instructions, old glibc < 2.39, and blocked UDP 3000).
version: 1.0.0
network: Logos / Nomos Testnet v0.4
tags: [logos, nomos, cryptarchia, privacy-l1, empowering, blend]
---

# Logos / Nomos Testnet v0.4 — Node Operator Playbook

## When to Use
- Deploying a permissionless Logos / Nomos Testnet v0.4 node (fewer than ~250 operators globally as of Dec 2026; targeting Q1–Q2 2027 mainnet readiness).
- Diagnosing immediate startup crashes caused by VPS CPU virtualization (`kvm64`/`qemu64` lacking `ADX`) or incompatible OS `glibc` versions.
- Bootstrapping initial Cryptarchia Private PoS test stake permissionlessly via built-in **EmPoWering** (no external faucet required).

## Critical Hardware & OS Gotchas (Check BEFORE Renting a VPS!)
1. **`ADX` CPU Instruction Set is MANDATORY:** Logos ZK circuits crash immediately on generic virtualized CPUs (`qemu64`, `kvm64`, older Intel pre-Broadwell). You MUST verify the `adx` flag in `/proc/cpuinfo` (Intel Broadwell+ or AMD Zen with host CPU passthrough, or Raspberry Pi 5 ARM64 build).
2. **`glibc >= 2.39` Required:** Use **Ubuntu 24.04 LTS** (Ubuntu 22.04 ships `glibc 2.35` and fails to run official prebuilt binaries).
3. **Network:** Publicly reachable **`UDP 3000`** for Blend / libp2p transport.
4. **Minimal Footprint:** `2+ vCPU (>=2 GHz with ADX) / 2–4 GB RAM / 64–100 GB SSD` (`~$5–$12/mo`).

## Step 1 — Mandatory Preflight Audit
Run this command before downloading binaries or configuring systemd:
```bash
# 1. Verify ADX CPU flag (MUST print "ADX_OK")
grep -qw adx /proc/cpuinfo && echo "ADX_OK" || echo "FAIL: CPU lacks ADX (use host-passthrough VPS or AMD Zen/Intel Broadwell+)"

# 2. Verify glibc >= 2.39
ldd --version | head -n 1

# 3. Verify disk space, RAM, and clock sync
df -h / && free -h && timedatectl status | grep -E "synchronized|NTP"
```
*Stop immediately* if `ADX_OK` does not print or if `ldd --version` reports `< 2.39`.

## Step 2 — Firewall & Service Isolation
```bash
# Allow SSH + Logos Blend/P2P UDP 3000 only; keep local API/RPC bound to 127.0.0.1
sudo ufw allow 3000/udp comment "Logos Testnet v0.4 P2P/Blend"
```
- Run the node under an unprivileged dedicated service user (`logos`), never as `root`.
- Store wallet keys, ZK proving/verification circuit parameters, and data directory under `/var/lib/logos` with `chmod 700`.

## Step 3 — EmPoWering PoW Bootstrap & Health Monitoring
1. **Verify ZK Circuits:** Confirm circuit checksums match the official Logos v0.4 release manifest before starting `EmPoWering`.
2. **EmPoWering Stake Bootstrap:** Because Logos v0.4 is faucet-less, let the built-in short PoW module mine initial testnet notes directly into your private Cryptarchia wallet, then confirm transition into private PoS slot leadership checks.
3. **Operational Watchdog Signals:**
   - Process liveness (`systemctl is-active logos-node`) and restart counter (`NRestarts`).
   - Slot progression against public explorers (e.g., `logosblocks.noders.services` or official Logos endpoints).
   - Inbound/outbound peer count over `UDP 3000` (alerts if peers drop to `0` for `>5 min`).
   - Memory/disk drift across circuit updates and v0.4 → v0.5 testnet upgrades.

## Step 4 — Verification Checklist
- [ ] `ADX_OK` confirmed on host CPU and `glibc >= 2.39` confirmed.
- [ ] `UDP 3000` reachable externally; management RPC restricted to `127.0.0.1`.
- [ ] Node synced to current slot height with active peers.
- [ ] Cryptarchia wallet keys backed up offline (encrypted) with zero copies in git.

## Safety Boundaries
- Logos Testnet v0.4 is officially **non-incentivised** — do not fall for fake "Logos Airdrop Claim" sites or wallet drainers.
- Never paste private Cryptarchia/Blend keys or seed phrases into public support chats or LLM prompts.
