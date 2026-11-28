import os
import requests

url = "https://httpbin.org/bearer"

# First, try with no token
response = requests.get(url)
print("No token:", response.status_code)

# Now try with a token
headers = {"Authorization": "Bearer my-test-token"}
response = requests.get(url, headers=headers)
print("With token:", response.status_code)
print(response.json())
