from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.maximize_window()

driver.get("https://the-internet.herokuapp.com/javascript_alerts")
time.sleep(2)

# -------- Simple Alert --------
driver.find_element(By.XPATH, "//button[text()='Click for JS Alert']").click()

alert = driver.switch_to.alert
print("Simple Alert Text ->", alert.text)
alert.accept()
time.sleep(2)

# -------- Confirmation Alert --------
driver.find_element(By.XPATH, "//button[text()='Click for JS Confirm']").click()

alert = driver.switch_to.alert
print("Confirmation Alert Text ->", alert.text)
alert.dismiss()   # Cancel
time.sleep(2)

# -------- Prompt Alert --------
driver.find_element(By.XPATH, "//button[text()='Click for JS Prompt']").click()

alert = driver.switch_to.alert
print("Prompt Alert Text ->", alert.text)

alert.send_keys("Hello from Selenium")
time.sleep(1)
alert.accept()   # Accept after typing
time.sleep(2)

driver.quit()