from selenium.webdriver.support.expected_conditions import element_to_be_clickable
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service

driver_path =r'C:\drivers\chromedriver-win64\chromedriver-win64\chromedriver.exe'
ser_obj = Service(executable_path=driver_path)
ops = webdriver.ChromeOptions()
ops.add_argument("--disable-notifications")
driver = webdriver.Chrome(service=ser_obj, options=ops)

driver.get("https://naveenautomationlabs.com/opencart/index.php?route=account/login")
driver.maximize_window()
driver.implicitly_wait(5)
driver.find_element(By.ID,"input-email").clear()
driver.find_element(By.ID,"input-email").send_keys("patilkirans01@gmail.com1")
driver.find_element(By.ID,"input-password").clear()
driver.find_element(By.ID,"input-password").send_keys("654321")
driver.find_element(By.XPATH,"//input[@value='Login']").click()
wait=WebDriverWait(driver,5)

try:
    element1= wait.until(element_to_be_clickable((By.XPATH,"//div[@id='account-account']/div/aside/div/a[13]"))).text
    # element=wait.until(element_to_be_clickable((By.XPATH,"//div[@id='account-account']")))
    print(f"login Succu want to logout: {element1}")
except Exception as e:
    actual_warning= driver.find_element(By.XPATH,"//div[@class='alert alert-danger alert-dismissible']").text
    print(f"{actual_warning}")

#compare with exel and actual msg