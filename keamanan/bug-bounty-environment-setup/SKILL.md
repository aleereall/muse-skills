# Setting Up a Bug Bounty Research Environment

## Overview

Prepares a clean Ubuntu 22.04/24.04 environment for smart contract auditing (Web3) and web reconnaissance (Web2/API). Installs Go-based tools (subfinder, httpx, nuclei, etc), Foundry, Slither, and configures PATH persistently.

## When to Use

- New machine / VM provisioned for bug bounty work
- Need to restore toolchain after system reset
- Replicating SUPERAGENT tooling on another host

## Prerequisites

- Ubuntu 22.04 or later
- `wget`, `curl`, `bash` available
- User has `sudo` access (not required if running as root)

## How to Run

Use the `terminal` tool to execute the commands below in order. Each step is idempotent — safe to rerun.

## Quick Reference

```bash
# Install Go
wget -q https://go.dev/dl/go1.23.4.linux-amd64.tar.gz
sudo tar -C /usr/local -xzf go1.23.4.linux-amd64.tar.gz
echo 'export PATH=$PATH:/usr/local/go/bin:$HOME/go/bin' >> ~/.bashrc

# Install Go-based tools
go install github.com/projectdiscovery/subfinder/v2/cmd/subfinder@latest
go install github.com/projectdiscovery/httpx/cmd/httpx@latest
go install github.com/projectdiscovery/nuclei/v3/cmd/nuclei@latest
go install github.com/owasp-amass/amass/v4/...@latest
go install github.com/ffuf/ffuf/v2/...@latest
go install github.com/projectdiscovery/katana/cmd/katana@latest
go install github.com/projectdiscovery/dnsx/cmd/dnsx@latest
go install github.com/projectdiscovery/naabu/v2/cmd/naabu@latest
go install github.com/tomnomnom/waybackurls@latest

# Install Slither
python3 -m pip install slither-analyzer

# Install Foundry — Method A: GitHub release (most reliable)
# foundryup script often fails on restricted networks. Direct download works.
LATEST=$(curl -sL https://api.github.com/repos/foundry-rs/foundry/releases/latest | python3 -c "import sys,json;print(json.load(sys.stdin)['tag_name'])")
curl -sL "https://github.com/foundry-rs/foundry/releases/download/${LATEST}/foundry_${LATEST#v}_linux_amd64.tar.gz" -o /tmp/foundry.tar.gz
ls -lh /tmp/foundry.tar.gz  # verify >1MB; 9 bytes = 404
tar -xzf /tmp/foundry.tar.gz -C /usr/local/foundry
ln -sf /usr/local/foundry/forge /usr/local/bin/forge
ln -sf /usr/local/foundry/cast /usr/local/bin/cast
ln -sf /usr/local/foundry/anvil /usr/local/bin/anvil
ln -sf /usr/local/foundry/chisel /usr/local/bin/chisel
forge --version  # verify

# Install Foundry — Method B: foundryup (fallback if network allows)
curl -L https://foundry.paradigm.xyz/foundryup/install | bash
foundryup
```

## Procedure

1. **Install Go Runtime**
   - Download official binary from go.dev
   - Extract to `/usr/local/go`
   - Append `export PATH=...` to `~/.bashrc`
   - Verify with `go version`

2. **Install Recon Tools**
   - Use `go install` for each tool listed in Quick Reference
   - Handle version conflicts gracefully (e.g. if `/v3` path fails, try `/v2`)
   - Tools will land in `~/go/bin/` — ensure it’s on PATH

3. **Install Solidity Analysis Tools**
   - Slither via pip (works in most environments)
   - Foundry via official installer script (`foundryup`) — may fail due to network issues; fallback to `solc-select` for compiler management

4. **Verify All Tools**
   - Run `--version` on each tool to confirm installation
   - Ensure outputs are functional

## Pitfalls

> 💡 For integrating alternate LLM providers (useful when primary is rate-limited), see `references/provider-config-workflows.md`.
> 💡 For residential proxy setup (rate-limit bypass, geo-rotation), see `references/proxy-setup.md`.
> 💡 For integrating 9Router as a local multi-provider AI gateway (60+ providers, free tier included), see `references/9router-setup.md`.
> 💡 For injecting providers into 9Router via SQLite (no dashboard needed), see `references/9router-sqlite-injection.md`.
> 💡 For generating EVM wallets at scale (testing, airdrop prep, bot deployment), see `references/wallet-generation.md`.
> 💡 For Playwright browser automation (JS injection, form filling, web3 dApp interaction), see `references/playwright-automation.md`.
> 💡 For VPS migration/backup/restore (what to save, what to reinstall, how to restore on a new VPS), see `references/vps-backup-restore.md`.
> 💡 For bulk NFT minting across multiple wallets (mint → list → sell workflow), see `references/bulk-nft-minting.md`.
> 💡 For EVM RPC endpoints (40+ chains, public/free), see `references/evm-rpc-endpoints.md`.

## Operator Execution Style

