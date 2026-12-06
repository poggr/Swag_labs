from selenium.webdriver.common.by import By
import time

class Sortpage:
    def __init__(self, driver):
        self.driver = driver
        self.dropdown = (By.XPATH, "//select[@aria-label='Sort products']")
        self.name_z_to_a = (By.XPATH, "//select[@data-test='product-sort-container']/option[@value='za']")
        self.price_low_to_high = (By.XPATH, "//select[@data-test='product-sort-container']/option[@value='lohi']")
        self.price_high_to_low = (By.XPATH, "//select[@data-test='product-sort-container']/option[@value='hilo']")      


    def sort_name_a_to_z(self):
        self.driver.find_element(*self.dropdown).click()
        time.sleep(1)
        self.driver.find_element(*self.name_a_to_z).click()
        time.sleep(2)

    def sort_name_z_to_a(self):
        self.driver.find_element(*self.dropdown).click()
        time.sleep(1)
        self.driver.find_element(*self.name_z_to_a).click()
        time.sleep(2)

    def sort_price_low_to_high(self):
        self.driver.find_element(*self.dropdown).click()
        time.sleep(1)
        self.driver.find_element(*self.price_low_to_high).click()
        time.sleep(2)

    def sort_price_high_to_low(self):
        self.driver.find_element(*self.dropdown).click()
        time.sleep(1)
        self.driver.find_element(*self.price_high_to_low).click()
        time.sleep(2)