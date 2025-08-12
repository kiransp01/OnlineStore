from selenium import  webdriver
from selenium.webdriver.common.by import By

class FormPage:

    def __init__(self,driver):
        self.driver=driver

##dynamically fill fields by dynamic xpath

    def fill_fields_value(self,form_data:dict):

        for field_name,value in form_data.items():
            try:
                xpath= f"{field_name}"
                web_ele=self.driver.find_element(By.ID,xpath)
                web_ele.clear()
                web_ele.send_keys(value)
            except Exception as e:
                print(f"error filing {field_name}:{e}")

    def agree_policy(self):
        self.driver.find_element(By.XPATH,"//input[@name='agree']").click()

    def continue_reg(self):
        self.driver.find_element(By.XPATH,"//input[@type='submit']").click()
