import pytest
from selenium import webdriver

@pytest.fixture()

def driver():
    driver=webdriver.Edge()
    driver.maximize_window()
    yield driver
    driver.quit()

#pytest .\tests\test_login.py