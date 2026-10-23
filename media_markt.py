from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import re

# driver = webdriver.Chrome()
driver = webdriver.Edge()
driver.get("https://www.mediamarkt.es/es/")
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

for i in range(5): # página ua lazy_loading, que no permite obtener toda la infirmación al principio
    driver.execute_script(
        "window.scrollBy(0, 500);"
    )
    time.sleep(2)
#hay que scrolear la entera para cargarla entera
driver.execute_script("window.scrollTo(0, 0);")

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
        if 'Juegos' in nombres:
            es_juego = True
            break
        
    if es_juego:
        infoprec = driver.find_element(By.CSS_SELECTOR, '[data-test~="mms-branded-price"]')
        precio = infoprec.text.split("\n")[3]
        valor = re.findall(r"\d\d?,\d\d", precio)
        meta = driver.find_element(By.CSS_SELECTOR, 'meta[property="og:title"]')
        etiqueta = meta.get_attribute("content")
        m = re.search(rf"(?P<plataforma>.*?)(?P<titulo>{re.escape(nombre)})", etiqueta, re.DOTALL)
        plat = m.group('plataforma').strip()
        tit = m.group('titulo')
        print(valor[0])
        print(plat)
        print(tit)
        es_juego = False


    driver.close()
    driver.switch_to.window(pestana_actual)

input()
driver.quit()
