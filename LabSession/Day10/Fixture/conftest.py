# conftest.py acts like a local plugin auto-discovered by pytest

import pytest


# ---------- SIMPLE DATA ----------
@pytest.fixture
def simple_data():
    return 45


# ---------- PARAMETERIZED BROWSER ----------
@pytest.fixture(params=["chrome", "firefox"])
def browser(request):
    print("Current browser:", request.param)
    return request.param


# ---------- API ----------
@pytest.fixture
def api_url():
    return "https://api.example.com"


# ---------- FUNCTION LEVEL BROWSER (FIXED) ----------
@pytest.fixture(scope="function")
def browser_setup():
    print("open the browser")      # setup
    yield
    print("closing the browser")   # teardown


# ---------- CLASS LEVEL DB ----------
@pytest.fixture(scope="class")
def dbconnection():
    print("open the db connection")     # setup
    yield
    print("closing the db connection")  # teardown


# ---------- NORMAL SETUP DATA ----------
@pytest.fixture
def setup():
    print("Setup")
    return "data"

import pytest

@pytest.fixture(scope="module")
def setupapi():
    print("\nAuthorize apis with username and password")   # setup
    yield
    print("\nUnauthorize apis with username and password") # teardown


import pytest

# session level fixture
@pytest.fixture(scope="session")
def session_setup():
    print("\n[SESSION START] Login / initialize resources")
    yield
    print("\n[SESSION END] Logout / cleanup resources")


# supporting fixtures
@pytest.fixture
def simple_data():
    return 45

@pytest.fixture
def api_url():
    return "https://api.example.com"


import pytest

@pytest.fixture
def fixture_a():
    return "Data from A"

@pytest.fixture
def fixture_b(fixture_a):
    return fixture_a + " + Data from B"
