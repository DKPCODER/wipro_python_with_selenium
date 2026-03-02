import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from webdriver_manager.chrome import ChromeDriverManager

class Test_Keyboard:

    def test_keyboard(self):
        driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
        driver.maximize_window()
        driver.get("https://www.facebook.com/")
        time.sleep(3)

        actions = ActionChains(driver)

        # Type HELLO in email using SHIFT
        email = driver.find_element(By.XPATH, "//input[@name='email']")
        actions.move_to_element(email).click() \
               .key_down(Keys.SHIFT) \
               .send_keys("hello") \
               .key_up(Keys.SHIFT) \
               .perform()

        time.sleep(1)

        # CTRL + A (Select All)
        actions.key_down(Keys.CONTROL).send_keys("a").key_up(Keys.CONTROL).perform()
        time.sleep(1)

        # CTRL + C (Copy)
        actions.key_down(Keys.CONTROL).send_keys("c").key_up(Keys.CONTROL).perform()
        time.sleep(1)

        # Click password field
        password = driver.find_element(By.XPATH, "//input[@name='pass']")
        password.click()
        time.sleep(1)

        # CTRL + V (Paste)
        actions.key_down(Keys.CONTROL).send_keys("v").key_up(Keys.CONTROL).perform()
        time.sleep(1)

        # Click Eye icon (Show Password)
        eye = driver.find_element(
            By.XPATH,
            "//input[@name='pass']/ancestor::div//div[@role='button']"
        )
        eye.click()

        time.sleep(6)   # Increased sleep after eye click
        driver.quit()