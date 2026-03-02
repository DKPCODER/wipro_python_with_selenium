from selenium.webdriver.common.by import By


class CartPage:

    def __init__(self, driver):
        self.driver = driver

    checkout = (By.ID, "checkout")

    def verify_products(self):
        self.driver.find_element(By.XPATH, "//div[normalize-space()='Sauce Labs Backpack']")
        self.driver.find_element(By.XPATH, "//div[normalize-space()='Sauce Labs Bike Light']")

    def click_checkout(self):
        self.driver.find_element(*self.checkout).click()