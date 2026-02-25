import pytest
import requests

BASE_URL = "http://127.0.0.1:5000"

USERNAME = "user"
PASSWORD = "pass"


@pytest.fixture(scope="session")
def auth_token():

    payload = {
        "username": USERNAME,
        "password": PASSWORD
    }

    response = requests.post(f"{BASE_URL}/login", json=payload)

    print("\nLOGIN RESPONSE:", response.text)

    assert response.status_code == 200, "Login failed"

    token = response.json()["token"]

    print("\nSESSION TOKEN:", token)

    return token
