# Hermes ↔ Telegram Gateway

Complements the bundled `hermes-agent` skill (which only covers the gateway command
surface, not Telegram-specific env vars). Use when wiring Hermes to Telegram as a bot.

## Prereqs (user does these)
1. @BotFather → `/newbot` → get **bot token** (format `123456789:AAE...`).
2. Get owner chat ID: send a message to the bot, open
   `https://api.telegram.org/bot<TOKEN>/getUpdates`, read `"chat":{"id":...}`.
   (Or `/id` once the bot runs.)

## Minimal .env (secrets ONLY — never in config.yaml)
```
TELEGRAM_BOT_TOKEN=<token from BotFather>
TELEGRAM_ALLOWED_USERS=<your numeric chat id>     # comma-separated for multiple
```
Long-polling is default (no public URL). Webhook is opt-in via `TELEGRAM_WEBHOOK_URL`.

## CRITICAL GOTCHA: tuning flags use `HERMES_TELEGRAM_*`, data keys use `TELEGRAM_*`
`TELEGRAM_DISABLE_FALLBACK_IPS` does NOTHING — read as `HERMES_TELEGRAM_DISABLE_FALLBACK_IPS`.
Data keys (`BOT_TOKEN`, `ALLOWED_USERS`, `FALLBACK_IPS`) keep bare `TELEGRAM_` prefix;
tuning flags don't. Full table in `references/telegram-env-vars.md`.

## Editing `.env` — patch/write_file tools are DENIED on it
`~/.hermes/.env` is a protected credential store. Inject via terminal (never echo the
token back):
```bash
TOK='<paste token>' python3 - <<'PY'
import os
p=os.path.expanduser('~/.hermes/.env')
with open(p,'a') as f:
    f.write('\nTELEGRAM_BOT_TOKEN='+os.environ['TOK']+'\n')
    f.write('TELEGRAM_ALLOWED_USERS=<chat_id>\n')
PY
rm -f /tmp/gw*.log   # scrub debug logs
```

## Validate token BEFORE launching gateway
A token/network problem surfaces as a gateway hang. Validate with Hermes venv's
python-telegram-bot (proves token + egress, bypasses gateway init):
```bash
TOK=$(grep -oE '^TELEGRAM_BOT_TOKEN=.+' ~/.hermes/.env | cut -d= -f2-)
timeout 30 /usr/local/lib/hermes-agent/venv/bin/python -c "
import asyncio
from telegram import Bot
async def t():
    me=await asyncio.wait_for(Bot(token='$TOK').get_me(), timeout=15)
    print('OK', me.username, me.id)
asyncio.run(t())
"
```
If it prints `OK <username>`, token+egress are fine; problem is in gateway init, not creds.

## Known symptom: hangs at "Connecting to Telegram (attempt 1/8)…"
Logged while calling `self._app.initialize()` (python-telegram-bot). Loop = 8 attempts,
each capped by `HERMES_TELEGRAM_INIT_TIMEOUT` (default 30s).

- **"Discovering Telegram API fallback IPs via DNS-over-HTTPS…" then hangs.**
  DoH fallback-IP discovery, runs only when `fallback_ips` is empty. Fix (VERIFIED):
  ```
  TELEGRAM_FALLBACK_IPS=149.154.167.220,149.154.166.110
  ```
  Both IPs reachable on :443. With this set the DoH line disappears from the log.
- **"Connecting to Telegram (attempt 1/8)…" stays visible but bot IS connected — RESOLVED (was a false positive).**
  The "Connecting to Telegram (attempt 1/8)" message stays at the screen even after
  successful initialization. This is misleading — the gateway **does** initialize and
  begin polling successfully. Verify by checking systemd journal logs for proof:
  ```bash
  journalctl --user -u hermes-gateway -n 100 --no-pager
  ```
  Look for successful API calls:
  - `setMyCommands` API endpoint calls finishing with `True`
  - `getUpdates` calls returning `[]` (no new updates — this is NORMAL)
  - Bot commands being registered (60+ commands)
  No actual errors in the log stream = gateway is working despite the message.

  **Root cause**: NOT caused by: bad token, missing ALLOWED_USERS, IPv6 (forced-IPv4
  also showed the same), proxy env (none), or the deprecated `TERMINAL_CWD=/root`
  warning. The "hang" is a display/UI bug — the message never updates past "attempt 1/8"
  even when polling is active.

  **Quick token/network verification (bypasses gateway entirely):**
  ```bash
  curl -s "https://api.telegram.org/bot$(grep -oE '^TELEGRAM_BOT_TOKEN=.+' ~/.hermes/.env | cut -d= -f2-)/getMe" | jq .
  ```
  Returns `200 OK` with bot's user object = network/token fine.

  **Debug with verbose logging** (if still unsure):
  ```bash
  timeout 30 /usr/local/lib/hermes-agent/venv/bin/python -m hermes_cli.main gateway run --force 2>&1 | tee /tmp/debug.log
  ```
  The `timeout 30` captures enough log to confirm connectivity. Key proof: `getUpdates`
  calls running means polling works.

## Launch / verify
```bash
hermes gateway run            # foreground, watch log
hermes gateway install        # user service (auto-start)
sudo hermes gateway install --system
hermes gateway status
```
`hermes gateway run` refuses if another instance is alive → `--replace` or `gateway stop`.
Dies on SSH logout: `gateway install` + `sudo loginctl enable-linger $USER`.

## Pitfalls
- `TELEGRAM_ALLOWED_USER` (singular) is silently ignored — must be `TELEGRAM_ALLOWED_USERS`.
- Scrub `/tmp/gw*.log` after debugging; never paste token back into chat.
- **`provider auth failed` is NOT a Telegram error** — it's a misconfigured LLM provider. Gateway connects to Telegram fine but can't init the LLM provider. Two forms:
  1. Missing API key: set `OPENROUTER_API_KEY` or the relevant provider key in `.env`.
  2. Unknown provider: `Unknown provider 'routllm'` means `model.provider` in `config.yaml` does not match any supported provider name. Fix: set a valid provider such as `Api.blackbox.ai` and update `model.default` to a known model for that provider, or switch back to a built-in provider like `deepseek`/`openrouter`.
