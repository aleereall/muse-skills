# Telegram Gateway env vars (verified from adapter.py)

## Data keys — bare `TELEGRAM_` prefix, go in `~/.hermes/.env`
| Var | Purpose |
|---|---|
| `TELEGRAM_BOT_TOKEN` | Bot token from @BotFather (REQUIRED) |
| `TELEGRAM_ALLOWED_USERS` | Comma-separated numeric chat IDs allowed to use the bot |
| `TELEGRAM_ALLOWED_CHATS` | Chat IDs allowed (alt scoping) |
| `TELEGRAM_ALLOW_ALL_USERS` | Allow everyone (unsafe) |
| `TELEGRAM_FALLBACK_IPS` | Comma-separated static IPs; when set, skips DoH discovery |
| `TELEGRAM_HOME_CHANNEL` | Default chat/channel for cron delivery (`-100...`) |
| `TELEGRAM_HOME_CHANNEL_NAME` | Display name for home channel |
| `TELEGRAM_CRON_THREAD_ID` | Forum topic ID for cron deliveries |
| `TELEGRAM_WEBHOOK_URL` | Enables webhook mode (needs public HTTPS); else long-polling |

## Tuning flags — MUST use `HERMES_TELEGRAM_` prefix
| Var | Default | Effect |
|---|---|---|
| `HERMES_TELEGRAM_DISABLE_FALLBACK_IPS` | (off) | `true` → skip fallback-IP transport branch |
| `HERMES_TELEGRAM_HTTP_CONNECT_TIMEOUT` | 10.0s | httpx connect timeout |
| `HERMES_TELEGRAM_INIT_TIMEOUT` | 30.0s | per-attempt `initialize()` timeout (8 attempts) |

WARNING: `TELEGRAM_DISABLE_FALLBACK_IPS` (no HERMES_ prefix) is silently ignored.

## Verified facts
- `149.154.167.220` and `149.154.166.110` are reachable on :443 (seed fallback IPs).
- DoH discovery log line: "Discovering Telegram API fallback IPs via DNS-over-HTTPS…"
  appears ONLY when `fallback_ips` is empty. Setting `TELEGRAM_FALLBACK_IPS` removes it.
- Token validation via venv PTB works (<1s) even when the gateway hangs at initialize().
- Hermes venv python: `/usr/local/lib/hermes-agent/venv/bin/python` (has httpx 0.28, PTB).
