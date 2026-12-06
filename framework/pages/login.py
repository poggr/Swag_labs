from selenium.webdriver.common.by import By
import pytest
import logging
import time

class Loginpage:
    def __init__(self, driver):
        self.driver = driver
        self.username=(By.ID,"user-name")
        self.password=(By.ID, "password")
        self.login_button=(By.ID, "login-button")

    def open_url(self,url):
           self.driver.get(url)
           time.sleep(2)

    def enter_username(self, username):
            self.driver.find_element(*self.username).send_keys(username)
            time.sleep(2)

    def enter_password(self, password):
                self.driver.find_element(*self.password).send_keys(password)
                time.sleep(2)

    def click_login(self):
           self.driver.find_element(*self.login_button).click()
           time.sleep(2)
        #    logging.info("Login button clicked successfully")
        #    logging.warning("Login button is not clicked")
        #    logging.error("Login button is not clicked")



