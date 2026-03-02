import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

class Test_Upload:

    def test_upload(self):
        driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
        driver.maximize_window()

        driver.get("https://the-internet.herokuapp.com/upload")
        time.sleep(2)

        file_path = r"C:\Users\deepa\Downloads\Assignment_Selenium_with_Python_Day_10.docx"

        upload_input = driver.find_element(By.XPATH, "//input[@id='file-upload']")
        upload_input.send_keys(file_path)

        driver.find_element(By.XPATH, "//input[@id='file-submit']").click()
        time.sleep(2)

        assert driver.find_element(By.XPATH, "//h3").text == "File Uploaded!"

        time.sleep(3)
        driver.quit()