import os
import requests

url = "https://httpbin.org/bearer"

token = os.environ["API_TOKEN"]
headers = {"Authorization": f"Bearer {token}"}

response = requests.get(url, headers=headers)
print("Status:", response.status_code)
print(response.json())
