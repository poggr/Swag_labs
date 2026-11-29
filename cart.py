#saucedemo cart process
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from login_function import login
import time

driver = webdriver.Edge()

driver.maximize_window()

login(driver)

url ="https://www.saucedemo.com/inventory.html"
driver.get(url)
driver.implicitly_wait(20)


driver.find_element(By.XPATH, "//button[@id='add-to-cart-sauce-labs-backpack']").click()
time.sleep(1)

driver.find_element(By.XPATH, "//button[@id='add-to-cart-sauce-labs-bike-light']").click()
time.sleep(1)

driver.find_element(By.XPATH, "//button[@id='add-to-cart-sauce-labs-bolt-t-shirt']").click()
time.sleep(1)

driver.find_element(By.XPATH, "//a[@aria-label='Cart, 3 items']").click()
time.sleep(1)

driver.execute_script("window.scrollTo(0,document.body.scrollHeight);") #(x,y) Yaxis for vertical scroll
time.sleep(2)

driver.find_element(By.ID, "continue-shopping").click()
time.sleep(1)

driver.execute_script("window.scrollTo(0,0)") #to scroll to top
time.sleep(2)

driver.find_element(By.XPATH, "//a[@aria-label='Cart, 3 items']").click()
time.sleep(1)

driver.find_element(By.XPATH, "//button[@id='remove-sauce-labs-bolt-t-shirt']").click()
time.sleep(1)

driver.execute_script("window.scrollTo(0,document.body.scrollHeight);") #(x,y) Yaxis for vertical scroll
time.sleep(2)

wait = WebDriverWait(driver, 10)
checkout_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@id='checkout']")))
checkout_button.click()
time.sleep(2)

assert driver.current_url =="https://www.saucedemo.com/checkout-step-one.html", "Not on checkout step one page"
print("Successfully navigated to the page")
driver.quit()