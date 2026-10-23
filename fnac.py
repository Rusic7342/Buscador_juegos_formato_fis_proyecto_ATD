from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys 

import time

# driver = webdriver.Chrome()
driver = webdriver.Edge()
driver.get("https://www.google.com/")
driver.maximize_window()

time.sleep(2)

driver.execute_script("window.scrollBy(0, 500);")
cancel_cookies = driver.find_element(by=By.ID, value= 'L2AGLb')
cancel_cookies.click()

time.sleep(2)

busqueda = driver.find_element(by=By.ID, value='ti6dpd')
busqueda.send_keys('site:fnac.com wolverine ps5')
busqueda.send_keys(Keys.RETURN)

input()
driver.quit()