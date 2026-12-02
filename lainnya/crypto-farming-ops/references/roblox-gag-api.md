# Roblox Grow A Garden — WebSocket API & Auto-Farm Reference

## WebSocket Endpoint

```
wss://websocket.joshlei.com/growagarden?user_id={DISCORD_OR_ROBLOX_ID}
```

- Maintained by joshlei.com (community, not official Roblox)
- Delivers real-time stock updates: seeds, gears, props, eggs
- Also delivers weather events and mutation alerts
- Server is intermittently down (SSL: TLSV1_UNREGNIZED_NAME errors when offline)

## Data Structure

Incoming WebSocket messages are JSON with these possible fields:
- `event` — event type string
- `data` / `stock` — object containing arrays of items
  - `seeds[]` — array of `{name, quantity}` or plain strings
  - `gear[]` / `gears[]` — same format
  - `props[]` / `cosmetics[]` — same format
  - `eggs[]` / `egg[]` — same format
- `weather` — weather event object

## Key Repositories

| Repo | Description | Stars | Language |
|------|-------------|-------|----------|
| `epicisgood/Grow-a-Garden-2-Macro` | Auto-buy macro (Windows .bat + cursor) | 15 | AutoHotkey |
| `broeneatsdinner/grow-a-garden-websocket` | Python WebSocket listener + notifications | 2 | Python |
| `ofischer4/grow-a-garden-script-hub` | Helper scripts: aim assist, auto-collect | 26 | Luau |
| `VirageRoblox/Virage-Grow-A-Garden-Macro` | Macro with auto-reconnect + Discord webhook | 78 | — |
| `Liriosha/GAGAPI` | FastAPI tracking API (archived) | 25 | Python |

## Auto-Farm Script Pattern

The auto-farm script (`templates/gag_auto_farm.py`) follows this pattern:

1. **Connect** to WebSocket with user_id
2. **Listen** for stock update messages
3. **Parse** seeds/gears/props/eggs from JSON
4. **Match** against configurable buy list (keywords)
5. **Queue** items for auto-buy
6. **Notify** via Discord webhook + Telegram on rare items
7. **Auto-reconnect** on disconnect with configurable delay

## SSL Connection Pitfall

The WebSocket server uses AWS/Global CDN that requires proper SNI. When the server is down or DNS hasn't propagated, you get:
```
[SSL: TLSV1_UNRECOGNIZED_NAME] tlsv1 unrecognized name
```

This is a **server-side issue**, not a client config problem. No amount of `ssl_ctx` tuning fixes it. Just retry later.

## Rare Item Keywords

Monitor for these in item names (case-insensitive):
- Godly, Legendary, Mythical, Rainbow, Gold
- Wet, Dawn, Frozen, Shocked, Chocolate

## Auto-Buy Limitation

The WebSocket only provides **stock monitoring** — it does NOT provide a buy API. Actual purchasing requires:
- Roblox game client interaction (in-game clicks), OR
- Roblox HTTP API with valid game session cookie (not implemented)

The auto-farm script logs buy intent to CSV; actual purchase must happen in-game or via a separate Roblox client automation layer.
