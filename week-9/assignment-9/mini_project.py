import os
import requests

api_key = os.environ.get("RESTCOUNTRIES_API_KEY")
if not api_key:
    print("Error: API key not found.")
    raise SystemExit(1)


url = "https://api.restcountries.com/countries/v5?response_fields=names.common,capitals,region,population"

headers = {"Authorization": f"Bearer {api_key}"}

countries = []
offset = 0
limit = 100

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

        if not data["data"]["meta"]["more"]:
            break

        if not page:
            print("Error: No records returned for the next page.")
            raise SystemExit(1)

        offset += len(page)

except requests.exceptions.RequestException as e:
    print(f"Error: Could not complete the API request: {e}")
    raise SystemExit(1)

def show_menu():
    print("\n=== Country Explorer ===")
    print("1. Search by name")
    print("2. Filter by region")
    print("3. Quit")

    choice = input("Choose an option (1-3): ")
    return choice

def search(countries, target):
    matching_countries = []
   

    for country in countries:
        if target.lower() in country["name"].lower():
            matching_countries.append(country)

    return matching_countries

def filter_region(countries, target):
    matching_regions = []

    for country in countries:
        if target.lower() == country["region"].lower():
            matching_regions.append(country)

    sorted_regions = sorted(matching_regions, key=lambda country: country["population"], reverse=True)
    
    return sorted_regions


clean_countries = []

for item in countries:

    capitals = item.get("capitals") or []

    if capitals: 
        capital = capitals[0].get("name", "N/A")
    else: 
        capital = "N/A"

    country = { "name": item["names"]["common"], "capital": capital, "region": item["region"], "population": item["population"]}

    clean_countries.append(country)
       

print(f"Total countries downloaded: {len(countries)}")
print(f"Total countries processed: {len(clean_countries)}")


while True:
    choice = show_menu()

    if choice == "1":
        target = input("Search: ").strip()
        matching_countries = search(clean_countries, target)

        if not matching_countries:
            print("No matching countries found.")
        else:
            for country in matching_countries:
                print(
                    f'{country["name"]} — '
                    f'Capital: {country["capital"]} | '
                    f'Region: {country["region"]} | '
                    f'Population: {country["population"]:,}'
                )

    elif choice == "2":
        target = input("Enter a region: ").strip()
        matching_regions = filter_region(clean_countries, target)

        if not matching_regions:
            print("No countries found in that region.")
        else:
            for country in matching_regions:
                print(
                    f'{country["name"]} — '
                    f'Capital: {country["capital"]} | '
                    f'Region: {country["region"]} | '
                    f'Population: {country["population"]:,}'
                )

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid option. Please choose 1, 2, or 3.")
