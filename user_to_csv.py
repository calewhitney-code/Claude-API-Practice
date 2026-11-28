import csv
import requests

url = "https://jsonplaceholder.typicode.com/users"
response = requests.get(url)

if response.status_code == 200:
    users = response.json()

    rows = []
    for user in users:
        rows.append({
            "company": user["company"]["name"],
            "id": user["id"],
            "name": user["name"],
            "contact_email": user["email"],
            "city": user["address"]["city"],
        })

    with open("users.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["company","id", "name", "contact_email", "city"])
        writer.writeheader()
        writer.writerows(rows)

    print("Saved", len(rows), "rows to users.csv")
else:
    print("Request failed:", response.status_code)
