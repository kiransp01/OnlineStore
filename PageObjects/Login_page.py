# from selenium import webdriver
from selenium.webdriver.common.by import By
import pytest

from Utilities.XLutiles import get_row, read_data, get_column

class LoginPage:

    input_box_user_mail_id = (By.ID, "input-email")
    input_box_passwd = (By.ID, "input-password")
    actual_warning_msg =(By.XPATH,"//div[@class='alert alert-danger alert-dismissible']")
    button_login_click =(By.XPATH, "//input[@value='Login']")

    def __init__(self, driver):
        self.driver = driver

    def fill_login(self,login_data:dict):
        for field_name,data in login_data.items():
          try:
             web_ele= f"{field_name}"
             locator= self.driver.find_element(By.ID,web_ele)
             locator.clear()
             locator.send_keys(data)
          except Exception as e:
              print(f"{field_name} : {e}")

    def invalid_usr_login(self,username,password):
        self.driver.find_element(*self.input_box_user_mail_id).clear()
        self.driver.find_element(*self.input_box_user_mail_id).send_keys(username)
        self.driver.find_element(*self.input_box_passwd).clear()
        self.driver.find_element(*self.input_box_passwd).send_keys(password)
        self.driver.find_element(*self.button_login_click).click()
    #
    #
    # def invalid_usr_login(self,file,sheet_name):
    #     rows= get_row(file, sheet_name)
    #     cols= get_column(file,sheet_name)
    #     for r in range(2,rows+1):
    #         for c in range(1,cols+1):
    #             username= read_data(file,sheet_name,r,1)#["+str(c)+"])
                # passwd = read_data(file,sheet_name,r,2)#["+str(c)+"])
                # # expected_warning= read_data(file,sheet_name,r,3)#["+str(c)+"])
                # self.driver.find_element(self.input_box_user_mail_id).clear()
                # self.driver.find_element(self.input_box_user_mail_id).send_keys(username)
                # self.driver.find_element(self.input_box_passwd).clear()
                # self.driver.find_element(self.input_box_passwd).send_keys(passwd)
                # self.driver.find_element(self.button_login_click).click()

    def get_actual_warning_text(self):
        return self.driver.find_element(self.actual_warning_msg).text


