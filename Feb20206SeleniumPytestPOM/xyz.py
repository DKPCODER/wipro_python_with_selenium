import pytest

@pytest.mark.usefixtures("setup")
class TestOrangeHRM:

    def test_title(self):
        assert "OrangeHRM" in self.driver.title