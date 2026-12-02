# Hermes Messaging Gateway Setup & Troubleshooting

## When to use
- User wants to connect Hermes to Telegram / Discord / Slack / WhatsApp / etc.
- `hermes gateway status` shows "not running", or `hermes gateway run` hangs at "Connecting to <platform>".
- User is editing `~/.hermes/.env` to add platform credentials.
- NOTE: the bundled `hermes-agent` skill covers the general gateway CLI; this skill holds the *pitfalls and debugging paths* the bundled docs omit. They overlap by design — this one is editable, `hermes-agent` is not.

## Core flow
1. Check state: `hermes gateway status`; confirm credentials exist in `.env` (grep only the **key names**, never print secret values).
2. Secrets go in `~/.hermes/.env` ONLY (never `config.yaml`). Settings go in `config.yaml` via `hermes config set`.
3. Telegram minimum: `TELEGRAM_BOT_TOKEN` (from @BotFather) + `TELEGRAM_ALLOWED_USERS` (your chat ID, comma-separated).
4. Run in foreground first to watch logs: `hermes gateway run`. If stable, install as a service: `hermes gateway install` (or `sudo hermes gateway install --system`).
5. Default = long-polling (no public domain/URL needed). Setting `TELEGRAM_WEBHOOK_URL` switches to webhook mode (needs an HTTPS endpoint).

## CRITICAL pitfall: `.env` is a PROTECTED file
- The `patch` and `write_file` tools are **DENIED** on `~/.hermes/.env` ("Write denied: protected system/credential file").
- The agent CANNOT edit `.env` programmatically. Do NOT waste turns trying to patch it.
- Instead: guide the user to edit it themselves (`nano ~/.hermes/.env`), or ask them to paste the secret and give exact line-by-line edit instructions. The **terminal** tool can read it (search_files is blocked, but `grep`/`cat` via terminal work), but the agent's file-editing tools cannot write it.

## Telegram gateway hangs at "Connecting to Telegram"
Symptom: log shows
```
[Telegram] Discovering Telegram API fallback IPs via DNS-over-HTTPS…
[Telegram] Connecting to Telegram (attempt 1/8)…
```
and never progresses (observed hang >130s, no retry advance).

Likely cause: the DNS-over-HTTPS fallback IP discovery is hanging on the host's network.
Candidate fix (**UNVERIFIED in-session** — confirm by re-running `hermes gateway run`):
add to `.env`:
```
TELEGRAM_DISABLE_FALLBACK_IPS=true
```
This skips the DoH fallback and connects directly to api.telegram.org (which works normally — HTTP 302 reachable, bot token valid via getMe).

Full diagnosis transcript + source-discovered env knobs: `references/telegram-hang.md`.

## Common env-var typos
- `TELEGRAM_ALLOWED_USERS` (plural) — NOT `TELEGRAM_ALLOWED_USER`. A single missing `S` means the allow-list is silently ignored (gateway reads the correct key, yours is dead).
- Active vs commented: `grep -E "^TELEGRAM" ~/.hermes/.env` shows only active (non-`#`) lines. Template lines in `.env` start with `#` and do nothing until uncommented + filled.

## Verification recipe (secret-safe)
```bash
# token validity — prints HTTP 200 if good, does NOT print the token
TOK=$(grep -oE "^TELEGRAM_BOT_TOKEN=.+" ~/.hermes/.env | sed 's/^TELEGRAM_BOT_TOKEN=//' | tr -d '[:space:]')
curl -sS -o /dev/null -w "getMe HTTP %{http_code}\n" "https://api.telegram.org/bot$TOK/getMe"
# host reachability
curl -sS -o /dev/null -w "HTTP %{http_code}\n" https://api.telegram.org
```
- If `getMe` → 200 but gateway still hangs → it's a connection-layer/bootstrap issue (see hang above), NOT a bad token.

## Killing a hung gateway
`hermes gateway run` can ignore Ctrl+C under some wrappers. Target PIDs directly:
```bash
ps aux | grep "[h]ermes gateway run" | awk '{print $2}' | xargs -r kill -9
```
WARNING: a bare `pkill -f "hermes gateway run"` can match and kill the agent's OWN command line (pattern self-match). Prefer explicit PID targeting.
