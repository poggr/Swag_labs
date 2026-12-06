from selenium import webdriver
import pytest
from pages.sort import Sortpage
from pages.login import Loginpage

def test_sort(driver):
    obj = Loginpage(driver)
    obj.open_url("https://www.saucedemo.com/")
    obj.enter_username("standard_user")
    obj.enter_password("secret_sauce")
    obj.click_login()

    sort_page= Sortpage(driver)
    sort_page.sort_name_z_to_a()
    sort_page.sort_price_low_to_high()
    sort_page.sort_price_high_to_low()
    assert "inventory" in driver.current_url, "Login failed, inventory page not loaded"
