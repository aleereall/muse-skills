# 9Router — Local AI Router Gateway

9Router is an OpenAI-compatible local proxy that routes requests to 60+ AI providers through one endpoint. Useful for bug bounty agents that need multi-provider fallback without managing multiple API keys in Hermes config.

## Installation

```bash
npm install -g 9router
```

## Running

9Router requires a PTY (interactive terminal). In Hermes, use:

```bash
# Background + PTY mode (survives across tool calls)
terminal(command="9router", background=true, pty=true)
```

Plain `9router &` without PTY will fail with "can't access tty; job control turned off".

The server starts on `http://localhost:20128` with:
- **Endpoint**: `http://localhost:20128/v1`
- **Dashboard**: `http://localhost:20128/dashboard`
- **400+ models** from 60+ providers (GLM, Kimi, DeepSeek, Claude, GPT, Grok, Gemini, etc.)

## Verifying

```bash
# Wait for startup, then list models
sleep 5 && curl -s http://localhost:20128/v1/models | python3 -c "import sys,json;[print(m['id']) for m in json.load(sys.stdin)['data']]"
```

## Network Exposure Warning

By default 9Router binds to `0.0.0.0` (all interfaces). It will print:
`⚠ Network-exposed: reachable at http://<SERVER_IP>:20128`

For local-only: `9router --host 127.0.0.1`

## Using with Hermes

You can point Hermes at 9Router as a custom provider:

```bash
hermes config set model.default "glm/glm-5.2"
hermes config set model.base_url "http://localhost:20128/v1"
```

The `/v1/models` endpoint is open (no auth needed to list models), but `/v1/chat/completions` requires auth:

```bash
# List models — works without auth
curl -s http://localhost:20128/v1/models

# Chat completions — REQUIRES auth
curl http://localhost:20128/v1/chat/completions \
  -H "Authorization: Bearer <key>" \
  -H "Content-Type: application/json" \
  -d '{"model":"glm/glm-5.2","messages":[{"role":"user","content":"Hello"}]}'
```

9Router stores a `cli-secret` in `~/.9router/auth/cli-secret`, but using it as a Bearer token returns "Invalid API key". **You do NOT need the dashboard.** Two paths to working chat:

1. **SQLite injection (no browser needed)** — See `references/9router-sqlite-injection.md`. Inject provider API key into `providerConnections` table + create a Bearer key in `apiKeys` table + restart 9Router. Fully scriptable from terminal.
2. **Dashboard** — Open `http://localhost:20128/dashboard` in a browser and add providers via UI. Inaccessible from remote VPS without SSH tunnel or `0.0.0.0` bind.

## Gemini-Specific Setup (Google AI Studio)

Gemini API keys from Google AI Studio are verified working with 9Router:

1. Get key from https://aistudio.google.com/apikey (login with Google, click "Create API Key")
2. Key format: `AIzaSy...` or `AQ.Ab8...`
3. Verify: `curl -s "https://generativelanguage.googleapis.com/v1beta/models?key=YOUR_KEY"`
4. Available models: gemini-2.5-pro, gemini-3-pro-preview, gemini-3.6-flash, gemini-3.5-flash, gemini-3.1-pro-preview
5. Note: `gemini-2.5-flash` is deprecated (returns 404) — use `gemini-3.6-flash` or newer
6. Inject into 9Router DB (see `references/9router-sqlite-injection.md`)
7. Test: `curl -s http://localhost:20128/v1/chat/completions -H "Authorization: Bearer sk-9router-local" -H "Content-Type: application/json" -d '{"model":"gemini/gemini-3.6-flash","messages":[{"role":"user","content":"Hello"}],"max_tokens":50}'`

## Hermes Integration (custom_providers)

9Router must be registered as a `custom_providers` list entry in `~/.hermes/config.yaml` for Hermes to recognize it:

```yaml
custom_providers:
  - name: 9Router
    base_url: http://localhost:20128/v1
    key_env: HERMES_9ROUTER_KEY
    model: gemini/gemini-3.6-flash
    api_mode: chat_completions
    models:
      - gemini/gemini-3.6-flash
      - gemini/gemini-3.5-flash
```

Then set the env var: `export HERMES_9ROUTER_KEY="sk-9router-local"`

> ⚠️ `hermes config set custom_providers.X` does NOT work — `custom_providers` is a list, not a dict. Use a Python YAML script to insert/modify entries (see `references/provider-config-workflows.md`).

## Free Providers Available

9Router includes 8 free-forever providers:
- `if/` → iFlow (unlimited)
- `kgw/` → Kilo (free, includes nemotron)
- `bzl/auto:free` → free auto-routing
- `cloudflare-ai/` → Cloudflare AI models

## Pitfalls

- **PTY required**: 9Router's interactive menu needs a TTY. Without `pty=true`, it exits immediately.
- **No `--version` flag**: Running `9router --version` hangs (starts the server instead). Use `9router --help` or just check if the process is running.
- **Process management**: Use `process(action="poll")` to check if the 9Router process is still alive after launch.
- **Dashboard setup**: To add API keys for paid providers, open `http://localhost:20128/dashboard` in a browser. 9Router stores config in `~/.9router/db/data.sqlite`.
- **Auth required for chat**: Unlike model listing, `/v1/chat/completions` requires a valid API key. The `cli-secret` in `~/.9router/auth/cli-secret` alone is NOT sufficient — you must configure at least one provider through the dashboard before chat works.
- **Dashboard inaccessible from remote**: If running on a remote VPS, `localhost:20128` is not reachable from your browser. Options: (a) SSH tunnel `ssh -L 20128:127.0.0.1:20128 root@<vps-ip>`, (b) bind to `0.0.0.0` and access via `http://<vps-ip>:20128/dashboard` (requires port 20128 open on firewall).
- **Module count varies**: 9Router may show different model counts on different starts (400-679) depending on which providers are auto-discovered.
- **CRITICAL — DB not re-read on restart**: After a fresh `9router` launch (kill + re-run), the model count may drop from 400+ to only 6. The SQLite DB is not fully reloaded into memory on every restart. If models disappear after a restart, the fix is to ensure the DB at `~/.9router/db/data.sqlite` has the `providerConnections` row intact, then restart again. Verify with `curl -s http://localhost:20128/v1/models | python3 -c "import sys,json;print(len(json.load(sys.stdin)['data']))"`. If count is <10, the DB is not being read — check file permissions and process the DB was created with.
- **Free providers need credentials too**: Even "free" providers like `if/` (iFlow) return "No active credentials for provider" if no API key is configured in the DB. The model list shows them, but chat completions fail. Configure at least one real provider (e.g. Gemini) via SQLite injection or dashboard before using any model.
