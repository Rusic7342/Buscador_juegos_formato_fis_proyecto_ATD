from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://www.game.es/")
driver.maximize_window()

cookies = driver.find_element(by = By.ID, value = 'didomi-notice-agree-button')
cookies.click()

videojuegos = driver.find_element(by = By.XPATH, value = "/html/body/main/div/section[6]/div/div[1]/a")
driver.execute_script("arguments[0].scrollIntoView({block:'center'});",videojuegos)
time.sleep(4)
videojuegos.click()
