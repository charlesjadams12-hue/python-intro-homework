import os
import requests

api_key = os.environ.get("RESTCOUNTRIES_API_KEY")

url = "https://api.restcountries.com/countries/v5/region/Europe?response_fields=names.common,population"

headers = {"Authorization": f"Bearer {api_key}"}

response = requests.get(url, headers=headers)
response.raise_for_status()

data = response.json()

countries = data["data"]["objects"]
common_names = []
for item in countries:
    common_names.append(item["names"]["common"])
    if len(common_names) >= 10:
        break

for name in common_names:
    print(name)

    