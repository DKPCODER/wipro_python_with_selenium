import pytest
import pytest_check as check


# ---------------- HARD ASSERTION ----------------
def test_hard_assert():
    print("Hard assert test started")

    assert 2 + 2 == 4          # pass
    assert "py" in "pytest"    # pass
    assert 10 > 50             # fail → test stops here

    print("This line will NOT execute")

print("Hello guys ")
# ---------------- SOFT ASSERTION ----------------
def test_soft_assert():
    print("Soft assert test started")

    check.equal(2 + 2, 4, "Math correct")          # pass
    check.is_in("py", "pytest", "Substring present") # pass
    check.greater(10, 50, "Number comparison wrong") # fail
    check.equal("admin", "user", "Username mismatch") # fail

    print("This line WILL execute")
