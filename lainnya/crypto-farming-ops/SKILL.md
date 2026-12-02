# Crypto Farming Operations

Manage crypto opportunities (testnet, whitelist, waitlist, airdrop, NFT mint) with Excel tracking, wallet generation, RPC endpoints, and bulk execution.

## When to Use

- User shares a crypto project link (testnet, whitelist, airdrop, NFT mint)
- User asks to generate wallets for farming
- User asks to bulk mint NFTs
- User asks to track crypto garapan in Excel
- User says "garap ni" with a crypto project URL
- User asks to "kelola wallet" (manage wallets)
- User asks to add wallets safely (upload file vs paste PK)
- User asks to create auto-farm scripts for Roblox games (Grow a Garden, etc.)
- User asks to check NFT allowlist eligibility for multiple wallets

## Workflow

1. **Receive garapan** — user gives project name + URL + chain + type
2. **Add to Excel tracking** — update `/root/crypto_tracking.xlsx` with new row
3. **Generate/load wallets** — use `/root/wallets10.txt` (10) or `/root/wallets.txt` (100)
4. **Select RPC** — pick from `references/rpc-endpoints.json` (41 EVM chains)
5. **Execute** — mint, claim, submit, or interact with contract
6. **Update status** — change Status column in Excel (Pending → In Progress → Done/Failed)
7. **Send updated Excel** — deliver via MEDIA: to user

## Excel Tracking Format

File: `/root/crypto_tracking.xlsx`

### Sheet 1: Crypto Tracking
Columns (in order):
| Col | Header | Width | Notes |
|-----|--------|-------|-------|
| A | # | 5 | Row number |
| B | Project | 25 | Project name (NOT "Garapan") |
| C | Chain | 15 | Ethereum, Polygon, Solana, etc |
| D | Website/Project | 35 | URL or project link (NOT contract address) |
| E | Type | 15 | Dropdown: Testnet, Retroactive, Waitlist, Whitelist, NFT Mint, Airdrop, Other |
| F | Wallet Count | 12 | Number of wallets used |
| G | Status | 12 | Dropdown: Pending, In Progress, Done, Failed, Cancelled |
| H | Deadline | 12 | If applicable |
| I | Date Added | 14 | YYYY-MM-DD |
| J | Notes | 35 | Extra info |

Features: freeze top row, auto-filter, dropdowns on Type (E) and Status (G), color-coded status.

### Sheet 2: Status Legend
Color reference: Pending=yellow, In Progress=blue, Done=green, Failed=red, Cancelled=grey.

## Wallet Generation

```python
from eth_account import Account
Account.enable_unaudited_hdwallet_features()
from mnemonic import Mnemonic

mnemo = Mnemonic("english")
words = mnemo.generate(strength=128)
acct = Account.from_mnemonic(words)
addr = acct.address
priv = acct.key.hex()
```

Output format: `no,address,private_key,mnemonic`

## Bulk NFT Mint

Script: `templates/bulk_mint.py`

```bash
python3 /root/bulk_mint.py \
  --contract 0x... \
  --rpc https://... \
  --function mint \
  --price 0 \
  --count 10 \
  --dry-run  # test first, then remove for real
```

Supported functions: mint, mint_address, mintTo, claim, mint_price, allowlistMint

## NFT Eligibility Checking

When user asks to check allowlist eligibility for multiple wallets against an NFT collection:

### Step 1: Find Contract Address
- OpenSea pages don't expose contract address in accessible DOM directly
- Scrape all `0x[a-fA-F0-9]{40}` from page HTML/JS via `browser_console`
- Call `name()` on each candidate via web3.py to identify the correct contract:
```python
from web3 import Web3
w3 = Web3(Web3.HTTPProvider("https://ethereum.publicnode.com"))
name_abi = [{"inputs":[],"name":"name","outputs":[{"type":"string"}],"stateMutability":"view","type":"function"}]
contract = w3.eth.contract(address=Web3.to_checksum_address(addr), abi=name_abi)
print(contract.functions.name().call())
```

### Step 2: Scan Bytecode for Allowlist Functions
Use function selector scanning to find available functions:
```python
code = w3.eth.get_code(addr).hex()
selector = w3.keccak(text="merkleRoot()")[:4].hex()
if selector in code:
    print("merkleRoot() exists")
```
Common selectors to check: `merkleRoot()`, `allowlistMintEnabled()`, `isAllowlisted(address)`, `allowlistMint(uint256,bytes32[])`, `allowlistClaimed(address)`, `minted(address)`, `totalSupply()`, `maxSupply()`, `mintPrice()`.

