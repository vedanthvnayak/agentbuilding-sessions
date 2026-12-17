from requests import get

pin = "560011"
url = f"https://api.zippopotam.us/IN/{pin}"


response = get(url, timeout=15)


body = response.json()

print(body)
