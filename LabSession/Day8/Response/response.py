import requests
from requests.auth import HTTPBasicAuth

url = "https://videogamedb.uk:443/api/v2/videogame"
username = "username"
password = "password"

headers = {
    "User-Agent": "MyApp/1.0",
    "Accept": "application/json"
}

try:
    response = requests.get(
        url=url,
        headers=headers,
        auth=HTTPBasicAuth(username, password),
        timeout=10
    )

    print(f"Raw Response: {response}")

    if response.status_code == 200:
        print("Status code is 200 OK")
        data = response.json()
        print("Response JSON:")
        print(data)

    else:
        print(f"Error: Received status code {response.status_code}")
        print(response.text)

except requests.exceptions.Timeout:
    print("Error: Request timed out")

except requests.exceptions.ConnectionError:
    print("Error: Connection error occurred")

except requests.exceptions.HTTPError as e:
    print(f"HTTP error occurred: {e}")

except requests.exceptions.RequestException as e:
    print(f"An error occurred: {e}")
import requests
from requests.auth import HTTPBasicAuth

url = "https://videogamedb.uk:443/api/v2/videogame"
username = "username"
password = "password"

headers = {
    "User-Agent": "MyApp/1.0",
    "Accept": "application/json"
}

try:
    response = requests.get(
        url=url,
        headers=headers,
        auth=HTTPBasicAuth(username, password),
        timeout=10
    )

    print(f"Raw Response: {response}")

    if response.status_code == 200:
        print("Status code is 200 OK")
        data = response.json()
        print("Response JSON:")
        print(data)
        print("Header")
        print(response.headers)
    else:
        print(f"Error: Received status code {response.status_code}")
        print(response.text)

except requests.exceptions.Timeout:
    print("Error: Request timed out")

except requests.exceptions.ConnectionError:
    print("Error: Connection error occurred")

except requests.exceptions.HTTPError as e:
    print(f"HTTP error occurred: {e}")

except requests.exceptions.RequestException as e:
    print(f"An error occurred: {e}")
