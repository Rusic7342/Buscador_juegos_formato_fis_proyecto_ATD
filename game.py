from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Firefox()
driver.get("https://www.game.es")
driver.maximize_window()

try:
    aceptar = driver.find_element(by=By.ID, value="didomi-notice-agree-button")
    aceptar.click()
except:
    pass


menu = driver.find_elements(by=By.CSS_SELECTOR, value="button")
menu[1].click()

time.sleep(1)

consolasyvideojuegos = driver.find_element(by=By.CLASS_NAME, value = 'NavMenu-module-scss-module__BmhVoW__categoryItem')
consolasyvideojuegos.click()

time.sleep(0.3)

subcategorias = driver.find_elements(by=By.CLASS_NAME, value = 'NavMenu-module-scss-module__BmhVoW__subcategoryLeft')
for subcat in subcategorias:
    if subcat.text == 'Videojuegos':
        subcat.click()

entradavideojuegos = driver.find_element(by=By.CSS_SELECTOR, value = 'a[href="/consolas-y-videojuegos/videojuegos"]')
entradavideojuegos.click()

time.sleep(1)

checkboxsvideoj = driver.find_elements(by=By.CLASS_NAME, value = 'Checkbox-module-scss-module__rWtgGW__customBox')
time.sleep(0.2)
for checkbox in checkboxsvideoj[:3]:
    time.sleep(0.2)
    checkbox.click()

while True:
    time.sleep(0.5)
    
    for _ in range(5):
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight)")
        time.sleep(0.1)

    time.sleep(0.3)
    
    juegos = driver.find_elements(by=By.CLASS_NAME, value = 'ProductListCard-module-scss-module__VLNX9W__card')
    for info in juegos:
        print(info.text)
        print('_______')

    time.sleep(0.5)
    
    siguiente = driver.find_elements(by=By.CLASS_NAME, value = 'Pagination-module-scss-module__osRnkW__navButton')
    siguiente = siguiente[1]
    
    if siguiente.get_attribute("disabled") is not None:
        break

    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", siguiente)
    time.sleep(0.3)
    driver.execute_script("arguments[0].click();", siguiente)
    time.sleep(1.5)
    
