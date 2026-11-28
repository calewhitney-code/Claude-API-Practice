import requests

url = "https://jsonplaceholder.typicode.com/users"  #if you change /users to /userz, you can get the 404 error. 
response = requests.get(url)

print(response.status_code)   # 200 means success

users = response.json()       # turns the JSON text into Python lists/dicts

for user in users:
    print(user["name"], "-", user["email"])

    if response.status_code == 200:
        users = response.json()
    for user in users:
        print(user["name"], "-", user["email"])
else:
    print("Request failed:", response.status_code)