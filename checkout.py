# saucedemo checkout process
from selenium import webdriver
from selenium.webdriver.common.by import By
from login_function import login
import time

driver = webdriver.Edge()
driver.maximize_window()

login(driver)

url = "https://www.saucedemo.com/inventory.html"
driver.get(url)
driver.implicitly_wait(20)

# Adding items to cart
driver.find_element(By.XPATH, "//button[@id='add-to-cart-sauce-labs-backpack']").click()
time.sleep(1)

driver.find_element(By.XPATH, "//button[@id='add-to-cart-sauce-labs-bike-light']").click()
time.sleep(1)

driver.find_element(By.XPATH, "//button[@id='add-to-cart-sauce-labs-bolt-t-shirt']").click()
time.sleep(1)


# Navigate to cart
driver.find_element(By.XPATH, "//a[@class='shopping_cart_link']").click()
time.sleep(1)

driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
time.sleep(2)


# Checkout -> Cancel back to cart -> Checkout again
driver.find_element(By.ID, "checkout").click()
time.sleep(1)

driver.find_element(By.ID, "cancel").click()
time.sleep(2)

driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
time.sleep(2)

driver.find_element(By.ID, "checkout").click()
time.sleep(2)


# Fill info and continue 
driver.find_element(By.ID, "first-name").send_keys("Ethan")
driver.find_element(By.ID, "last-name").send_keys("Parker")
driver.find_element(By.ID, "postal-code").send_keys("10001")
time.sleep(2)

driver.find_element(By.ID, "continue").click()
time.sleep(2)

driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
time.sleep(2)


# Cancel back to inventory
driver.find_element(By.ID, "cancel").click()
time.sleep(2)

#validation
assert driver.current_url == "https://www.saucedemo.com/inventory.html", "Not on inventory page"
print("Successfully navigated to inventory page")


# Navigate to cart
driver.execute_script("window.scrollTo(0,0)") #to scroll to top
time.sleep(2) 

driver.find_element(By.XPATH, "//a[@class='shopping_cart_link']").click()
time.sleep(1)

driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
time.sleep(2)


# Checkout -> Cancel back to cart -> Checkout again
driver.find_element(By.ID, "checkout").click()
time.sleep(1)

#fill info and finish
driver.find_element(By.ID, "first-name").send_keys("Ethan")
driver.find_element(By.ID, "last-name").send_keys("Parker")
driver.find_element(By.ID, "postal-code").send_keys("10001")
time.sleep(2)

driver.find_element(By.ID, "continue").click()
time.sleep(2)

driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
time.sleep(2)

driver.find_element(By.ID, "finish").click()
time.sleep(2)

#Validation
assert driver.current_url == "https://www.saucedemo.com/checkout-complete.html", "Not on checkout complete page"
print("Successfully checked out")


#generate pdf
# driver.find_element(By.ID, "generate-pdf-order").click()
# time.sleep(2)

#Navigate back to inventory
driver.find_element(By.ID, "back-to-products").click()
time.sleep(2)

#Validations
assert driver.current_url == "https://www.saucedemo.com/inventory.html", "Not on inventory page"
print("Successfully navigated to inventory page")

driver.quit()