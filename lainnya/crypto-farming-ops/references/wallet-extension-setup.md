# Wallet Extension Setup — Playwright + Xvfb

Load MetaMask and Rabby wallet extensions into Playwright Chromium on a headless VPS.
This makes `window.ethereum` available with `isMetaMask=true` and `isRabby=true`.

## Prerequisites

- Xvfb installed: `apt install xvfb`
- Playwright Chromium installed: `playwright install chromium`
- Extension files downloaded (see below)

## Download Extensions

### MetaMask (from GitHub releases)

```bash
mkdir -p /root/wallet-extensions
cd /root/wallet-extensions

# Get latest release URL
curl -sL "https://api.github.com/repos/MetaMask/metamask-extension/releases/latest" \
  | grep "metamask-chrome.*\.zip" | grep browser_download_url | head -1

# Download (v13.42.0 as of 2026-08)
curl -sL -o metamask-chrome.zip \
  "https://github.com/MetaMask/metamask-extension/releases/download/v13.42.0/metamask-chrome-13.42.0.zip"
mkdir -p metamask && unzip -qo metamask-chrome.zip -d metamask
```

### Rabby (from GitHub releases)

```bash
curl -sL -o rabby.zip \
  "https://github.com/RabbyHub/Rabby/releases/download/v0.94.2/Rabby_v0.94.2.zip"
mkdir -p rabby && unzip -qo rabby.zip -d rabby
```

### Phantom / OKX

Phantom and OKX do not publish Chrome extension builds on GitHub.
- Phantom: repo `phantom-labs/phantom-extension` requires build from source (npm + webpack)
- OKX: no public GitHub repo with releases
- Chrome Web Store direct CRX download is blocked by Google (returns 0 bytes or redirect)
- Alternative: use CRX downloader services or build from source

## Loading Extensions — Working Code

```python
import asyncio
from playwright.async_api import async_playwright

async def launch_with_wallets():
    async with async_playwright() as p:
        browser = await p.chromium.launch_persistent_context(
            user_data_dir="/tmp/browser-wallet",
            headless=False,  # CRITICAL: extensions require non-headless mode
            args=[
                "--disable-extensions-except=/root/wallet-extensions/metamask,/root/wallet-extensions/rabby",
                "--load-extension=/root/wallet-extensions/metamask,/root/wallet-extensions/rabby",
                "--no-sandbox",
                "--disable-setuid-sandbox",
                "--disable-dev-shm-usage",
            ],
        )

        await asyncio.sleep(5)  # Wait for extensions to initialize

        # Verify service workers loaded
        sw = browser.service_workers if hasattr(browser, "service_workers") else []
        print(f"Service workers: {len(sw)}")
        for w in sw:
            print(f"  SW: {w.url}")

        # Test on a real page
        page = await browser.new_page()
        await page.goto("https://example.com", wait_until="domcontentloaded")
        await asyncio.sleep(2)

        has_eth = await page.evaluate("typeof window.ethereum !== 'undefined'")
        is_mm = await page.evaluate("window.ethereum.isMetaMask")
        is_rabby = await page.evaluate("window.ethereum.isRabby || false")
        print(f"ethereum: {has_eth}, MetaMask: {is_mm}, Rabby: {is_rabby}")

        await browser.close()

# CRITICAL: must run Xvfb before launching browser
# Xvfb :99 -screen 0 1280x720x24 &
# export DISPLAY=:99
asyncio.run(launch_with_wallets())
```

## Launch Sequence (Shell)

```bash
# 1. Start Xvfb
Xvfb :99 -screen 0 1280x720x24 &
export DISPLAY=:99

# 2. Run Python script (in background or foreground)
python3 your_script.py
```

## Extension IDs

Once loaded, extensions get stable IDs based on their public key:
- MetaMask: `chrome-extension://mikdnjlflcmobiopbkojiiibcpdefkmi/`
- Rabby: `chrome-extension://apibddjkgonoceeblgnjpckjkagpnljj/`

## What Works

- ✅ `window.ethereum` is available on all pages
- ✅ `isMetaMask=true`, `isRabby=true`
- ✅ Service workers load and run
- ✅ Can detect wallet presence on dApp pages
- ✅ Can interact with `window.ethereum.request()` for read-only calls

## What Doesn't Work (Yet)

- ❌ OpenSea eligibility check still fails — server-side signature verification rejects
  fake `personal_sign` responses even with real PK signing via `page.expose_function`
- ❌ MetaMask mnemonic import succeeds (textarea filled) BUT OpenSea still reports
  `"CONNECT FAILED"` — the MetaMask connection popup is not detected/handled
- ❌ Password fields do NOT appear after SRP fill — need to click a submit button first
  (unconfirmed which button — likely "Import" or "Restore")
- ❌ `chrome://extensions` page is not accessible via Playwright (`net::ERR_INVALID_URL`)
- ❌ Headless=True does NOT load extensions — must use `headless=False` + Xvfb
- ❌ MetaMask v13 does NOT support direct private key import during onboarding —
  must use mnemonic (12-word seed phrase). PK import only available post-onboarding
  via "Add account" → "Import account"

## Next Steps for Full dApp Automation

To actually connect wallets and sign transactions:
1. Automate MetaMask onboarding UI (click "Import wallet", enter seed phrase)
2. Or use MetaMask's `chrome.storage` API to inject wallet state directly
3. Or use `playwright-metamask` npm package (if compatible with current MetaMask version)
4. Once wallet is imported, `eth_requestAccounts` will return real addresses
