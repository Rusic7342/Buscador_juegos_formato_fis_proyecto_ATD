from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import re

inicio = time.time()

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
time.sleep(0.4)
for checkbox in checkboxsvideoj[:3]:
    time.sleep(0.4)
    checkbox.click()

resultados={}

while True:
    time.sleep(0.5)
    
    for _ in range(5):
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight)")
        time.sleep(0.2)

    time.sleep(0.5)
    
    juegos = driver.find_elements(by=By.CLASS_NAME, value = 'ProductListCard-module-scss-module__VLNX9W__card')
    for card in juegos:


        nombre = card.find_elements(By.CSS_SELECTOR, '[class*="__title"]')
        
        plataforma = card.find_elements(By.CSS_SELECTOR, '[class*="allPlatforms"]')
        
        precio = card.find_elements(By.CSS_SELECTOR, '[class*="pricesGroup"] span')

        preciohecho= [p.text for p in precio if p.text.strip()]

        enlace = card.find_element(By.CSS_SELECTOR, 'a[href*="/"]')
        href = enlace.get_attribute("href")

        try:
            id_juego = re.search(r'/(\d+)$', href).group(1)
        except:
            pass
            
        if preciohecho == ['3,00€'] or preciohecho == ['5,00€'] or preciohecho == ['10,00€']:
            precio = card.find_elements(By.CSS_SELECTOR, '[class*="finalPriceBlock"]')


            texto = precio[0].text.strip().splitlines()
            importes = re.findall(r'\d+,\d{2}€', precio[0].text)
            preciohecho = [importes[-1]]
            
            
        
        resultados[id_juego]=(re.sub(r"\s+", " ", nombre[0].text).strip(),plataforma[0].text, preciohecho[-1])


    time.sleep(0.7)
    
    siguiente = driver.find_elements(by=By.CLASS_NAME, value = 'Pagination-module-scss-module__osRnkW__navButton')
    siguiente = siguiente[1]
    
    if siguiente.get_attribute("disabled") is not None:
        break

    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", siguiente)
    time.sleep(0.3)
    driver.execute_script("arguments[0].click();", siguiente)
    time.sleep(2)

    
   
fin = time.time()

tiempo_total = fin - inicio

print(f"Tiempo de ejecución: {tiempo_total:.2f} segundos")
print(len(resultados))
print(resultados)
