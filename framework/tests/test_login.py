
import pytest
from pages.login import Loginpage
   
@pytest.mark.parametrize("username, password", [
    ("standard_user", "secret_sauce"),
    ("locked_out_user", "secret_sauce"),
    ("problem_user", "secret_sauce"),
    ("performance_glitch_user", "secret_sauce"),
    ("invalid_user", "invalid_password")
])


def test_login(driver, username, password):
    login = Loginpage(driver)
    login.open_url("https://www.saucedemo.com/")
    login.enter_username(username)
    login.enter_password(password)
    login.click_login()
    assert "inventory" in driver.current_url, "Login failed, inventory page not loaded"
