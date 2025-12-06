import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.wait import WebDriver, WebDriverWait

driver = webdriver.Chrome()

driver.get("https://naveenautomationlabs.com/opencart/")
driver.maximize_window()

wait = WebDriverWait(driver,5)
driver.find_element(By.XPATH,"//div[@class='container']/div[2]/ul/li[2]").click()
driver.find_element(By.XPATH,"//a[text()='Register']").click()
time.sleep(2)

print("Register user selected")