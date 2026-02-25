import sys
import pytest

@pytest.mark.xfail(sys.platform == "win32", reason="Windows bug")
def test_feature():
    assert False

import pytest

@pytest.mark.xfail(strict=True, reason="bug not fixed")
def test_bug():
    assert True
