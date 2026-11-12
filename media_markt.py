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
                producto = etiqueta.replace(plataforma, '')
                break
        # había un caso muy feo 'Juego NINTENDO SWITCH 2 Assassin’s Creed Shadows (Game Key Card) | Mediamarkt' o algo así
        producto = producto.strip()
        producto = producto.replace('Juego', '')
        producto = producto.replace('|', '')
        producto = producto.split(',')[0]
        producto = producto.replace('Mediamarkt', '')
        producto = producto.strip()
        producto = producto.title() # pone todo en minusc menos las primeras letras de las palabras
        #en la versión anteriror lo comparamos palabra a palabra y perdemos 2, 4, 5, X, S si estan en el nombre de juego
        for plataforma in plataformas: 
            producto = re.sub(re.escape(plataforma), '', producto, flags=re.IGNORECASE)
        producto = producto.strip()
        nuestro = True
        nombre_limpio = re.sub(r"['\u2019]", '', nombre.lower()) # para que no se tengan en cuenta ' y ’; sin " no funciona ya que hay una dentro y se confunde
        producto_limpio = re.sub(r"['\u2019]", '', producto.lower()) # para que no se tengan en cuenta ' y ’
        l_nombre = re.findall(r'\w+', nombre_limpio.lower())
        l_producto = re.findall(r'\w+', producto_limpio.lower())
        for n in l_nombre:
            if n not in l_producto:
                nuestro = False
                break
        if nuestro:
            print('Precio:', valor[0])
            print('Plataforma:', plat)
            print('Juego:', producto)
            print(10*'-')

    driver.close()
    driver.switch_to.window(pestana_actual)

input()
driver.quit()
