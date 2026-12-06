from selenium.webdriver.common.by import By
import pytest
import time
class Inventorypage:
    def __init__(self, driver):
        self.driver = driver
        self.backpack_add_btn = (By.ID, "add-to-cart-sauce-labs-backpack")
        self.bolt_tshirt_add_btn = (By.ID, "add-to-cart-sauce-labs-bolt-t-shirt")
        self.bike_light_add_btn =(By.ID, "add-to-cart-sauce-labs-bike-light")

    def add_backpack_to_cart(self):
        self.driver.find_element(*self.backpack_add_btn).click()
        time.sleep(2)

    def add_bolt_tshirt_to_cart(self):
        self.driver.find_element(*self.bolt_tshirt_add_btn).click()
        time.sleep(2)

    def add_bike_light_to_cart(self):
        self.driver.find_element(*self.bike_light_add_btn).click()
        time.sleep(2)

        