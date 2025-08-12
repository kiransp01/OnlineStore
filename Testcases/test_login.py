import time
import os
import allure
import pytest
# from selenium.webdriver.common.by import By
from PageObjects.Login_page import LoginPage
import csv

@pytest.mark.smoke
def test_login_01(driver):
    driver.get("https://naveenautomationlabs.com/opencart/index.php?route=account/login")
    data ={'field_name':'patilkirans01@gmail.com',
           'password': 654321}
    login=LoginPage(driver)
    login.fill_login(data)
    time.sleep(2)
    #add validation part


def read_csv():
    with open(r'C:\Users\Admin\Desktop\invalid_usertestdata.csv',newline='') as file:
        reader = csv.DictReader(file)
        return [(row['username'], row['password'], row['expected']) for row in reader]

@pytest.mark.regression
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.parametrize('username,password,expected',read_csv())
def test_login_inalid_data(driver,username,password,expected):
    driver.get("https://naveenautomationlabs.com/opencart/index.php?route=account/login")
    login=LoginPage(driver)
    login.invalid_usr_login(username,password)
    actual_warning =login.get_actual_warning_text()
    time.sleep(2)
    if expected== actual_warning:
        print("Test is pass")

