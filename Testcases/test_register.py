import time
import pytest
from allure_commons.types import AttachmentType
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
# from selenium import webdriver
from selenium.webdriver.common.by import By
from PageObjects.RegisterPage import FormPage
import allure

@pytest.mark.smoke
@allure.severity(allure.severity_level.NORMAL)
def test_form_filling(driver):

    driver.get("https://naveenautomationlabs.com/opencart/index.php?route=account/register")
    form_data = {'input-firstname' : 'testkiran061',
                 'input-lastname':'patil','input-email': 'patilkirans01@gmail.com1',
                 'input-telephone':9164345102,'input-password':654321,'input-confirm':654321}

    form_page=FormPage(driver)
    form_page.fill_fields_value(form_data)
    time.sleep(5)
    form_page.agree_policy()
    form_page.continue_reg()
    wait = WebDriverWait(driver,10)
    reg_msg =wait.until(EC.visibility_of_element_located((By.XPATH,"//*[@id='content']/h1"))).text
    expect_msg= "Your Account Has Been Created!"
    if reg_msg.__contains__(expect_msg):
        print(expect_msg)
    else:
        allure.attach(driver.get_screenshot_as_png(),name="RegSucc_screen",attachment_type=AttachmentType.PNG)
        print("Restration failed")
    time.sleep(2)
    # assert driver.find_element(By.ID,"input-firstname").get_attribute('firstname')=="testkiran02"

