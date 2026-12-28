import os
import json
import urllib.request
import urllib.error

TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN")
CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID")

if not TOKEN or not CHAT_ID:
    raise RuntimeError("Telegram Secrets are missing!")

# Read listing data
with open("listings.json", "r", encoding="utf-8") as file:
    listings = json.load(file)

# Read previously detected IDs
try:
    with open("seen_listings.json", "r", encoding="utf-8") as file:
        seen_ids = set(json.load(file))
except FileNotFoundError:
    seen_ids = set()

# Find new listings
new_listings = [
    item for item in listings
    if item["id"] not in seen_ids
]

if not new_listings:
    print("No new listings found.")
else:
    for item in new_listings:
        message = (
            "🆕 New listing detected!\n\n"
            f"Seller: {item['seller']}\n"
            f"Title: {item['title']}\n"
            f"Price: RM{item['price']}\n"
            f"Link: {item['url']}\n\n"
            "(Simulated listing data)"
        )

        url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

        data = {
            "chat_id": CHAT_ID,
            "text": message
        }

        request = urllib.request.Request(
            url,
            data=json.dumps(data).encode("utf-8"),
            headers={"Content-Type": "application/json"}
        )

        with urllib.request.urlopen(request, timeout=20) as response:
            result = json.loads(response.read().decode("utf-8"))

        if not result.get("ok"):
            raise RuntimeError("Telegram rejected the message.")

        print(f"Notification sent: {item['title']}")
        seen_ids.add(item["id"])

# Save detected IDs
with open("seen_listings.json", "w", encoding="utf-8") as file:
    json.dump(sorted(seen_ids), file, indent=2)

print("Monitor completed successfully!")
