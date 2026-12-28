
import os
import json
import urllib.request
import urllib.error

TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN")
CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID")

if not TOKEN or not CHAT_ID:
    raise RuntimeError("Telegram Secrets are missing!")

message = (
    "🎉 GitHub Monitor Test Successful!\n\n"
    "Your Python program is running correctly.\n\n"
    "Project: Carousell Seller Monitor\n"
    "Seller: alanyeoh83\n\n"
    "This is a test message using simulated data."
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

try:
    with urllib.request.urlopen(request, timeout=20) as response:
        result = json.loads(response.read().decode("utf-8"))

    if not result.get("ok"):
        raise RuntimeError("Telegram rejected the message.")

    print("SUCCESS: Telegram message sent!")

except urllib.error.HTTPError as error:
    print("Telegram API error:", error.code)
    print(error.read().decode("utf-8"))
    raise
