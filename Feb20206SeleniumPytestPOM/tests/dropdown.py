from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

class Test_Dropdown:

    def test_dropdown(self):
        driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))


        driver.get("https://rahulshettyacademy.com/AutomationPractice/")
        time.sleep(3)

        dropdown = driver.find_element(By.ID, "dropdown-class-example")
        sel = Select(dropdown)
        sel.select_by_visible_text("Option1")
        time.sleep(3)
        sel.select_by_visible_text("Option2")
        time.sleep(3)
        sel.select_by_visible_text("Option3")

        time.sleep(5)
        driver.quit()