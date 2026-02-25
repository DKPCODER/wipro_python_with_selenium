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

        driver.get("https://rahulshettyacademy.com/AutomationPractice/")
        time.sleep(3)

        dropdown = driver.find_element(By.ID, "dropdown-class-example")
        sel = Select(dropdown)
        sel.select_by_index(1)
        time.sleep(2)
        sel.select_by_index(2)
        time.sleep(3)
        sel.select_by_index(3)
        time.sleep(3)# selects Option1 (index starts from 0)

        time.sleep(2)
        driver.quit()