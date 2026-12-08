import os
import requests

def fetch_countries(url, api_key, limit=100):

    countries = []
    offset = 0


    try:
        while True:
            params = {
                "limit": limit,
                "offset": offset
            }

            response = requests.get(
                url,
                headers=headers,
                params=params,
                timeout=15
            )

            if response.status_code != 200:
                print(f"Error: Server returned code {response.status_code}")
                raise SystemExit(1)

            data = response.json()

            page = data["data"]["objects"]

            countries.extend(page)

            print(f"Downloaded {len(countries)} countries.")

            if not page:
                print("Error: No records returned for the next page.")
                raise SystemExit(1)
            
            if not data["data"]["meta"]["more"]:
                break

            offset += len(page)

    except requests.exceptions.RequestException as e:
        print(f"Error: Could not complete the API request: {e}")
        raise SystemExit(1)

    return countries

api_key = os.environ.get("RESTCOUNTRIES_API_KEY")

if not api_key:
    print("Error: API key not found.")
    raise SystemExit(1)

url = "https://api.restcountries.com/countries/v5?response_fields=names.common,capitals,region,population"
   
headers = {"Authorization": f"Bearer {api_key}"}

countries = fetch_countries(url, api_key)

print("Total countries fetched:", len(countries))


