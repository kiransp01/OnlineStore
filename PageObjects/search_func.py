from selenium import webdriver
from selenium.webdriver.common.by import By
class Search:


    input_search_box= (By.ID,"")

    def __init__(self,driver):
        self.driver=driver

    def product_search(self):
        self.driver.find_element(input_search_box)
        