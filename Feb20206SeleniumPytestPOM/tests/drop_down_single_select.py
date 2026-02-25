from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

class Test_Dropdown:

    def test_dropdown(self):
        driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
        driver.maximize_window()

        driver.get("https://trytestingthis.netlify.app/")
        time.sleep(3)

        dropdown = driver.find_element(By.ID, "option")
        sel = Select(dropdown)

        sel.select_by_value("option 2")   # Selecting Option 2

        time.sleep(2)
        driver.quit()