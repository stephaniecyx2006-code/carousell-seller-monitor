import urllib.request
import urllib.error

url = "https://www.carousell.com.my/u/alanyeoh83/"

request = urllib.request.Request(url)

try:
    with urllib.request.urlopen(request, timeout=20) as response:
        print("Status:", response.status)
        print("Headers:", response.headers)

except urllib.error.HTTPError as error:
    print("Status:", error.code)
    print("Response headers:")
    for key, value in error.headers.items():
        print(f"{key}: {value}")

    print("\nResponse body:")
    print(error.read(2000).decode("utf-8", errors="replace"))
