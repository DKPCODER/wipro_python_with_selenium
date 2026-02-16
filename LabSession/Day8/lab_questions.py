import requests
import json
from requests.exceptions import Timeout


print("SECTION 1 : BASIC LEVEL")



print("\nQuestion 1: Send GET request and print only name and email")

r = requests.get("https://jsonplaceholder.typicode.com/users")
data = r.json()

for u in data:
    print(u["name"], u["email"])



print("\nQuestion 2: Send GET request with query param userId=2 and print number of posts")

params = {"userId": 2}
r = requests.get("https://jsonplaceholder.typicode.com/posts", params=params)
data = r.json()

print("Posts Count:", len(data))



print("\nQuestion 3: Send POST request and verify status code 201")

url = "https://jsonplaceholder.typicode.com/posts"
payload = {"title": "test", "body": "data", "userId": 1}

r = requests.post(url, json=payload)
print("Status Code:", r.status_code)
print("Created Successfully:", r.status_code == 201)



print("\nQuestion 4: Difference between data= and json=")

url = "https://httpbin.org/post"

data_payload = {"name": "deepak", "age": 22}
r1 = requests.post(url, data=data_payload)

print("Using data=")
print("Content-Type:", r1.json()["headers"]["Content-Type"])
print("Form Received:", r1.json()["form"])

json_payload = {"name": "deepak", "age": 22}
r2 = requests.post(url, json=json_payload)

print("Using json=")
print("Content-Type:", r2.json()["headers"]["Content-Type"])
print("JSON Received:", r2.json()["json"])


print("\nQuestion 5: Raise exception if response status not 200")
r = requests.get("https://jsonplaceholder.typicode.com/users")

if r.status_code != 200:
    raise Exception("Request Failed")
else:
    print("Request Successful")



print("SECTION 2 : INTERMEDIATE LEVEL")


print("\nQuestion 6: Fetch all users and print usernames in uppercase")

r = requests.get("https://jsonplaceholder.typicode.com/users")
data = r.json()

for u in data:
    print(u["username"].upper())



print("\nQuestion 7: Implement timeout handling (2 seconds)")

try:
    r = requests.get("https://jsonplaceholder.typicode.com/users", timeout=2)
    print("Status Code:", r.status_code)
except Timeout:
    print("Request Timeout Occurred")



print("\nQuestion 8: Use Session object and show cookie persistence")

s = requests.Session()

s.get("https://httpbin.org/cookies/set?name=deepak")
r = s.get("https://httpbin.org/cookies")

print("Cookies Response:", r.text)



print("\nQuestion 9: Upload file using requests")

try:
    files = {"file": open("test.txt", "rb")}
    r = requests.post("https://httpbin.org/post", files=files)
    print("Upload Response:", r.text)
except FileNotFoundError:
    print("test.txt file not found")



print("\nQuestion 10: Fetch posts and save into posts.json file")

r = requests.get("https://jsonplaceholder.typicode.com/posts")
data = r.json()

with open(r"C:\Users\deepa\OneDrive\Desktop\Python_Project\LabSession\Day2_feb06\data.json", "w") as f:
    json.dump(data, f)

print("posts.json file saved successfully")
