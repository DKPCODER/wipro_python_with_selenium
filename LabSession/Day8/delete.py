import requests

index = 0
url = f"http://127.0.0.1:5000/users/{index}"

try:
    res = requests.delete(url)

    if res.status_code == 200:
        print("Delete Success")
        print(res.json())
    else:
        print("Error:", res.status_code)
        print(res.text)

except Exception as e:
    print("Request Failed:", e)
