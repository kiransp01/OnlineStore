import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.wait import WebDriver
# from Page_objects.BasePage import Base_page
from Page_objects.Register_page import Register_user
import pytest

from utility.customlogger import Logen
from utility.readProperties import ReadConfig

class Test_Register:
    Base_url = ReadConfig.getBaseUrl()

    logger = Logen.loggen()

    def test_register(self,driver):
        self.logger.info("****title verification started***")
        driver.get(self.Base_url)
        reg = Register_user(driver)
        act_title = reg.get_title()

        # assert 'Your Store' in act_title , f'browser loaded :{act_title}'
        assert 'Your Store' in act_title , f'browser loaded :{act_title}'
        print("**title verification completed****")


    def test_userRegister(self,driver):
        self.logger.info("****test Register user started***")
        driver.get(self.Base_url)
        reg_choice = Register_user(driver)
        reg_choice.click_register()
        time.sleep(2)
        self.logger.info("******Register option not clickable******")
        reg_choice.select_register()
        print("Register option is selected")

