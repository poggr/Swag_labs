#saucedemo login page
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()

driver.maximize_window()

#Navigate to url
url ="https://www.saucedemo.com/"
driver.get(url)
driver.implicitly_wait(20)
# time.sleep(2)

#Locators
wait = WebDriverWait(driver, 10)

username = wait.until(EC.visibility_of_element_located((By.ID, "user-name")))
password = wait.until(EC.visibility_of_element_located((By.ID, "password")))
login_button = wait.until(EC.element_to_be_clickable((By.ID, "login-button")))

#Actions
username.send_keys("standard_user")
time.sleep(2)
password.send_keys("secret_sauce")
time.sleep(1)

login_button.screenshot("Login_button.png")
login_button.click()
time.sleep(2)

assert driver.current_url =="https://www.saucedemo.com/inventory.html", "Login unsucessfull"
print("Login Successful")


driver.quit()
