import requests

BASE_URL = "http://127.0.0.1:5000"

def test_create_order(auth_token):
    headers = {"Authorization": f"Bearer {auth_token}"}

    payload = {
        "item": "Laptop",
        "quantity": 1
    }

    res = requests.post(f"{BASE_URL}/orders", json=payload, headers=headers)

    assert res.status_code == 201
