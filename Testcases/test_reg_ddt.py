import time
import pytest
from selenium.webdriver.common.by import By

from Testcases.regPage_ddt import Reg_page


def test_reg(driver):
    driver.get("https://naveenautomationlabs.com/opencart/index.php?route=account/register")
    reg =Reg_page(driver)
    # data_file = r"C:\\Users\\Admin\\Desktop\\python_test.xlsx"
    reg.fill_details(r'C:\\Users\\Admin\\Desktop\\python_test.xlsx','Sheet2')