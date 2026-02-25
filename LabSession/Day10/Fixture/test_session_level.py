import pytest

pytestmark = pytest.mark.usefixtures("session_setup")

def test_simple_session(simple_data):
    assert simple_data == 45

def test_api_session(api_url):
    assert "https" in api_url
