import requests

BASE_URL = "http://127.0.0.1:5000"

def test_get_created_user(auth_token, test_user):
    headers = {"Authorization": f"Bearer {auth_token}"}

    res = requests.get(f"{BASE_URL}/users/{test_user}", headers=headers)

    assert res.status_code == 200
