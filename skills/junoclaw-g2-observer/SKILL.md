---
name: junoclaw-g2-observer
description: Deploy and operate a JunoClaw G2 Public Testnet observer node (slay3rd — Commonware Simplex BFT + Post-Quantum BLS12-381/MAYO2) on a non-Hetzner/OVH ASN, enforce <2s chrony clock discipline, monitor finalized-height stalls, and qualify for the R6 DKG threshold reshare into the 12-seat validator set.
version: 1.0.0
network: JunoClaw G2 Public Testnet
tags: [junoclaw, commonware, post-quantum, mayo2, observer, watchdog]
---

# JunoClaw G2 Public Testnet — Observer-to-Validator Reshare Playbook

## When to Use
- Spinning up a synced `slay3rd` observer node to earn a seat in JunoClaw G2's **12-seat equal-weight validator roster** at the upcoming **R6 DKG reshare** (`t.me/junoclaw`).
- Avoiding automatic rejection or G1-style correlated failure-domain wedging by selecting a truly independent ISP/ASN.

## Verified ASN Concentration Audit (Dec 2026)
BGP analysis of `ops/claw-relay/r3/seat-roster.json` shows severe clustering:
- **Hetzner (`AS24940`): 50% (4 of 8 public IPs)**
- **OVH (`AS16276`): 25% (2 of 8 public IPs)**
- Plus `MEVSPACE` (`AS201814`) and `Vodafone UK` (`AS25310`).

**Mandatory Host Selection Rule:** Do **NOT** deploy on Hetzner, OVH, or MEVSPACE. Deploy on an unrepresented ASN such as **Netcup (`AS197540`)**, **LeaseWeb (`AS60781`)**, **Cherry Servers (`AS16125`)**, **Worldstream (`AS49981`)**, or **Scaleway (`AS12876`)** (`$6–$10/mo`, single-tenant dedicated VPS).

## Hardware, Network & Clock Prerequisites
- **Recommended spec:** `4 vCPU / 8 GB RAM / 50 GB NVMe` (observed RSS `~2.2 GB`, DB growth `~75 MB/day`; minimum `2 vCPU / 4 GB / 20 GB`).
- **Networking:** Static public IPv4 with **`TCP 7001`** reachable; `100+ Mbps`.
- **Hard Clock Limit (`MAX_FUTURE_DRIFT = 2s`):** `chrony` MUST maintain skew `<< 1s` (checked during pre-reshare seat audits).

## Step 1 — Preflight & Clock Audit
```bash
# 1. Verify ASN diversity, resources, and chrony skew << 1s
curl -s https://ipinfo.io/org
nproc && free -h && df -h /
chronyc tracking | grep -E "System time|Last offset|Leap status"
sudo ufw allow 7001/tcp comment "JunoClaw G2 slay3rd P2P"
```

## Step 2 — 7-Day Observer Qualification & Stall Watchdog
1. Request the official `junoclaw-observer-packet-v1` (`slay3rd` binary, `genesis.json`, `node-observer.toml`, `MANIFEST.sha256`) in `t.me/junoclaw` and verify `sha256sum -c MANIFEST.sha256`.
2. Sync via `state_sync` (`min_anchor_agree = 2` from two trusted donors) and run stably for **~7 days** with daily `tools/verify-cert` checks.
3. Run a lightweight **Finalized-Height Stall Watchdog** (polling `status.junoclaw.xyz/api/status` vs local finalized height every 60s, alerting Telegram if local height stalls `>120s` or lags by `>5` blocks).
4. Once audited (`chronyc tracking`, single-tenant proof, ACK responsiveness), generate Ed25519 + MAYO2 keys **locally** (`generate-testnet-keys keygen-share`) for the automated R6 DKG reshare (`X25519 + Classic McEliece` encrypted share envelope).

## Safety Boundaries
- Never generate or paste `Ed25519` or `MAYO2` private validator keys on shared hosts or in Telegram chats.
- Never share a hosting provider/ASN with an existing seat holder without explicit disclosure to the ops group.
- Never run unverified binaries whose SHA-256 does not match `MANIFEST.sha256`.
