import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

class Test_DatePicker:

    def test_date_picker(self):

        driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
        driver.maximize_window()
        driver.implicitly_wait(3)

        driver.get("https://jqueryui.com/datepicker/")
        time.sleep(2)

        # Switch to iframe
        frame = driver.find_element(By.XPATH, "//iframe[@class='demo-frame']")
        driver.switch_to.frame(frame)

        # Click on date input
        driver.find_element(By.XPATH, "//input[@id='datepicker']").click()
        time.sleep(2)

        # Select date 21
        driver.find_element(By.XPATH, "//a[text()='21']").click()
        time.sleep(2)

        # Switch back to main page
        driver.switch_to.default_content()

        driver.quit()