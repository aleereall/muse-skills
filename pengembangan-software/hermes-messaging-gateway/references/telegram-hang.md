# Telegram Gateway Hang — Diagnosis & Candidate Fix

## Observed symptom (2026-08-08, Hermes v0.20.0)
`hermes gateway run` starts but freezes forever at:
```
WARNING hermes_plugins.telegram_platform.adapter: [Telegram] Discovering Telegram API fallback IPs via DNS-over-HTTPS…
WARNING hermes_plugins.telegram_platform.adapter: [Telegram] Connecting to Telegram (attempt 1/8)…
```
No retry advance, no error, for >130s. Process count stays at 2.

## What was verified (network IS fine)
- DNS: `getent hosts api.telegram.org` → resolves (IPv6 `2001:67c:4e8:f004::9`).
- HTTPS to host: `curl https://api.telegram.org` → HTTP 302 (fast, <1s).
- IPv6: `curl -6 https://api.telegram.org` → HTTP 302 (IPv6 works too).
- Bot token valid: `curl https://api.telegram.org/bot<TOKEN>/getMe` → HTTP 200.
- TCP/443 to DC `149.154.167.50` → OPEN.

Conclusion: the hang is in the adapter's bootstrap (DoH fallback discovery), NOT the network and NOT the token.

## Candidate fix (UNVERIFIED — confirm by re-running)
Add to `~/.hermes/.env`:
```
TELEGRAM_DISABLE_FALLBACK_IPS=true
```
Hypothesis: skips the DNS-over-HTTPS fallback IP discovery that is hanging, connecting directly to api.telegram.org. After adding, run `hermes gateway run` again and watch for it to leave "Connecting…" and register the bot.

## Env knobs discovered in source (/usr/local/lib/hermes-agent)
Relevant Telegram adapter variables (grep of source — names only):
- `TELEGRAM_DISABLE_FALLBACK_IPS` — disables DoH fallback IP discovery (likely the lever above).
- `TELEGRAM_FALLBACK_IPS` — override fallback IP list.
- `TELEGRAM_API_HOST` / `TELEGRAM_API` — API endpoint override.
- `TELEGRAM_HTTP_CONNECT_TIMEOUT`, `TELEGRAM_CONNECT_TIMEOUT_SECS_DEFAULT` — connection timeouts.
- `TELEGRAM_ALLOW_ALL_USERS`, `TELEGRAM_ALLOWED_USERS`, `TELEGRAM_ALLOWED_CHATS`, `TELEGRAM_ALLOWED_TOPICS` — access control.

## Kill a hung gateway safely
`pkill -f "hermes gateway run"` can match the agent's OWN command line and self-terminate. Use explicit PIDs:
```bash
ps aux | grep "[h]ermes gateway run" | awk '{print $2}' | xargs -r kill -9
```
