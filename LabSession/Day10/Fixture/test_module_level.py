import pytest

pytestmark = pytest.mark.usefixtures("setupapi")

def test_get_users():
    print("get users api called")

def test_create_user():
    print("create user api called")
