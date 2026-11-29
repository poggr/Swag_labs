#saucedemo add and remove from cart 
from selenium import webdriver
from selenium.webdriver.common.by import By
from login_function import login
import time

driver = webdriver.Chrome()

driver.maximize_window()

login(driver)

url ="https://www.saucedemo.com/inventory.html"
driver.get(url)
driver.implicitly_wait(20)

driver.find_element(By.XPATH, '//*[@id="item_4_title_link"]/div').click()
time.sleep(1)
driver.find_element(By.ID, "add-to-cart").click()
time.sleep(2)

driver.find_element(By.ID, "back-to-products").click()
time.sleep(2)

driver.find_element(By.XPATH, "//button[@id='add-to-cart-sauce-labs-bike-light']").click()
time.sleep(1)

driver.find_element(By.XPATH, "//button[@id='add-to-cart-sauce-labs-bolt-t-shirt']").click()
time.sleep(1)

driver.find_element(By.XPATH, "//button[@id='remove-sauce-labs-bike-light']").click()
time.sleep(1)

driver.find_element(By.XPATH, '//*[@id="item_4_title_link"]/div').click()
time.sleep(1)
driver.find_element(By.XPATH, "//button[@name='remove']").click()
time.sleep(2)

driver.find_element(By.ID, "back-to-products").click()
time.sleep(2)

assert "inventory" in driver.current_url, "Not on Inventory page"
print("Successfully navigated to Inventory page")
driver.quit()