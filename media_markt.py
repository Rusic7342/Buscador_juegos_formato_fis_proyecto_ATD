from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import re

# driver = webdriver.Chrome()
driver = webdriver.Edge()
driver.get('https://www.mediamarkt.es/es/')
driver.maximize_window()
nombre = str(input('Introdue el nombre del juego (nombre sin plataforma): '))

time.sleep(2)

cancel_cookies = driver.find_element(by=By.ID, value= 'pwa-consent-layer-deny-all-button')
cancel_cookies.click()

time.sleep(2)

busqueda = driver.find_element(by=By.ID, value='search-form')
busqueda.send_keys(nombre)

time.sleep(2)

sugerencia0 = driver.find_element(by=By.ID, value = 'popup-list-item-0')
sugerencia0.click()
# quedarnos con la primera opción ???

time.sleep(2)

for i in range(7): # página usa lazy_loading, que no permite obtener toda la información al principio
    driver.execute_script('window.scrollBy(0, 700);')

    time.sleep(2)
# suponemos que todos los artículos que nos interesan están en este rango
driver.execute_script('window.scrollTo(0, 0);') # volvemos al pricipio

time.sleep(2)

seccion_articulos = driver.find_element(by=By.ID, value = 'mms-search-productlist')

time.sleep(2)

articulos_lista = seccion_articulos.find_elements(by=By.TAG_NAME, value = 'li')
enlaces = list()

for i, producto in enumerate(articulos_lista):
    enlaces_producto = producto.find_elements(by=By.TAG_NAME, value = 'a')
    try:
        url = enlaces_producto[0].get_attribute('href')
        enlaces.append(url)
    except:
        pass

pestana_actual = driver.current_window_handle

for url in enlaces:
    time.sleep(2)

    driver.switch_to.new_window('tab')

    time.sleep(2)

    driver.get(url)

    time.sleep(2)

    es_juego = False
    clasificacion = driver.find_element(by=By.CSS_SELECTOR, value = 'ol.mms-ui-fPSBzf.mms-ui-bYPztT.mms-ui-giGRiL.mms-ui-ddgOEf.mms-ui-kFYpcG.mms-ui-kFYpcb.mms-ui-hTieoa')
    niveles = clasificacion.find_elements(by=By.TAG_NAME, value = 'li')
    for nivel in niveles:
        nombres = nivel.find_element(by=By.TAG_NAME, value='a').text
        if 'Juegos' in nombres and 'mesa' not in nombres: # para que no salgan puzzles
            es_juego = True
            break
        
    if es_juego:
        infoprec = driver.find_element(By.CSS_SELECTOR, '[data-test~="mms-branded-price"]')
        precio = infoprec.text
        valor = re.findall(r'\d+[,.]\d{2}', precio)
        meta = driver.find_element(By.CSS_SELECTOR, 'meta[property="og:title"]')
        etiqueta = meta.get_attribute('content') # nombre del juego en la página
        plataformas = ['PlayStation 5','PS5','PlayStation 4','PS4','Xbox Series X|S',
            'Xbox Series X','Xbox One','Nintendo Switch 2','Nintendo Switch'] # xs antes de x para que tmb pueda aparecer
        plat = 'desconocido'
        for plataforma in plataformas: # resulta más fácil buscar si aparece alguna de éstas o no
            if plataforma.lower() in etiqueta.lower():
                plat = plataforma
                break

        print('Precio:', valor[0])
        print('Plataforma:', plat)
        print('Juego:', nombre)

    driver.close()
    driver.switch_to.window(pestana_actual)

input()
driver.quit()
