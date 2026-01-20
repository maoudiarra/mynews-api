import requests

API_URL = "http://127.0.0.1:5000/news"
TOKEN = "SECRET_TOKEN_EPSI"

headers = {
    "Authorization": f"Bearer {TOKEN}"
}

params = {
    "page": 0
}

response = requests.get(API_URL, headers=headers, params=params)

if response.status_code == 200:
    data = response.json()
    print("Données reçues :")
    for item in data:
        print("-", item["title"])
else:
    print("Erreur :", response.status_code)
