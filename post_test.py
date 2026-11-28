import requests

url = "https://jsonplaceholder.typicode.com/posts"

new_post = {
    "title": "My second POST",
    "body": "Testing from Codespaces again",
    "userId": 2
}

response = requests.post(url, json=new_post)

print("Server response: ",response.status_code)   # 201 means "created"
# print(response.json())        # the server's reply
# commented out and replaced with the following line to only print the new post id
print("New post id:", response.json()["id"])
