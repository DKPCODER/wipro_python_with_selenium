import pytest

@pytest.mark.parametrize(
    "username, password, expected_status",
    [
        ("user", "pass", 200),      # valid
        ("user", "", 400),          # bad request
        ("wrong", "pass", 401),     # unauthorized
        ("crash", "pass", 500),     # server error
    ]
)
def test_login_status_codes(login_request, username, password, expected_status):
    res = login_request(username, password)
    assert res.status_code == expected_status
