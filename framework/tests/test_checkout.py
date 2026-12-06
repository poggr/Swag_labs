from pages.cart import Cartpage
from pages.checkout_process import CheckoutInfo
from pages.inventory import Inventorypage
from pages.login import Loginpage


def test_checkout(driver):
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
    cart_page.click_checkout()

    checkout = CheckoutInfo(driver)
    checkout.enter_first_name("Aarav")
    checkout.enter_last_name("Shrestha")
    checkout.enter_zip_code("44600")
    checkout.click_continue_btn()
    checkout.click_finish_btn()
    checkout.click_back_home_btn()

    assert "inventory" in driver.current_url, "Inventory page not loaded"


