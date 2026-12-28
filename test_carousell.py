import urllib.request

url = "https://www.carousell.com.my/u/alanyeoh83/"

request = urllib.request.Request(
    url,
    headers={
        "User-Agent": "Mozilla/5.0"
    }
)

try:
    with urllib.request.urlopen(request, timeout=20) as response:
        html = response.read().decode("utf-8", errors="replace")

    print("HTTP Status:", response.status)
    print("Page length:", len(html))
    print("Seller found:", "alanyeoh83" in html)

except Exception as error:
    print("Request failed:", error)
    raise
