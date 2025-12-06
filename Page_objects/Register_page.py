from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.wait import WebDriverWait
from Page_objects.BasePage import Base_page

class Register_user(Base_page):

    my_acc_cat = "//div[@class='container']/div[2]/ul/li[2]"
    button_user_reg = "//a[text()='Register']"

    def __init__(self,driver):
        super().__init__(driver)

    def get_title(self):
        return self.driver.title

    def click_register(self):
        ops = Base_page(self.driver)
        ops.click(self.my_acc_cat)

    def select_register(self):
        self.driver.find_element(By.XPATH,self.button_user_reg).click()