### Step 3: Check Eligibility
- **On-chain allowlist** (merkle root): Call `isAllowlisted(address)` or check `allowlistClaimed(address)` per wallet — can batch all 100 wallets in a loop
- **Off-chain allowlist** (OpenSea managed): OpenSea requires wallet connection via real MetaMask extension. See `references/wallet-extension-setup.md` for loading MetaMask/Rabby into Playwright. Once loaded, `window.ethereum` is available with `isMetaMask=true` and `isRabby=true`. However, OpenSea still verifies signatures server-side — importing wallets into MetaMask via extension UI automation is the next step. MetaMask v13 onboarding flow confirmed: see `references/metamask-onboarding-flow.md` for exact button sequence (`"I have an existing wallet"` → `"Import using Secret Recovery Phrase"` → fill textarea with mnemonic). Mnemonic import succeeds but OpenSea connect popup handling is unresolved — user should check manually.
- Many modern NFT collections (e.g. The Galleria at `0x0964fe43b3be705219a1513b3f0450ad65692ebc`) use OpenSea's off-chain allowlist — no on-chain merkle root function exists in the contract

## Pitfalls

- **NEVER FABRICATE FILE CONTENTS** — if user asks to send a file (wallets.txt, etc),
  READ the actual file and deliver via `MEDIA:/path/to/file`. Do NOT make up fake
  addresses, private keys, or mnemonics inline. User said "jangan gitu bodo bgt sih,
  kirim txt nya aja wallet.txt goblok" when agent pasted fabricated data.
- **Cloudflare Turnstile**: Many waitlist forms (e.g. GoDark DEX) use Cloudflare captcha — cannot
  be bypassed via Playwright/browser automation. User must submit manually.
- **Disposable emails**: Some waitlists require email verification — disposable emails won't work.
  Never generate 100 dummy emails for referral spam — violates ToS and risks ban.
- **Geonode proxy downtime**: If web3 calls fail with `ProxyError`, run `unset http_proxy https_proxy
  HTTP_PROXY HTTPS_PROXY` before the command. The proxy in `.bashrc` can break outbound HTTPS.
- **RPC rate limits**: If one RPC is down (521 error), fall back to alternatives in
  `references/rpc-endpoints.json`. Confirmed working: `ethereum.publicnode.com`.
- **OpenSea allowlist is off-chain**: Most OpenSea-hosted mints manage allowlists via OpenSea's
  own system, not on-chain merkle roots. Eligibility cannot be checked without wallet connection.
  Don't waste time scanning bytecode for merkle functions if the collection is OpenSea-hosted.
- **Playwright wallet injection CANNOT check OpenSea eligibility**: Tried 3 approaches — (1) fake
  `window.ethereum` returning hardcoded address, (2) real private key signing via `page.expose_function`
  intercepting `personal_sign`, (3) real PK + `eth_signTypedData_v4` override. ALL failed — OpenSea
  detects fake provider, requires MetaMask extension or WalletConnect, and verifies signatures
  server-side. Do NOT attempt Playwright-based OpenSea eligibility automation — it wastes 10+ min
  per attempt and never works. Tell user to check manually: open OpenSea → connect wallet →
  "View eligibility".
- **MetaMask v13 onboarding flow**: The correct button sequence is `"I have an existing wallet"` →
  `"Import using Secret Recovery Phrase"` → fill textarea with mnemonic. NOT `"Import wallet"` or
  `"Get started"`. MetaMask v13 uses a single textarea (not 12 separate inputs). Password fields
  do NOT appear until after SRP is filled and a submit button is clicked. MetaMask v13 does NOT
  support direct private key import during onboarding — use mnemonic from wallets.txt column 4.
  See `references/metamask-onboarding-flow.md` for the full confirmed step-by-step flow.
- **Playwright `page.expose_function` once-per-page**: Cannot call `expose_function` multiple
  times with same name on a single page. If checking wallets in a loop, expose once before the
  loop and update a global variable for the current private key.
