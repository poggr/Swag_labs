from selenium import webdriver
import pytest
from pages.cart import Cartpage
from pages.inventory import Inventorypage
from pages.login import Loginpage

def test_cart(driver):
    obj = Loginpage(driver)
    obj.open_url("https://www.saucedemo.com/")
    obj.enter_username("standard_user")
    obj.enter_password("secret_sauce")
    obj.click_login()

    inventory_page = Inventorypage(driver)
    inventory_page.add_bike_light_to_cart()
    inventory_page.add_bolt_tshirt_to_cart()

    cart_page = Cartpage(driver)
    cart_page.click_cart_icon()
    cart_page.remove_bike_light_from_cart()
    cart_page.click_continue_shopping()

    inventory_page.add_backpack_to_cart()
    cart_page.click_cart_icon()
    cart_page.click_checkout()
    assert "checkout-step-one" in driver.current_url, "Checkout step one page did not load"
