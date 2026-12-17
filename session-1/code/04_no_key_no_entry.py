import requests

url = "https://generativelanguage.googleapis.com/v1beta/models"

# no_key = requests.get(url, timeout=15)

# print("  HTTP", no_key.status_code)
# print("  Message:", no_key.json()["error"]["message"], "\n")

# # Headers carry extra information about the request. The key travels in one.
fake_key = requests.get(url, headers={"x-goog-api-key": "<api-key>"}, timeout=15)

print("  HTTP", fake_key.status_code)
print("  Message:", fake_key.json()["error"]["message"])
