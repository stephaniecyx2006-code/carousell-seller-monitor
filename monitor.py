
import os
import json
import urllib.request
import urllib.error

BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN")
CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID")

if not BOT_TOKEN or not CHAT_ID:
    raise RuntimeError("Missing Telegram credentials in GitHub Secrets.")

# Simulated listing for our first test
listing = {
    "seller": "alanyeoh83",
    "title": "Kindle Paperwhite 4 - 8GB",
    "price": "RM200",
    "url": "https://www.carousell.com/"
}

message = (
    "Hello! Your GitHub monitor is working.\n\n"
    "Test listing detected:\n"
    f"Seller: {listing['seller']}\n"
    f"Item: {listing['title']}\n"
    f"Price: {listing['price']}\n"
    f"Link: {listing['url']}\n\n"
    "This is simulated data, not a real Carousell alert."
)

api_url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

payload = {
    "chat_id": CHAT_ID,
    "text": message
}

request = urllib.request.Request(
    api_url,
    data=json.dumps(payload).encode("utf-8"),
    headers={"Content-Type": "application/json"},
    method="POST"
)

try:
    with urllib.request.urlopen(request, timeout=20) as response:
        result = json.loads(response.read().decode("utf-8"))

    if not result.get("ok"):
        raise RuntimeError(f"Telegram API error: {result}")

    print("Telegram notification sent successfully!")

except urllib.error.HTTPError as error:
    print("Telegram HTTP error:", error.code)
    print(error.read().decode("utf-8"))
    raise
