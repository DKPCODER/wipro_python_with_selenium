from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException, ElementNotInteractableException
from webdriver_manager.chrome import ChromeDriverManager

class Test_Waits:

    def test_waits(self):

        driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
        driver.get("https://www.facebook.com/")
        driver.maximize_window()

        # ✅ Implicit Wait
        driver.implicitly_wait(5)

        # ✅ Explicit Wait
        wait = WebDriverWait(driver, 10)
        email = wait.until(
            EC.visibility_of_element_located((By.XPATH, "//input[@name='email']"))
        )
        email.send_keys("Deepak")

        # ✅ Fluent Wait (Custom polling + ignored exceptions)
        errors = (NoSuchElementException, ElementNotInteractableException)

        fluent_wait = WebDriverWait(
            driver,
            timeout=10,
            poll_frequency=2,
            ignored_exceptions=errors
        )

        password = fluent_wait.until(
            EC.element_to_be_clickable((By.XPATH, "//input[@name='pass']"))
        )
        password.send_keys("Password123")

        driver.quit()