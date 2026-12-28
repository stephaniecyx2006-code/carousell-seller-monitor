import json
import os
import requests

SELLER_USERNAME = "alanyeoh83"

BOT_TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]


def extract_listings(data):
    """Extract listings belonging to the target seller."""
    listings = []

    results = data.get("data", {}).get("results", [])

    for item in results:
        card = item.get("listingCard", {})
        seller = card.get("seller", {})

        if seller.get("username") != SELLER_USERNAME:
            continue

        listing = {
            "id": str(card.get("id", "")),
            "title": card.get("title", "Untitled"),
            "price": card.get("price", "Price unavailable"),
        }

        if listing["id"]:
            listings.append(listing)

    return listings


def send_telegram(message):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

    response = requests.post(
        url,
        data={
            "chat_id": CHAT_ID,
            "text": message,
        },
        timeout=20,
    )

    response.raise_for_status()


def main():
    with open("carousell_response.json", encoding="utf-8") as file:
        data = json.load(file)

    listings = extract_listings(data)

    with open("seen_listings.json", encoding="utf-8") as file:
        seen = set(json.load(file))

    new_listings = [
        item for item in listings
        if item["id"] not in seen
    ]

    for item in new_listings:
        message = (
            "🆕 New Carousell Listing!\n\n"
            f"Seller: {SELLER_USERNAME}\n"
            f"Title: {item['title']}\n"
            f"Price: {item['price']}\n"
            f"ID: {item['id']}"
        )

        send_telegram(message)
        seen.add(item["id"])

    with open("seen_listings.json", "w", encoding="utf-8") as file:
        json.dump(sorted(seen), file, indent=2)

    print(f"Found {len(listings)} listings.")
    print(f"New listings: {len(new_listings)}")


if __name__ == "__main__":
    main()
