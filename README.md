# m3taR3B

**Sovereign AI, P2P Inference & Privacy Infrastructure Validator (MetaRebalance)**

- **Live Site:** https://theyahia.github.io/m3taR3B/
- **X (Twitter):** https://x.com/TheTieTieTies
- **Open Validator Skills (`SKILL.md`):** [`skills/`](./skills/) (`6` CI-validated playbooks)
- **Machine-Readable Network Registry:** [`networks.json`](./networks.json)

---


We operate independent, security-hardened validator, finalizer, attestor, and useful-compute infrastructure across next-generation **AI Consensus**, **Proof-of-Useful-Inference (PoUI)**, **Confidential TEE (Intel TDX / AMD SEV-SNP)**, and **Post-Quantum / Privacy L1** networks — and publish open-source operational `SKILL.md` playbooks, preflight audits, and watchdogs for both human engineers and coding agents.

---

## Core Engineering Focus

- **Pure P2P AI Inference:** Production validator pipelines powered by **AntSeed** P2P routing without centralized single-provider lock-in.
- **Confidential Compute (TEE):** Hardware-attested **Intel TDX** (`dstack` / CVM) and **AMD SEV-SNP** operators.
- **Useful Compute & Consensus:** CPU `AVX-512` Useful PoW, Substrate PoUI DA-workers, hybrid PoW/PoS finalizers, and Commonware BFT post-quantum validators.
- **Agent-Ready Ops (`SKILL.md`):** Open, CI-validated operational skills compatible with Claude Code, Codex, Cursor, and OpenClaw.

---

## Public Repositories

| Repository | Purpose |
|---|---|
| [`ai-validator-skills`](https://github.com/theYahia/m3taR3B/tree/main/skills) | Open-source validator `SKILL.md` playbooks, preflight scripts, and incident runbooks |
| [`validator-registry`](https://github.com/theYahia/m3taR3B/blob/main/networks.json) | Machine-readable `networks.json` covering our active testnets, endpoints, and monikers |
| [`watchdogs-and-keepers`](https://github.com/theYahia/m3taR3B) | Lightweight Prometheus/Telegram watchdogs (DA-worker guards, finality stall alerts, permissionless keepers) |

---

## Operational Standards

- **Strict Workload Isolation:** Dedicated hosts per slashing-sensitive consensus node; zero mixed noisy neighbors.
- **Independent Failure Domains:** Multi-provider European bare-metal & CVM footprint (independent ASNs, hardware NTP discipline, automated snapshots).
- **Security Hardening:** Rootless/socket-proxy Docker boundaries, strict IPv4/IPv6 SSRF egress guards for headless/webdriver components, offline key custody.

---

## Contact

- **Moniker:** `m3taR3B`
- **GitHub:** `https://github.com/theYahia/m3taR3B`
- **Telegram / X:** `@TheTieTieTies (https://x.com/TheTieTieTies)`
- **Security:** `https://github.com/theYahia/m3taR3B/security`
