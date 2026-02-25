import pytest
from fixture import api_url


def testcase1():
    print("Testcase1 is executed ")

def testcase2():
    print("Testcase2 is executed ")

def test_case3():
    print("Testcase3 is executed ")

def test_case4():
    print("Testcase4 is executed ")

def test_case5():
    print("Testcase5 is executed ")

def test_login():
    print("Login test is executed ")


def test_api(api_url):
    assert "https" in api_url
