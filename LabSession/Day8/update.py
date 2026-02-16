import requests

index = 0
url = f"http://127.0.0.1:5000/users/{index}"

data = {
    "name": "Rupak",
    "role": "SDE"
}

try:
    res = requests.put(url, json=data)

    if res.status_code == 200:
        print("Update Success")
        print(res.json())
    else:
        print("Error:", res.status_code)
        print(res.text)

except Exception as e:
    print("Request Failed:", e)
