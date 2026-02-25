import pytest
import requests



@pytest.fixture(scope="session")
def base_url():
    return "http://127.0.0.1:5000"



@pytest.fixture(scope="session")
def auth_token(base_url):

    res = requests.post(
        f"{base_url}/login",
        json={"username": "user", "password": "pass"}
    )

    assert res.status_code == 200
    return res.json()["token"]



@pytest.fixture
def user(base_url, auth_token):

    headers = {"Authorization": f"Bearer {auth_token}"}

    res = requests.post(
        f"{base_url}/users",
        json={"username": "chain_user", "password": "1234"},
        headers=headers
    )

    user_id = res.json()["id"]

    yield user_id

    requests.delete(f"{base_url}/users/{user_id}", headers=headers)
