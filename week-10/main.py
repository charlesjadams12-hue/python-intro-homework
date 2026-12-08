import os
import requests

def fetch_countries(url, api_key, limit=100):

    headers = {"Authorization": f"Bearer {api_key}"}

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

def parse_countries(countries):
    
    clean_countries = []

    for item in countries:
        names = item.get("names") or {}
        name = names.get("common") or "Unknown"

        capitals = item.get("capitals") or []

        if capitals: 
            capital = capitals[0].get("name") or "N/A"
        else: 
            capital = "N/A"

        region = item.get("region") or "N/A"

        population = item.get("population")

        if not isinstance(population, int):
            population = None

        country = { "name": name, "capital": capital, "region": region, "population": population}

        clean_countries.append(country)

    return clean_countries

def search(countries, target):
    matching_countries = []

    target = target.strip().lower()
   

    for country in countries:
        if target in country["name"].lower():
            matching_countries.append(country)

    return matching_countries

def filter_region(countries, target):
    matching_regions = []

    for country in countries:
        if target.lower() == country["region"].lower():
            matching_regions.append(country)

    sorted_regions = sorted(
            matching_regions,
            key=lambda country: (
                country["population"]
                if country["population"] is not None
                else -1
            ),
            reverse=True
        )

    return sorted_regions

def display_countries(countries):
    if not countries:
        print("No countries to display.")
        return

    print("\nCountry | Capital | Region | Population")

    for country in countries:
        population = country["population"]

        if population is None:
            population_display = "N/A"
        else:
            population_display = f"{population:,}"

        print(f"{country["name"]} | {country["capital"]} | {country["region"]} | {population_display}")
    

api_key = os.environ.get("RESTCOUNTRIES_API_KEY")

if not api_key:
    print("Error: API key not found.")
    raise SystemExit(1)

url = "https://api.restcountries.com/countries/v5?response_fields=names.common,capitals,region,population"


countries = fetch_countries(url, api_key)

clean_countries = parse_countries(countries) 

print("Total countries fetched:", len(countries))
print(f"Total countries processed: {len(clean_countries)}")

