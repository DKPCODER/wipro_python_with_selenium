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
    driver.get("https://rahulshettyacademy.com/seleniumPractise/#/")
    time.sleep(2)
    yield driver
    driver.quit()

def test_add_all_products(driver):

    # locate product container
    products_container = driver.find_element(By.XPATH, "//div[@class='products']")
    time.sleep(2)

    # find all products inside the container
    all_products = products_container.find_elements(By.XPATH, ".//div[@class='product']")

    print(f"Total Products Found: {len(all_products)}")

    # loop through all products
    for index in range(len(all_products)):
        add_to_cart_btn = driver.find_element(By.XPATH, f"(//div[@class='product'])[{index+1}]//div[3]//button[1]")
        add_to_cart_btn.click()
        print(f"Added product {index+1} to cart")
        time.sleep(1)