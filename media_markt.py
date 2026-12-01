from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import re
from selenium.webdriver.common.keys import Keys
from class_juego import Juego

def busqueda_media_markt(nombre):
    """
    Este método busca el juego que pide el usuarion en página https://www.mediamarkt.es/es/
    obtiene nombre de juego a buscar (string) y devuelve una lista donde cada objeto es de tipo Juego
    que gurda nombre (str), precio (float), es_descuento (bool), plataforma (str), url (str), tienda (str)
    y es mediamarkt siempre

    Primero lo que hace (después de maximizar la ventana y aceptar cookies) es introducir el nombre para buscar, 
    luego elige la primera sugerencia y escrolea la página para cargar los resultados (utiliza lazy-loading
    y no es posible obtener todos los urls a la vez, luego entra en cada producto y detecta, primero, si es juego o no, segundo,
    si es juego de  interés para el usuario o no. También saca la información necesaria de la página
    """
    driver = webdriver.Firefox()
    driver.get('https://www.mediamarkt.es/es/')
    driver.maximize_window()
    resultado = list()

    time.sleep(1.5)

    cancel_cookies = driver.find_element(by=By.ID, value= 'pwa-consent-layer-deny-all-button')
    cancel_cookies.click()

    time.sleep(0.5)

    busqueda = driver.find_element(by=By.ID, value='search-form')
    busqueda.send_keys(nombre+Keys.ENTER)
    
    # nos quedamos con la primera opción ya que suponemos que usuario intruce bien el nemobre

    time.sleep(2.5)

    for i in range(6): # página usa lazy_loading, que no permite obtener toda la información al principio
        driver.execute_script("window.scrollBy(0,1000)")
        time.sleep(0.2)
    # suponemos que todos los artículos que nos interesan están en este rango
    #driver.execute_script('window.scrollTo(0, 0);') # volvemos al pricipio

    time.sleep(0.8)

    seccion_articulos = driver.find_element(by=By.ID, value = 'mms-search-productlist')


    lista_de_articulos = seccion_articulos.find_elements(by=By.TAG_NAME, value = 'li')
    enlaces_de_articulos = list()
    nombres_de_articulos = list()

    nuestro = False
    
    for producto in lista_de_articulos:
        enlaces_de_producto = producto.find_elements(by=By.TAG_NAME, value = 'a')
        nuestro = False
        productoname = ''
        #----------------------------------------------------------------
        lista_de_plataformas_posibles = ['PlayStation 5','PS5','PlayStation 4','PS4','Xbox Series X|S',
                'Xbox Series X','Xbox One','Nintendo Switch 2','Nintendo Switch'] # xs antes de x para que tmb pueda aparecer

        try:
            productoname = enlaces_de_producto[0].text
            
            for plt in lista_de_plataformas_posibles: # resulta más fácil buscar si aparece alguna de éstas o no que crear un patrón
                    if plt.lower() in productoname.lower():
                        productoname = productoname.replace(plt, '')
                        break
            productoname = productoname.strip()
    
            # había un caso muy feo 'Juego NINTENDO SWITCH 2 Assassin’s Creed Shadows (Game Key Card) | MediaMarkt' o algo así
            productoname = productoname.replace('Juego', '')
            productoname = productoname.replace('|', '')
            productoname = productoname.split(',')[0]
            productoname = productoname.replace('MediaMarkt', '')
            productoname = productoname.replace('Mediamarkt', '')
            productoname = productoname.strip()
            productoname = productoname.title() # pone todo en minusc menos las primeras letras de las palabras
            #en la versión anteriror lo comparamos palabra a palabra y perdemos 2, 4, 5, X, S si estan en el nombre de juego
            for plt in lista_de_plataformas_posibles: 
                productoname = re.sub(re.escape(plt), '', productoname, flags=re.IGNORECASE)
            productoname = productoname.strip()
            productoname = productoname.strip('- ').strip()
            
            # para que no se tengan en cuenta ' y ’; sin " no funciona ya que hay una dentro y se confunde
            nombre_limpio_de_input = re.sub(r"['\u2019]", '', nombre.lower()) 
            # para que no se tengan en cuenta ' y ’
            producto_limpio_en_pagina = re.sub(r"['\u2019]", '', productoname.lower())
            
            lista_pal_nombre_limpio = re.findall(r'\w+', nombre_limpio_de_input.lower())
            lista_pal_producto_limpio = re.findall(r'\w+', producto_limpio_en_pagina.lower())
            
            # calcula las posiciones donde puede empezar el nobre del juego a buscar y +1 ya que in range() no coge el último
            # si antes del nombre_juego viene nombre_compañía lo detecta ya que Rockstar RDR2 y RDR2 es lo mismo  
            for i in range(len(lista_pal_producto_limpio) - len(lista_pal_nombre_limpio) + 1):
                
                # si las palabras del juego aparecen consecutivamente y en el mismo orden dentro del nombre del producto
                if lista_pal_producto_limpio[i:(i + len(lista_pal_nombre_limpio))] == lista_pal_nombre_limpio:
                    
                    # calculamos la seguiente posición y vemos que no hay ningún número adicional
                    siguiente = i + len(lista_pal_nombre_limpio)
                    if siguiente < len(lista_pal_producto_limpio): # esta dentro del rango
                        # detecta que no viene ningun digito ya que puede ser otro juego
                        if lista_pal_producto_limpio[siguiente].isdigit() \
                            and not any(s.isdigit() for s in lista_pal_nombre_limpio):
                            # si viene un número y no hay ningún número en input
                            break # entonces no es el nuestro
                    nuestro = True
                    break
        except:
            pass

        # quitamos el productos que contienen varias juegos separados por +, & o /
        if re.search(r'[+&/]', productoname):
            nuestro = False

        # quitamos el productos que contienen varias juegos separados por +, & o /
        if re.search(r'[+&/]', productoname):
            nuestro = False

        #-------------------------------------------
        if nuestro:
            try:
                url = enlaces_de_producto[0].get_attribute('href')
                enlaces_de_articulos.append(url)
                nombres_de_articulos.append(producto_limpio_en_pagina)
            except:
                pass

    pestana_actual = driver.current_window_handle

    #for url in enlaces_de_articulos:
    for url, producto_limpio_en_pagina in zip(enlaces_de_articulos, nombres_de_articulos):
        time.sleep(0.7)

        driver.switch_to.new_window('tab')

        time.sleep(0.7)

        driver.get(url)


        """
        en este bloque estamos comprobando que producto/articulo que hemos encontrado
        efectivamente es videojuego; hay que entrar en cada página para comprabar que el artículo de interés para el usuario
        """
        es_videojuego = False
        clasificacion = driver.find_element(by=By.CSS_SELECTOR, 
                value = 'ol.mms-ui-fPSBzf.mms-ui-bYPztT.mms-ui-giGRiL.mms-ui-ddgOEf.mms-ui-kFYpcG.mms-ui-kFYpcb.mms-ui-hTieoa')
        time.sleep(0.2)
        sub_clases = clasificacion.find_elements(by=By.TAG_NAME, value = 'li')
        for nivel in sub_clases:
            nombre_nivel = nivel.find_element(by=By.TAG_NAME, value='a').text
            if 'Juegos' in nombre_nivel and 'mesa' not in nombre_nivel and 'construcción' not in nombre_nivel: # para que no salgan puzzles o lego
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
            plataforma = 'desconocido'
            for plt in lista_de_plataformas_posibles: # resulta más fácil buscar si aparece alguna de éstas o no que crear un patrón
                if plt.lower() in etiqueta.lower():
                    plataforma = plt
                    break
                    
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
            nuestro = False # suponemos que el erticulo no es el que toca

            # para que no se tengan en cuenta ' y ’; sin " no funciona ya que hay una dentro y se confunde
            nombre_limpio_de_input = re.sub(r"['\u2019]", '', nombre.lower()) 
            # para que no se tengan en cuenta ' y ’
            producto_limpio_en_pagina = re.sub(r"['\u2019]", '', producto.lower())
            
            lista_pal_nombre_limpio = re.findall(r'\w+', nombre_limpio_de_input.lower())
            lista_pal_producto_limpio = re.findall(r'\w+', producto_limpio_en_pagina.lower())
            
            # calcula las posiciones donde puede empezar el nobre del juego a buscar y +1 ya que in range() no coge el último
            # si antes del nombre_juego viene nombre_compañía lo detecta ya que Rockstar RDR2 y RDR2 es lo mismo  
            for i in range(len(lista_pal_producto_limpio) - len(lista_pal_nombre_limpio) + 1):
                
                # si las palabras del juego aparecen consecutivamente y en el mismo orden dentro del nombre del producto
                if lista_pal_producto_limpio[i:(i + len(lista_pal_nombre_limpio))] == lista_pal_nombre_limpio:
                    
                    # calculamos la seguiente posición y vemos que no hay ningún número adicional
                    siguiente = i + len(lista_pal_nombre_limpio)
                    if siguiente < len(lista_pal_producto_limpio): # esta dentro del rango
                        # detecta que no viene ningun digito ya que puede ser otro juego
                        if lista_pal_producto_limpio[siguiente].isdigit() \
                            and not any(s.isdigit() for s in lista_pal_nombre_limpio):
                            # si viene un número y no hay ningún número en input
                            break # entonces no es el nuestro
                    nuestro = True
                    break

            # quitamos el productos que contienen varias juegos separados por +, & o /
            if re.search(r'[+&/]', producto):
                nuestro = False

            # quitamos el productos que contienen varias juegos separados por +, & o /
            if re.search(r'[+&/]', producto):
                nuestro = False
            if nuestro:
                resultado_inertmedio = Juego(producto_limpio_en_pagina, valor[0], es_oferta, plataforma, url, 'mediamarkt')
                resultado.append(resultado_inertmedio)
                # print(f'{clave} : {resultado[clave]}')
                # print(10*'-')

        driver.close()
        driver.switch_to.window(pestana_actual)

    # input()
    driver.quit()
    return resultado

#print(busqueda_media_markt('monster hunter wilds'))
