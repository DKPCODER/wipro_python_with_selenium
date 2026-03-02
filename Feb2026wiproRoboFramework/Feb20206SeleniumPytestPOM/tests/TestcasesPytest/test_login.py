import pytest
import time
from Feb20206SeleniumPytestPOM.pages.Login_page import LoginPage
from Feb20206SeleniumPytestPOM.utilities.logger import get_logger
from Feb20206SeleniumPytestPOM.utilities.excel_utils import get_excel_data

logger = get_logger()

file_path = r"C:\Users\deepa\OneDrive\Desktop\Python_Project\Feb20206SeleniumPytestPOM\testdata\login_data.xlsx"

test_data = get_excel_data(file_path)


class TestLoginExcel:

    @pytest.mark.parametrize("username,password", test_data)
    def test_login_with_excel(self, driver, username, password):

        logger.info("Opening application")
        driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
        time.sleep(3)

        lp = LoginPage(driver)

        logger.info(f"Logging in with {username}")
        lp.login(username=username, password=password)
        time.sleep(2)

        if username == "Admin" and password == "admin123":
            assert "dashboard" in driver.current_url.lower()
            logger.info("Valid login successful")
        else:
            assert "Invalid credentials" in lp.get_error_message()
            logger.info("Invalid login verified")