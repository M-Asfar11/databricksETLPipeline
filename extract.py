import requests
import json
endpoints = ["users", "posts", "comments"]

for endpoint in endpoints:
    url = f"https://jsonplaceholder.typicode.com/{endpoint}"
    response = requests.get(url)
    data = response.json()
    
    with open(f"{endpoint}.json", "w") as f:
        json.dump(data, f)
    print(f"Downloaded {endpoint}.json")