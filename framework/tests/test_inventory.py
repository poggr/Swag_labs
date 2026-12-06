from selenium import webdriver
import pytest
from pages.inventory import Inventorypage
from pages.login import Loginpage

def test_inventory(driver):
    obj = Loginpage(driver)
    obj.open_url("https://www.saucedemo.com/")
    obj.enter_username("standard_user")
    obj.enter_password("secret_sauce")
    obj.click_login()
    inventory = Inventorypage(driver)
    # inventory.click_add_to_cart()
    inventory.add_backpack_to_cart()
    inventory.add_bolt_tshirt_to_cart()
    inventory.add_bike_light_to_cart()
    inventory.add_bolt_tshirt_to_cart()