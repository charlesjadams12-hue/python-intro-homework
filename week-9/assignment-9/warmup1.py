import requests

url = "https://api.agify.io/?name=michael"
response = requests.get(url)

print(f"Status Code: {response.status_code}")

data = response.json()

print(f"Response: {data}")