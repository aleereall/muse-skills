# MetaMask v13 Onboarding Flow — Playwright UI Automation

MetaMask v13.42.0 onboarding steps discovered via Playwright + Xvfb debugging.
These are the EXACT button texts and sequence needed to import a wallet via mnemonic.

## Onboarding Sequence (Confirmed via Playwright)

1. **Language select** — page shows a `<select>` dropdown with many languages.
   Default is English. No need to change — just proceed.

2. **Two buttons visible:**
   - `"Create a new wallet"`
   - `"I have an existing wallet"` ← CLICK THIS

3. **Four buttons appear:**
   - `"Sign in with Google"`
   - `"Sign in with Apple"`
   - `"Sign in with Telegram"`
   - `"Import using Secret Recovery Phrase"` ← CLICK THIS

4. **SRP input form appears:**
   - **1 textarea** (NOT multiple inputs) — paste entire 12/24 word mnemonic
   - **0 password fields** at this stage
   - Fill the textarea with the mnemonic string

5. **After filling SRP, a password creation step should appear:**
   - 2 password inputs (`type="password"`) — create + confirm
   - 1 checkbox — terms acceptance
   - Button: `"Import"` or `"Restore"` or `"Confirm"`

6. **Final step:**
   - Button: `"Done"` / `"All done"` / `"Got it"` / `"Skip"`

## What Was Confirmed

- ✅ `"I have an existing wallet"` button — clicked successfully
- ✅ `"Import using Secret Recovery Phrase"` button — clicked successfully
- ✅ Textarea found and filled with mnemonic — `Textareas: 1, Inputs: 0`
- ✅ `MetaMask setup: ✅` returned True (import appeared to succeed)

## What Was NOT Confirmed (Unresolved)

- ❌ Password fields did NOT appear after SRP fill (`Password fields: 0`)
  - This may be because the "Import" button was not clicked yet
  - Or MetaMask v13 skips password for SRP import
- ❌ OpenSea eligibility check still returned `"CONNECT FAILED"` even after
  MetaMask reported setup success
- ❌ The MetaMask popup for OpenSea connection was not detected/handled

## Key Insight

The onboarding flow uses `"I have an existing wallet"` → `"Import using Secret
Recovery Phrase"` — NOT `"Import wallet"` or `"Get started"`. Previous script
versions searched for the wrong button text and failed.

## wallets.txt Format

The wallets file has 4 columns: `no,address,private_key,mnemonic`
- The **mnemonic** column is needed for MetaMask import (not private_key)
- MetaMask v13 does NOT support direct private key import during onboarding
- Private key import is only available AFTER onboarding via "Add account" →
  "Import account" in the account menu

## Xvfb Gotcha

When running multiple iterations in background processes, Xvfb may already be
running from a previous iteration. Symptoms:
```
_XSERVTransSocketUNIXCreateListener: ...SocketCreateListener() failed
Fatal server error: Cannot establish any listening sockets
```
Fix: `rm -f /tmp/.X99-lock` before starting Xvfb, or check if already running
with `pgrep Xvfb` and reuse the existing display.
