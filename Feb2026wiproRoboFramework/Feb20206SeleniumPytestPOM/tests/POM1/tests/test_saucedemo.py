import pytest
from Feb20206SeleniumPytestPOM.tests.POM1.pages.inventory_page import InventoryPage
from Feb20206SeleniumPytestPOM.tests.POM1.pages.checkout_page import CheckoutPage
from Feb20206SeleniumPytestPOM.tests.POM1.pages.login_page import LoginPage
from Feb20206SeleniumPytestPOM.tests.POM1.pages.cart_page import CartPage
from Feb20206SeleniumPytestPOM.tests.POM1.pages.overview_page import OverviewPage
from Feb20206SeleniumPytestPOM.utilities.logger import get_logger
from Feb20206SeleniumPytestPOM.utilities.excel_utils import get_excel_data


logger = get_logger()

file_path = r"C:\Users\deepa\OneDrive\Desktop\Python_Project\Feb20206SeleniumPytestPOM\testdata\login_data.xlsx"
test_data = get_excel_data(file_path)


class TestSauceDemo:

    @pytest.mark.parametrize("username,password", test_data)
    def test_complete_order_flow(self, driver, username, password):

        logger.info("Starting SauceDemo Test")

        login = LoginPage(driver)
        login.login(username, password)

        inventory = InventoryPage(driver)
        inventory.add_products()
        inventory.go_to_cart()

        cart = CartPage(driver)
        cart.verify_products()
        cart.click_checkout()

        checkout = CheckoutPage(driver)
        checkout.enter_details("Deepak Kumar", "Prabhat", "811317")

        overview = OverviewPage(driver)
        overview.finish_order()

        assert overview.verify_success()
        logger.info("Order completed successfully")