import time
from selenium.webdriver.common.by import By


class CheckoutInfo:
    def __init__(self, driver):
        self.driver = driver
        self.first_name = (By.ID, "first-name")
        self.last_name = (By.ID, "last-name")
        self.zip_code = (By.ID, "postal-code")
        self.cancel_btn = (By.ID, "cancel")
        self.continue_btn = (By.ID, "continue")
        self.finish_btn = (By.ID, "finish")
        self.back_home_btn = (By.ID, "back-to-products")

    def enter_first_name(self, first_name):
        self.driver.find_element(*self.first_name).send_keys(first_name)
        time.sleep(2)

    def enter_last_name(self, last_name):
        self.driver.find_element(*self.last_name).send_keys(last_name)
        time.sleep(2)

    def enter_zip_code(self, zip_code):
        self.driver.find_element(*self.zip_code).send_keys(zip_code)
        time.sleep(2)

    def click_cancel_btn(self):
        self.driver.find_element(*self.cancel_btn).click()
        time.sleep(2)

    def click_continue_btn(self):
        self.driver.find_element(*self.continue_btn).click()
        time.sleep(2)

    def click_finish_btn(self):
        self.driver.find_element(*self.finish_btn).click()
        time.sleep(2)

    def click_back_home_btn(self):
        self.driver.find_element(*self.back_home_btn).click()
        time.sleep(2)