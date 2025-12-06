from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriver
from selenium.webdriver.support.ui import Select

class Base_page:

    def __init__(self,driver):
        self.driver = driver

    def type(self,locator,text):
        self.driver.find_element(By.XPATH,locator).clear()
        self.driver.find_element(By.XPATH,locator).send_keys(text)

    def click(self,locator):
        element = self.driver.find_element(By.XPATH,locator)
        element.click()

