import requests

r = requests.get("https://api.github.com")
print("Estado de la petición:", r.status_code)