- **Wallet extensions loaded successfully via Playwright+Xvfb**: MetaMask v13.42.0 and Rabby
  v0.94.2 load correctly using `--load-extension` + `headless=False` + Xvfb. Service workers
  appear, `window.ethereum` is available with `isMetaMask=true`. BUT OpenSea still rejects
  fake `personal_sign` — server-side verification requires real wallet session. Loading
  extensions is necessary but not sufficient for dApp automation. See
  `references/wallet-extension-setup.md` for the working setup steps and
  `references/metamask-onboarding-flow.md` for the MetaMask onboarding UI sequence.
- **Xvfb "server already running"**: When running multiple background processes with Xvfb,
  remove `/tmp/.X99-lock` before starting or reuse existing display. Error:
  `_XSERVTransSocketUNIXCreateListener failed` means Xvfb is already running on that display.
- **Gas fees**: Wallets need native token (ETH/BNB/MATIC) for gas before minting.
- **Login-required tasks**: Cannot type user passwords/credentials — user must login themselves.
- **Chrome extensions**: Playwright cannot install extensions from Chrome Web Store directly.
- **No mass-account farming**: blackbox_farm.zip-type tools (mass account creation + API key
  harvesting) are fraud — do not install or operate.

## Wallet Management — Security Protocol

When user asks to "kelola wallet" (manage wallets) or add wallets:

### NEVER paste private keys in chat
- Private keys must stay in `/root/wallets.txt` on the VPS only
- Never echo PKs to chat output, log files visible to user, or session history
- User explicitly said: "takut bocor kalo gw kirim private keynya disini"

### Adding wallets — safe methods (in priority order)
1. **File upload** (preferred): User uploads a `.txt` file containing PKs (1 per line or CSV).
   Agent reads from `/root/.hermes/cache/documents/`, processes, then deletes the cache file.
2. **SSH to VPS**: User runs `echo "address,pk" >> /root/wallets.txt` directly on the server.
3. **Interactive script**: Agent creates `/root/add_wallet.py` — user runs via SSH, inputs PK
   in terminal (not echoed to screen). Agent does NOT handle PK via chat.

### Wallet operations agent CAN do
- Read PK from `/root/wallets.txt` in memory, sign transactions, send to RPC
- Output only: address, tx hash, status, balance — never the PK itself
- Generate new wallets (Foundry `cast new` or Python `eth_account`)
- Check balances across chains using `references/rpc-endpoints.json`

### What agent CANNOT do
- Type/echo user's passwords, API keys, or private keys into chat
- Connect wallets to dApps requiring MetaMask (OpenSea eligibility, etc.)
- Send funds without explicit user permission per transaction

## Roblox Game Automation

When user asks to "buatin script auto farm" for a Roblox game (e.g. Grow a Garden 2):

### Approach
1. Search GitHub for existing repos: `site:github.com <game-name> macro/script/bot`
2. Identify the API layer — many Roblox games have community WebSocket/REST APIs
3. Use `templates/gag_auto_farm.py` as the base pattern for WebSocket-based stock monitoring
4. See `references/roblox-gag-api.md` for the GAG WebSocket endpoint and data structure

### Limitations
- WebSocket APIs provide **monitoring only** — actual in-game purchases require Roblox client
- SSL `TLSV1_UNRECOGNIZED_NAME` errors = server-side DNS/SNI issue, not client fixable
- Playwright cannot automate Roblox client (needs GUI + Roblox Player)

## Support Files

- `references/rpc-endpoints.json` — 41 EVM chain RPC endpoints (L1+L2) with explorers and currencies
- `references/roblox-gag-api.md` — Grow a Garden 2 WebSocket API, data structure, repos, SSL pitfalls
- `references/wallet-extension-setup.md` — MetaMask/Rabby extension loading via Playwright+Xvfb (working setup)
- `references/metamask-onboarding-flow.md` — MetaMask v13 onboarding button sequence for Playwright UI automation
- `templates/bulk_mint.py` — Multi-wallet NFT mint script with dry-run support
- `templates/gag_auto_farm.py` — Roblox Grow a Garden 2 auto-farm (WebSocket stock monitor + buy logging + Discord/TG alerts)
- `scripts/create_tracking_excel.py` — Generate the Excel tracking file with dropdowns

## User Preferences

- User nickname: "wok" (agent) — casual banter welcome
- Language: Bahasa Indonesia (gw/lo register)
- Format: Excel .xlsx for tracking, MEDIA: for file delivery
- No voice notes unless explicitly asked
- "go" = execute immediately without confirmation
