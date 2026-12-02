#!/usr/bin/env python3
"""
Auto Farm Script — Grow A Garden 2 (Roblox)
Monitors stock via WebSocket, auto-logs buy targets, sends Discord + Telegram notifications.

Usage:
  python3 gag_auto_farm.py --config gag_config.json
  python3 gag_auto_farm.py --seeds "Carrot,Tomato,Corn" --webhook "https://discord.com/api/webhooks/..."
  python3 gag_auto_farm.py --tg-token "BOT_TOKEN" --tg-chat "CHAT_ID"

Config file: /root/gag_config.json (auto-generated on first run)
"""

import asyncio, websockets, json, datetime, argparse, os, sys, time, logging
from collections import defaultdict

logging.basicConfig(level=logging.INFO, format='%(asctime)s [%(levelname)s] %(message)s', datefmt='%H:%M:%S',
    handlers=[logging.StreamHandler(), logging.FileHandler('/root/gag_farm.log')])
logger = logging.getLogger("GAG-Farm")

WS_URL = "wss://websocket.joshlei.com/growagarden"

DEFAULT_CONFIG = {
    "user_id": "default",
    "auto_buy": {"enabled": True, "seeds": ["Carrot","Tomato","Corn","Strawberry","Pumpkin"],
        "gears": ["Basic Sprinkler","Advanced Sprinkler","Godly Sprinkler"], "props": [],
        "egg_types": ["Common Egg","Rare Egg","Legendary Egg"], "max_buy_per_item": 99, "delay_between_buys": 0.5},
    "notifications": {"discord_webhook": None, "telegram_bot_token": None, "telegram_chat_id": None,
        "notify_on_rare": True, "notify_on_weather": True,
        "rare_keywords": ["Godly","Legendary","Mythical","Rainbow","Gold","Wet","Dawn","Frozen","Shocked","Chocolate"]},
    "auto_reconnect": True, "reconnect_delay": 5, "ping_interval": 30
}

