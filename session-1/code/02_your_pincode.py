import requests

# pincode = input("Enter a 6-digit PIN code: ").strip()
# print(type(pincode))

response = requests.get("https://api.zippopotam.us/IN/560011", timeout=15)
print("HTTP status:", response.headers['content-type'])
