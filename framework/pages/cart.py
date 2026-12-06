from selenium.webdriver.common.by import By
import time

class Cartpage:
    def __init__(self, driver):
        self.driver = driver
        self.cart_icon = (By.XPATH, "//a[@data-test='shopping-cart-link']")
        self.bike_light_remove_btn =(By.ID, "remove-sauce-labs-bike-light")
        self.continue_shopping_btn =(By.ID, "continue-shopping")
        self.checkout_btn =(By.XPATH, "//button[@id='checkout']")

    def click_cart_icon(self):
        self.driver.find_element(*self.cart_icon).click()
        time.sleep(2)

    def remove_bike_light_from_cart(self):
        self.driver.find_element(*self.bike_light_remove_btn).click()
        time.sleep(2)

    def click_continue_shopping(self):
        self.driver.find_element(*self.continue_shopping_btn).click()
        time.sleep(2)

    def click_checkout(self):
        self.driver.find_element(*self.checkout_btn).click()
        time.sleep(2)
