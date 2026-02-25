import os
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

class Test_Download:

    def test_download(self):

        download_path = r"C:\Users\deepa\Downloads"
        file_name = "SACHIN_SHELKE_RESUME.PDF"
        file_path = os.path.join(download_path, file_name)

        # Chrome download settings
        options = webdriver.ChromeOptions()
        prefs = {
            "download.default_directory": download_path,
            "download.prompt_for_download": False,
            "download.directory_upgrade": True,
            "safebrowsing.enabled": True
        }
        options.add_experimental_option("prefs", prefs)

        driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install()),
            options=options
        )

        driver.maximize_window()
        driver.get("https://the-internet.herokuapp.com/download")
        time.sleep(2)

        # Click specific file
        driver.find_element(
            By.XPATH,
            "//a[normalize-space()='SACHIN_SHELKE_RESUME.PDF']"
        ).click()

        # Wait for download
        timeout = 30
        start_time = time.time()

        while not os.path.exists(file_path):
            if time.time() - start_time > timeout:
                driver.quit()
                raise Exception("File not downloaded within timeout")
            time.sleep(1)

        print("File Downloaded Successfully ✅")

        time.sleep(3)
        driver.quit()