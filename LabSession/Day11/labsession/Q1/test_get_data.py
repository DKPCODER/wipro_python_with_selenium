import requests

BASE_URL = "http://127.0.0.1:5000"


def test_get_profile(auth_token):
    headers = {"Authorization": f"Bearer {auth_token}"}

    res = requests.get(f"{BASE_URL}/profile", headers=headers)

    assert res.status_code == 200


def test_get_orders(auth_token):
    headers = {"Authorization": f"Bearer {auth_token}"}

    res = requests.get(f"{BASE_URL}/orders", headers=headers)

    assert res.status_code == 200
