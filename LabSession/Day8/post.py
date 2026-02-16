import requests

url = "http://127.0.0.1:5000/users"

data = {
    "name": "Rupak",
    "role": "Hero"
}

try:
    res = requests.post(url, json=data)

    if res.status_code == 200 or res.status_code == 201:
        print("Data Sent Successfully")
        print(res.json())
    else:
        print("Error:", res.status_code)
        print(res.text)

except Exception as e:
    print("Request Failed:", e)
