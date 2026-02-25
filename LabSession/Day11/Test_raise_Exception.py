import pytest


# -------- FUNCTION --------
def div(a, b):
    return a / b


# -------- NORMAL PASS TEST --------
def test_div_valid():
    assert div(10, 2) == 5


# -------- CORRECT EXCEPTION TEST (PASS) --------
def test_div_zero_pass():
    with pytest.raises(ZeroDivisionError) as exc_info:
        div(5, 0)

    assert str(exc_info.value) == "division by zero"


# -------- WRONG EXPECTED EXCEPTION (FAIL) --------
def test_div_zero_fail():
    with pytest.raises(ValueError):
        div(5, 0)


# -------- ONLY CHECK EXCEPTION TYPE --------
def test_div_exception_type():
    with pytest.raises(ZeroDivisionError):
        div(1, 0)
