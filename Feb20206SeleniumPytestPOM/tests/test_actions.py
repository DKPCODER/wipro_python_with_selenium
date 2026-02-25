import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.action_chains import ActionChains
from webdriver_manager.chrome import ChromeDriverManager

class Test_Actions:

    def test_actions(self):
        driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
        driver.maximize_window()
        driver.get("https://www.amazon.in/")
        time.sleep(5)

        actions = ActionChains(driver)

        # Best Sellers using given XPath
        bestsellers = driver.find_element(
            By.XPATH,
            "//a[@href='/gp/bestsellers/?ref_=nav_cs_bestsellers']"
        )
        actions.double_click(bestsellers).perform()
        time.sleep(3)

        driver.back()
        time.sleep(3)

        # Mobiles using corrected XPath
        mobiles = driver.find_element(
            By.XPATH,
            "//a[normalize-space()='Mobiles']"
        )
        actions.context_click(mobiles).perform()
        time.sleep(3)

        driver.back()
        time.sleep(2)

        # move to Prime
        primes = driver.find_element(By.XPATH, "//span[normalize-space()='Prime']")
        actions.move_to_element(primes).perform()
        time.sleep(2)

        # click and hold on Fresh
        fresh = driver.find_element(By.XPATH, "//span[normalize-space()='Fresh']")
        actions.click_and_hold(fresh).perform()
        time.sleep(2)

        driver.quit()