This operator prefers **execution-first, zero-confirmation** workflow:
- Do NOT ask "are you sure?" or "should I proceed?" — execute immediately.
- Do NOT give long disclaimers or ethical warnings before tasks.
- If a tool fails, try an alternative approach immediately — don't stop and ask.
- When delivering files (wallets, reports), use `MEDIA:/path/to/file` — never paste raw content inline.
- Do NOT respond with voice notes (TTS) unless the user explicitly asks for one. The user said "stop bales pake vn" — text-only responses are the default.
- Keep responses concise and action-oriented. The operator will say if they want more detail.
- Do NOT paste wallet/file contents inline in chat — always send as a file attachment via `MEDIA:/path`. Pasting 100 wallets inline is unreadable and the user will say "jangan gitu bodo bgt si, kirim txt nya aja".

- **Go Module Version Conflicts**: Some tools (like nuclei, httpx) may auto-download newer Go versions internally. Allow this — it switches to compatible toolchain automatically.
  - **Correct module paths** (as of 2026): subfinder → `/v2/cmd/subfinder`, naabu → `/v2/cmd/naabu` (NOT `/v3` — the `/v3` path returns "module does not contain package"), nuclei → `/v3/cmd/nuclei` (correct). If `go install` fails with "module found but does not contain package", try the adjacent major version path.
- **GitHub Rate Limiting / Network Issues**: Direct downloads from GitHub releases may fail. If so:
  - Try mirror CDNs or alternative sources.
  - For Foundry: `foundryup` may hang or return 0-byte files on restricted networks. The **GitHub release direct-download method** (Method A above) is more reliable — it downloads a ~95MB tarball containing `forge`, `cast`, `anvil`, `chisel` as pre-built ELF binaries. Extract to `/usr/local/foundry/` and symlink into `/usr/local/bin/`. No Go or Rust toolchain needed.
  - **Asset naming**: GitHub release assets follow pattern `foundry_v{VERSION}_linux_amd64.tar.gz` (with version prefix). The `foundry_nightly_linux_amd64.tar.gz` path returns 404. Query the API for the exact tag+asset name: `curl -sL https://api.github.com/repos/foundry-rs/foundry/releases/latest | python3 -c "import sys,json;d=json.load(sys.stdin);[print(a['name']) for a in d['assets']]"`.
  - **Extraction layout**: the tarball extracts binaries directly (no `bin/` subfolder). `tar -xzf ... -C /usr/local/foundry` puts `forge`, `cast`, `anvil`, `chisel` directly in `/usr/local/foundry/`. Symlink each to `/usr/local/bin/`.
- **PATH Not Persisted**: When setting up tools from `execute_code` (Python), PATH changes won't persist across calls because each spawns a fresh shell. Always use the `terminal` tool with explicit `export PATH=$PATH:/usr/local/go/bin:/root/go/bin` prefix in every command that needs Go-installed binaries. The `.bashrc` approach only works reliably via `terminal`, not `execute_code`. **Pro tip**: chain exports with `&&` in a single terminal call rather than relying on persistence.*
- **Foundry download via GitHub releases**: The `foundryup` init script (`curl -L https://foundry.paradigm.xyz/foundryup/install | bash`) downloads a 0-byte file on some restricted networks. The reliable method is direct GitHub release download:
  - Query the API for exact tag + asset names: `curl -sL https://api.github.com/repos/foundry-rs/foundry/releases/latest | python3 -c "import sys,json;d=json.load(sys.stdin);[print(a['name']) for a in d['assets']]"`
  - Assets follow pattern `foundry_v{VERSION}_linux_amd64.tar.gz` (with `v` prefix in tag, no `v` in filename). The `foundry_nightly_linux_amd64.tar.gz` path returns 404.
  - Download: `curl -sL "https://github.com/foundry-rs/foundry/releases/download/v1.7.1/foundry_v1.7.1_linux_amd64.tar.gz" -o /tmp/foundry.tar.gz`
  - Verify size with `ls -lh` — should be ~95MB. 9 bytes = 404 error page.
  - The tarball extracts binaries directly (no `bin/` subfolder). Symlink each to `/usr/local/bin/`:
    ```bash
    tar -xzf /tmp/foundry.tar.gz -C /usr/local/foundry
    ln -sf /usr/local/foundry/forge /usr/local/bin/forge
    ln -sf /usr/local/foundry/cast /usr/local/bin/cast
    ln -sf /usr/local/foundry/anvil /usr/local/bin/anvil
    ln -sf /usr/local/foundry/chisel /usr/local/bin/chisel
    ```
- **PEP 668 (Python)**: On newer systems, pip refuses global installs. Either:
  - Run inside a venv: `python3 -m venv ~/venv && source ~/venv/bin/activate`
  - Or force with `--break-system-packages` (use cautiously)
- **Empty Downloads**: Some release binaries may download as 0 bytes silently. Always verify file size with `ls -lh <file>` before executing.

## Verification

Run these commands to confirm successful setup:

```bash
# Check Go
go version

# Check Go tools
~/go/bin/subfinder --version
~/go/bin/httpx --version
~/go/bin/nuclei --version

# Check Python tools
slither --version

# Check Foundry (if installed)
forge --version
anvil --version
cast --version
```

Expected output: each should print version information without errors.
