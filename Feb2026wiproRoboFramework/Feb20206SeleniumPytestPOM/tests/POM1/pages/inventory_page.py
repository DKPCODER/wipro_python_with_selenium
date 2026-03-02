from selenium.webdriver.common.by import By


class InventoryPage:

    def __init__(self, driver):
        self.driver = driver

    backpack = (By.ID, "add-to-cart-sauce-labs-backpack")
    bike_light = (By.ID, "add-to-cart-sauce-labs-bike-light")
    cart = (By.CLASS_NAME, "shopping_cart_link")

    def add_products(self):
        self.driver.find_element(*self.backpack).click()
        self.driver.find_element(*self.bike_light).click()

    def go_to_cart(self):
        self.driver.find_element(*self.cart).click()