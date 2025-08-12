# from selenium import webdriver
from selenium.webdriver.common.by import By
from Utilities.XLutiles import get_row, read_data


class Reg_page:

    def __init__(self,driver):
        self.driver = driver

    def fill_details(self, data_file, sheet_name ):
        rows = get_row(data_file,sheet_name)
        for r in range(2,rows+1):
            first_nam = read_data(data_file,sheet_name,r,1)
            last_nam = read_data(data_file,sheet_name,r,2)
            self.driver.find_element(By.ID,'input-firstname').clear()
            self.driver.find_element(By.ID, 'input-firstname').send_keys(first_nam)

            self.driver.find_element(By.ID, 'input-lastname').clear()
            self.driver.find_element(By.ID, 'input-lastname').send_keys(last_nam)