class GrowAGardenFarm:
    def __init__(self, config_path=None):
        self.config = DEFAULT_CONFIG.copy()
        if config_path and os.path.exists(config_path):
            with open(config_path) as f:
                self.config.update(json.load(f))
        self.ws = None; self.connected = False
        self.stats = {"items_bought": 0, "rare_found": 0, "weather_events": 0, "reconnects": 0, "start_time": time.time()}
        self.last_stock = {"seeds": {}, "gears": {}, "props": {}, "eggs": {}}
        self.buy_queue = asyncio.Queue()

    async def send_discord_webhook(self, title, description, color=0x00ff00):
        webhook = self.config["notifications"].get("discord_webhook")
        if not webhook: return
        import urllib.request
        payload = json.dumps({"embeds": [{"title": title, "description": description, "color": color,
            "timestamp": datetime.datetime.utcnow().isoformat()}]}).encode()
        try:
            req = urllib.request.Request(webhook, data=payload, headers={"Content-Type": "application/json"})
            urllib.request.urlopen(req, timeout=5)
        except Exception as e: logger.error(f"Discord webhook failed: {e}")

    async def send_telegram(self, message):
        token = self.config["notifications"].get("telegram_bot_token")
        chat_id = self.config["notifications"].get("telegram_chat_id")
        if not token or not chat_id: return
        import urllib.request
        url = f"https://api.telegram.org/bot{token}/sendMessage"
        payload = json.dumps({"chat_id": chat_id, "text": message, "parse_mode": "Markdown"}).encode()
        try:
            req = urllib.request.Request(url, data=payload, headers={"Content-Type": "application/json"})
            urllib.request.urlopen(req, timeout=5)
        except Exception as e: logger.error(f"Telegram notification failed: {e}")

    def parse_stock_data(self, data):
        result = {"seeds": {}, "gears": {}, "props": {}, "eggs": {}, "weather": {}, "event": data.get("event", "")}
        if isinstance(data, str):
            try: data = json.loads(data)
            except: return result
        stock_data = data.get("data", data.get("stock", {}))
        for cat, keys in [("seeds",["seeds"]), ("gears",["gear","gears"]), ("props",["props","cosmetics"]), ("eggs",["eggs","egg"])]:
            for key in keys:
                items = stock_data.get(key, [])
                if isinstance(items, list):
                    for item in items:
                        name = item.get("name","") if isinstance(item, dict) else str(item)
                        qty = item.get("quantity",0) if isinstance(item, dict) else 1
                        if name: result[cat][name] = qty
        if data.get("weather"): result["weather"] = data["weather"]
        return result

    def should_buy(self, item_name, category):
        if not self.config["auto_buy"]["enabled"]: return False
        buy_list = self.config["auto_buy"].get(category, [])
        return any(t.lower() in item_name.lower() for t in buy_list)

    def is_rare(self, item_name):
        return any(kw.lower() in item_name.lower() for kw in self.config["notifications"].get("rare_keywords", []))

    async def process_stock(self, stock):
        changed = False
        for category in ["seeds","gears","props","eggs"]:
            for item_name, qty in stock[category].items():
                if not item_name: continue
                prev_qty = self.last_stock[category].get(item_name, 0)
                if qty != prev_qty:
                    changed = True; is_new = prev_qty == 0; rare = self.is_rare(item_name)
                    should_buy = self.should_buy(item_name, category)
                    status = []
                    if is_new: status.append("NEW")
                    if rare: status.append("RARE"); self.stats["rare_found"] += 1
                    if should_buy: status.append("AUTO-BUY")
                    logger.info(f"  {category[:-1].upper()}: {item_name} x{qty} {' '.join(status)}")
                    if should_buy and is_new: await self.buy_queue.put({"name": item_name, "category": category, "quantity": qty})
                    if rare and is_new and self.config["notifications"]["notify_on_rare"]:
                        msg = f"RARE: {category[:-1]}: {item_name} x{qty}"
                        await self.send_discord_webhook("Rare Item Found!", msg, color=0xffa500)
                        await self.send_telegram(msg)
        if stock["weather"] and self.config["notifications"]["notify_on_weather"]:
            self.stats["weather_events"] += 1
            msg = f"WEATHER: {json.dumps(stock['weather'])}"
            await self.send_discord_webhook("Weather Event", msg, color=0x3498db)
            await self.send_telegram(msg)
        if changed: self.last_stock = stock

    async def buy_worker(self):
        while True:
            try:
                item = await asyncio.wait_for(self.buy_queue.get(), timeout=1.0)
                max_buy = self.config["auto_buy"]["max_buy_per_item"]
                buy_qty = min(item["quantity"], max_buy)
                logger.info(f"BUY LOG: {item['name']} x{buy_qty} (in-game purchase needed)")
                self.stats["items_bought"] += buy_qty
                with open("/root/gag_buy_log.csv", "a") as f:
                    f.write(f"{datetime.datetime.now()},{item['name']},{item['category']},{buy_qty}\n")
                await asyncio.sleep(self.config["auto_buy"]["delay_between_buys"])
            except asyncio.TimeoutError: continue
            except Exception as e: logger.error(f"Buy worker error: {e}")

    async def stats_reporter(self):
        while True:
            await asyncio.sleep(300)
            uptime = int(time.time() - self.stats["start_time"])
            logger.info(f"STATS uptime={uptime}s bought={self.stats['items_bought']} rare={self.stats['rare_found']} weather={self.stats['weather_events']} reconnects={self.stats['reconnects']}")

    async def connect(self):
        user_id = self.config["user_id"]; url = f"{WS_URL}?user_id={user_id}"
        while True:
            try:
                logger.info("Connecting to WebSocket...")
                async with websockets.connect(url, ping_interval=self.config["ping_interval"], ping_timeout=10, close_timeout=5) as ws:
                    self.ws = ws; self.connected = True
                    logger.info(f"Connected! user={user_id}")
                    buy_task = asyncio.create_task(self.buy_worker())
                    stats_task = asyncio.create_task(self.stats_reporter())
                    async for message in ws:
                        try:
                            data = json.loads(message) if isinstance(message, str) else message
                            await self.process_stock(self.parse_stock_data(data))
                        except json.JSONDecodeError: pass
                        except Exception as e: logger.error(f"Error: {e}")
            except Exception as e:
                logger.error(f"Connection error: {e}"); self.connected = False; self.stats["reconnects"] += 1
            if not self.config["auto_reconnect"]: break
            await asyncio.sleep(self.config["reconnect_delay"])

async def main():
    parser = argparse.ArgumentParser(description="Grow A Garden 2 Auto Farm")
    parser.add_argument("--config", default="/root/gag_config.json")
    parser.add_argument("--seeds", help="Comma-separated seed names")
    parser.add_argument("--gears", help="Comma-separated gear names")
    parser.add_argument("--webhook", help="Discord webhook URL")
    parser.add_argument("--tg-token", help="Telegram bot token")
    parser.add_argument("--tg-chat", help="Telegram chat ID")
    parser.add_argument("--user-id", default="default")
    args = parser.parse_args()
    farm = GrowAGardenFarm(args.config)
    if args.seeds: farm.config["auto_buy"]["seeds"] = [s.strip() for s in args.seeds.split(",")]
    if args.gears: farm.config["auto_buy"]["gears"] = [g.strip() for g in args.gears.split(",")]
    if args.webhook: farm.config["notifications"]["discord_webhook"] = args.webhook
    if args.tg_token: farm.config["notifications"]["telegram_bot_token"] = args.tg_token
    if args.tg_chat: farm.config["notifications"]["telegram_chat_id"] = args.tg_chat
    if args.user_id: farm.config["user_id"] = args.user_id
    with open("/root/gag_config.json", "w") as f: json.dump(farm.config, f, indent=2)
    logger.info("Grow A Garden 2 Auto Farm starting...")
    await farm.connect()

if __name__ == "__main__":
    asyncio.run(main())
