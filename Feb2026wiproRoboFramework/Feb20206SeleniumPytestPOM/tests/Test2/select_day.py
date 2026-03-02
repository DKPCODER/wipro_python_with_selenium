import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.maximize_window()
wait = WebDriverWait(driver, 10)


driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

wait.until(EC.visibility_of_element_located((By.NAME, "username"))).send_keys("Admin")
driver.find_element(By.NAME, "password").send_keys("admin123")

wait.until(EC.element_to_be_clickable(
    (By.XPATH, "//button[normalize-space()='Login']")
)).click()

wait.until(EC.title_contains("OrangeHRM"))


driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/pim/viewEmployeeList")


wait.until(EC.presence_of_element_located(
    (By.XPATH, "//div[@class='oxd-table-body']")
))

checkboxes = wait.until(EC.presence_of_all_elements_located(
    (By.XPATH, "//div[@class='oxd-table-body']//span[contains(@class,'oxd-checkbox-input')]")
))

for checkbox in checkboxes:
    wait.until(EC.element_to_be_clickable(checkbox))
    checkbox.click()

time.sleep(3)
driver.quit()