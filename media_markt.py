from selenium import webdriver
from selenium.webdriver.common.by import By

import time
import re

def busqueda_media_merkt(nombre):
    """
    Este método busca el juego que pide el usuarion en página https://www.mediamarkt.es/es/
    obtiene nombre de juego a buscar (string) y devuelve un diccionario donde 

    Priero lo que hace (después de maximizar la ventana y aceptar cookies) es introducir el nombre
    """
    driver = webdriver.Edge()
    driver.get('https://www.mediamarkt.es/es/')
    driver.maximize_window()
    resultado = dict()

    time.sleep(2)

    cancel_cookies = driver.find_element(by=By.ID, value= 'pwa-consent-layer-deny-all-button')
    cancel_cookies.click()

    time.sleep(2)

    busqueda = driver.find_element(by=By.ID, value='search-form')
    busqueda.send_keys(nombre)

    time.sleep(2)

    sugerencia0 = driver.find_element(by=By.ID, value = 'popup-list-item-0')
    sugerencia0.click()
    # nos quedamos con la primera opción ya que suponemos que usuario intruce bien el nemobre

    time.sleep(2)

    for i in range(7): # página usa lazy_loading, que no permite obtener toda la información al principio
        driver.execute_script('window.scrollBy(0, 700);')

        time.sleep(2)
    # suponemos que todos los artículos que nos interesan están en este rango
    driver.execute_script('window.scrollTo(0, 0);') # volvemos al pricipio

    time.sleep(2)

    seccion_articulos = driver.find_element(by=By.ID, value = 'mms-search-productlist')

    time.sleep(2)

    lista_de_articulos = seccion_articulos.find_elements(by=By.TAG_NAME, value = 'li')
    enlaces_de_articulos = list()

    for producto in lista_de_articulos:
        enlaces_de_producto = producto.find_elements(by=By.TAG_NAME, value = 'a')
        try:
            url = enlaces_de_producto[0].get_attribute('href')
            enlaces_de_articulos.append(url)
        except:
            pass

    pestana_actual = driver.current_window_handle

    count = 0

    for url in enlaces_de_articulos:
        time.sleep(2)

        driver.switch_to.new_window('tab')

        time.sleep(2)

        driver.get(url)

        time.sleep(2)

        """
        en este bloque estamos comprobando que producto/articulo que hemos encontrado
        efectivamente es videojuego
        """
        es_videojuego = False
        clasificacion = driver.find_element(by=By.CSS_SELECTOR, 
                value = 'ol.mms-ui-fPSBzf.mms-ui-bYPztT.mms-ui-giGRiL.mms-ui-ddgOEf.mms-ui-kFYpcG.mms-ui-kFYpcb.mms-ui-hTieoa')
        sub_clases = clasificacion.find_elements(by=By.TAG_NAME, value = 'li')
        for nivel in sub_clases:
            nombre_nivel = nivel.find_element(by=By.TAG_NAME, value='a').text
            if 'Juegos' in nombre_nivel and 'mesa' not in nombre_nivel: # para que no salgan puzzles
                es_videojuego = True
                break
            
        if es_videojuego:
            """
            Ya estamos seguros de que la página donde estamos nos interesa entonces podemos empezar a sacar información de interés
            """
            precio = driver.find_element(by = By.CSS_SELECTOR, 
                value ="span.mms-ui-eZrDh.mms-ui-diFcAJ.mms-ui-dYniYx.mms-ui-cOYWQO.mms-ui-jXSfKH.mms-ui-gnlqYH.mms-ui-RVUSp.mms-ui-cbkwRf.mms-ui-kFYoVQ").text
            # hay que poner este selector para que detecte las ofertas
            # éste es tanto para precio habitual como para ofertas
            valor = re.findall(r'\d+[,.]\d{2}', precio)
            meta = driver.find_element(By.CSS_SELECTOR, 'meta[property="og:title"]')
            etiqueta = meta.get_attribute('content') # nombre del juego en la página
            lista_de_plataformas_posibles = ['PlayStation 5','PS5','PlayStation 4','PS4','Xbox Series X|S',
                'Xbox Series X','Xbox One','Nintendo Switch 2','Nintendo Switch'] # xs antes de x para que tmb pueda aparecer
            plataforma = 'desconocido'
            for plt in lista_de_plataformas_posibles: # resulta más fácil buscar si aparece alguna de éstas o no
                if plt.lower() in etiqueta.lower():
                    plataforma = plt
                    producto = etiqueta.replace(plt, '')
                    break
            producto = producto.strip()

            # había un caso muy feo 'Juego NINTENDO SWITCH 2 Assassin’s Creed Shadows (Game Key Card) | MediaMarkt' o algo así
            producto = producto.replace('Juego', '')
            producto = producto.replace('|', '')
            producto = producto.split(',')[0]
            producto = producto.replace('MediaMarkt', '')
            producto = producto.replace('Mediamarkt', '')
            producto = producto.strip()
            producto = producto.title() # pone todo en minusc menos las primeras letras de las palabras
            #en la versión anteriror lo comparamos palabra a palabra y perdemos 2, 4, 5, X, S si estan en el nombre de juego
            for plt in lista_de_plataformas_posibles: 
                producto = re.sub(re.escape(plt), '', producto, flags=re.IGNORECASE)
            producto = producto.strip()
            es_oferta = False
            try:
                mod_de_precio = driver.find_element(by=By.CSS_SELECTOR, 
                    value='div.mms-ui-fPSBzf.mms-ui-bYPztT.mms-ui-bYPznK.mms-ui-bYPzoC.mms-ui-dqeDyC.mms-ui-mHtYL.mms-ui-dRrGMp.mms-ui-zdmNk.mms-ui-jGFiDl.mms-ui-gsjAMe.mms-ui-fzzxGR.mms-ui-eKTHzF.mms-ui-hSozUD.mms-ui-fIBnTx.mms-ui-gXXvLT.mms-ui-gwnxhe.mms-ui-zGNig')
                es_oferta = True
            except:
                pass

            """
            Ahora tenemos que comprobar que el juego econtrado es el juego que ha pedido el usuario
            """
            nuestro = True
            nombre_limpio_de_input = re.sub(r"['\u2019]", '', nombre.lower()) # para que no se tengan en cuenta ' y ’; sin " no funciona ya que hay una dentro y se confunde
            producto_limpio_en_pagina = re.sub(r"['\u2019]", '', producto.lower()) # para que no se tengan en cuenta ' y ’
            lista_pal_nombre_limpio = re.findall(r'\w+', nombre_limpio_de_input.lower())
            lista_pal_producto_limpio = re.findall(r'\w+', producto_limpio_en_pagina.lower())
            for n in lista_pal_nombre_limpio:
                if n not in lista_pal_producto_limpio:
                    nuestro = False
                    break
            
            if nuestro:
                clave = nombre_limpio_de_input+str(count)
                count += 1
                resultado[clave] = [producto_limpio_en_pagina, valor[0], es_oferta, plataforma]
                # print(f'{clave} : {resultado[clave]}')
                # print(10*'-')

        driver.close()
        driver.switch_to.window(pestana_actual)

    # input()
    driver.quit()
    return resultado

print(busqueda_media_merkt('marvel wolverine'.lower()))