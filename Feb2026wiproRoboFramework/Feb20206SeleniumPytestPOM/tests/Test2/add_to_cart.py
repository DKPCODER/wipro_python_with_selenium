import time
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


@pytest.fixture
def driver():
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.maximize_window()
    driver.get("https://www.saucedemo.com/")

    yield driver
    driver.quit()


def test_labsession(driver):

    driver.find_element(By.ID, "user-name").send_keys("standard_user")

    driver.find_element(By.ID, "password").send_keys("secret_sauce")


    driver.find_element(By.ID, "login-button").click()


    driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
    time.sleep(2)

    driver.find_element(By.ID, "add-to-cart-sauce-labs-bike-light").click()
    time.sleep(2)

    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
    time.sleep(2)

    assert driver.find_element(By.XPATH, "//div[normalize-space()='Sauce Labs Backpack']")
    time.sleep(2)

    assert driver.find_element(By.XPATH, "//div[normalize-space()='Sauce Labs Bike Light']")
    time.sleep(2)

    driver.find_element(By.ID, "checkout").click()
    time.sleep(2)

    driver.find_element(By.ID, "first-name").send_keys("Deepak kumar")
    time.sleep(2)

    driver.find_element(By.ID, "last-name").send_keys("Prabhat")
    time.sleep(2)

    driver.find_element(By.ID, "postal-code").send_keys("811317")
    time.sleep(2)

    driver.find_element(By.ID, "continue").click()
    time.sleep(2)

    driver.find_element(By.ID, "finish").click()
    time.sleep(2)

    assert driver.find_element(By.XPATH, "//h2[normalize-space()='Thank you for your order!']")
    time.sleep(2)