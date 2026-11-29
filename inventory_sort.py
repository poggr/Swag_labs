#saucedemo inventory page
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from login_function import login
import time

driver = webdriver.Firefox()

driver.maximize_window()

login(driver)
driver.implicitly_wait(20)
# time.sleep(2)

from selenium.webdriver.support.ui import Select

Select(driver.find_element(By.XPATH, "//select[@aria-label='Sort products']")).select_by_value("za")
time.sleep(1)

Select(driver.find_element(By.XPATH, "//select[@aria-label='Sort products']")).select_by_value("lohi")
time.sleep(1)

Select(driver.find_element(By.XPATH, "//select[@aria-label='Sort products']")).select_by_value("hilo")
time.sleep(1)

Select(driver.find_element(By.XPATH, "//select[@aria-label='Sort products']")).select_by_value("az")
time.sleep(2)

assert driver.current_url == "https://www.saucedemo.com/inventory.html", "Not on inventory page"
print("Successfully navigated to inventory page")

driver.quit()