import requests

url = "https://thisurldoesnotexist.example.com"

try: 
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
    else: 
        print(f"Error: Server returned code {response.status_code}")
except requests.exceptions.RequestException:
    print(f"Error: Could not reach the server. Check your connection and try again.")


