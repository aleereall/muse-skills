# Bug Bounty Latest Techniques & Resources (2025-2026)

## 1. Web3 / Smart Contract — Trending Attack Vectors

### Hot in 2025-2026
- **Read-only Reentrancy** — view functions return stale state during reentrant calls. Oracle price manipulation even with reentrancy guard.
- **ERC-4626 Donation Attack** — first-depositor frontrun via donation to manipulate share price.
- **Signature Replay Cross-Chain** — missing nonce + chainId in EIP-712 domain.
- **Flash Loan + Governance** — flash loan to snapshot voting power, pass proposal, repay in 1 tx.
- **Slippage Manipulation on TWAP** — manipulate spot price before TWAP update window.
- **Storage Collision in Proxies** — upgradeable proxy storage layout mismatch.
- **Griefing via Refund Logic** — gas griefing on refund mechanisms.

### Latest Tools (Web3)
- **Foundry (forge/cast/anvil)** — primary audit + PoC tool (v1.7.1)
- **Slither** — static analysis (v0.11.6)
- **Echidna** — property-based fuzzing
- **Medusa** — new fuzz engine, faster than Echidna
- **Aderyn** — Rust-based Solidity analyzer (new)
- **Heimdall** — decompiler + storage layout analysis
- **Dedaub** — live decompiler for on-chain contracts

### Immunefi Resources
- Initiation: https://immunefi.com/learn/
- Training Grounds: Severity classification + bug report checklist
- Mastery: Bugfix writeups + audit competition library

## 2. Web2 / API — Trending Attack Vectors

### Hot in 2025-2026
- **SSRF to Cloud Metadata** — 169.254.169.254 via SSRF
- **SSRF via WebSocket** — ws:// to internal network
- **GraphQL Introspection + Batching** — aliasing for DoS
- **JWT alg:none / JWK Injection** — forge tokens via JWK header
- **OAuth redirect_uri Bypass** — open redirect to ATO
- **Race Conditions** — concurrent requests
- **SSTI in AI Chatbot Backends** — template injection via LLM
- **Mass Assignment** — add role:admin
- **Prototype Pollution** — Node.js __proto__ injection
- **HTTP Request Smuggling** — CL.TE / TE.CL desync
- **CORS Misconfiguration** — ACAO: null

### Latest Tools (Web2)
- **nuclei** — template-based scanning (v3)
- **httpx** — fingerprint + alive check
- **katana** — JS analysis + crawler
- **ffuf** — content/param discovery
- **Playwright** — browser automation
- **interactsh** — OOB detection

## 3. Recon Strategy

### Passive to Active to Targeted
1. Passive: crt.sh, censys, waybackurls, GitHub dorking
2. Active: subfinder, httpx, katana, nuclei
3. Targeted: manual analysis of high-value endpoints

### Priority Targets
1. High-value: payments, auth, admin, API
2. New features (less tested)
3. Trust boundaries (IDOR goldmine)
4. Old/forgotten assets

## 4. Report Quality Standards

### Checklist
- Title: [Class] in [component] allowing [impact]
- Summary: 2-3 sentences
- Severity: CVSS v3.1 vector + impact argument
- Steps: numbered, reproducible
- PoC: working code/script/curl
- Impact: realistic business impact
- Remediation: actionable fix
- References: CWE, CVE, writeups

### Severity Scale
- Critical: Direct loss of funds
- High: Loss with constraints
- Medium: DoS, griefing, logic
- Low: Minor, gas
- Info: Best practices

## 5. Platforms

| Platform | Focus | Link |
|----------|-------|------|
| Immunefi | Web3 | immunefi.com |
| Code4rena | Audits | code4rena.com |
| Sherlock | Audits | sherlock.xyz |
| Cantina | Audits | cantina.xyz |
| HackerOne | Web2 | hackerone.com |
| Bugcrowd | Web2 | bugcrowd.com |

## 6. Learning Resources

### Web3
- Damn Vulnerable DeFi: damnvulnerabledefi.xyz
- Ethernaut: ethernaut.openzeppelin.com
- CryptoHack: cryptohack.org
- Secureum: secureum.substack.com

### Web2
- PortSwigger Web Academy: portswigger.net/web-security
- HackTheBox: hackthebox.com
- TryHackMe: tryhackme.com

## 7. Key Lessons from Top Hunters

- Working PoC > 10 pages of theory
- First to report = first to get paid
- Read bugfix writeups — they show what pays
- Most bugs are in business logic
- New features = more fragile = more bugs
- Do not trust scanners — verify manually
- One bug per report unless it is a chain
