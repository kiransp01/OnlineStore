import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver_path =r'C:\drivers\chromedriver-win64\chromedriver-win64\chromedriver.exe'
ser_obj = Service(executable_path=driver_path)
ops = webdriver.ChromeOptions()
ops.add_argument("--disable-notifications")
driver = webdriver.Chrome(service=ser_obj, options=ops)

driver.get("https://naveenautomationlabs.com/opencart/")
driver.maximize_window()
driver.implicitly_wait(5)
driver.find_element(By.XPATH,"//span[contains(text(), 'My Account')]").click()
driver.find_element(By.LINK_TEXT,"Register").click()
# reg = driver.find_elements(By.XPATH,"//span[contains(text(), 'My Account')")
# register = Select(reg)
# register.select_by_visible_text("Register")
f_name= driver.find_element(By.XPATH,"//input[@id='input-firstname']")
f_name.send_keys("test0111")

l_name= driver.find_element(By.XPATH,"//input[@id='input-lastname']")
l_name.send_keys("web")

e_mail= driver.find_element(By.XPATH,"//input[@id='input-email']")
e_mail.send_keys("testweb232120@gmail.com")

telephone= driver.find_element(By.XPATH,"//input[@id='input-telephone']")
telephone.send_keys("9164341360")

passwd= driver.find_element(By.XPATH,"//input[@id='input-password']")
passwd.send_keys("123456")

cnfrm_passwd= driver.find_element(By.XPATH,"//input[@id='input-confirm']")
cnfrm_passwd.send_keys("123456")

news_shelter_sub = driver.find_element(By.NAME,"newsletter")
print(news_shelter_sub.is_selected())
news_shelter_sub.click()
print(news_shelter_sub.is_selected())

driver.find_element(By.XPATH,"//input[@name='agree']").click()

driver.find_element(By.XPATH,"//input[@value='Continue']").click()
time.sleep(5)
exp_msg = 'Your Account Has Been Created!'
driver.find_element(By.XPATH,"//*[contains(text(),'Your Account Has Been Created!')]").text.__contains__(exp_msg)
succ_msg = driver.find_element(By.XPATH,"//*[contains(text(),'Congratulations! ')]").text
print(succ_msg)
driver.find_element(By.XPATH,"//a[contains(text(),'Continue')]").click()
time.sleep(5)
wait = WebDriverWait(driver,10)
element = wait.until(EC.visibility_of_element_located((By.XPATH,"//h2[contains(text(),'Returning Customer')")))
confirn_reg = driver.find_element(By.XPATH,"//h2[contains(text(),'Returning Customer')]").text
print(confirn_reg)

time.sleep(5)
driver.close()