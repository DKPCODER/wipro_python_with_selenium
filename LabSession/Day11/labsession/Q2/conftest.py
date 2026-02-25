import pytest
import requests

BASE_URL = "http://127.0.0.1:5000"

USERNAME = "user"
PASSWORD = "pass"



@pytest.fixture(scope="session")
def auth_token():
    payload = {"username": USERNAME, "password": PASSWORD}

    res = requests.post(f"{BASE_URL}/login", json=payload)
    assert res.status_code == 200

    return res.json()["token"]



@pytest.fixture
def test_user(auth_token):
    headers = {"Authorization": f"Bearer {auth_token}"}

    res = requests.post(f"{BASE_URL}/users",
                        json={"username": "temp", "password": "1234"},
                        headers=headers)

    user_id = res.json()["id"]

    yield user_id

    requests.delete(f"{BASE_URL}/users/{user_id}", headers=headers)



@pytest.fixture
def login_request():
    def _login(username, password):
        payload = {"username": username, "password": password}
        return requests.post(f"{BASE_URL}/login", json=payload)
    return _login
