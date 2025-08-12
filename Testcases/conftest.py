import pytest
from selenium import webdriver


@pytest.fixture()
def driver():
    print("/n Launching chrome browser")
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    print("/n Tear-down Closing application")
    driver.close()

##advance usage of conftest.py
