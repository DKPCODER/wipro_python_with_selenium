import requests

def test_get_user(base_url, auth_token, user):

    headers = {"Authorization": f"Bearer {auth_token}"}

    res = requests.get(f"{base_url}/users/{user}", headers=headers)

    assert res.status_code == 200
