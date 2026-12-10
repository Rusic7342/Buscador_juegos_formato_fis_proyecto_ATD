from class_juego import Juego
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys #
import time
import re
import roman
import dateparser


def busqueda_game(name):
    driver = webdriver.Firefox()
    try:
        driver.get("https://www.game.es")
        driver.maximize_window()
        
        try:
            aceptar = driver.find_element(by=By.ID, value="didomi-notice-agree-button")
            aceptar.click()
        except:
            pass
        
        buscar = driver.find_element(by=By.ID, value= 'searchInput')
        buscar.send_keys(name + Keys.ENTER)
        time.sleep(3)

        numeros_busqueda = []
        for palabra in name.lower().split():
            if palabra.isdigit():
                numeros_busqueda.append(int(palabra))
            else:
                try:
                    numeros_busqueda.append(roman.fromRoman(palabra.upper()))
                except:
                    pass

        plataformas_titulo = ['nintendo switch 2', 'nintendo switch', 'playstation 5', 'playstation 4','ps5', 'ps4', 'xbox series x|s', 'xbox series x', 'xbox series s','xbox one x',
                              'xbox one', 'xbox 360', 'playstation 3', 'ps3', 'ps2', 'wii u', '3ds', 'ps vita', 'meta quest 2/3', 'switch 2', 'xbox series x/s']

        control_agotados = 0
        respuestas=[]
        while True:
            for _ in range(5):
                driver.execute_script("window.scrollTo(0, document.body.scrollHeight)")
                time.sleep(0.2)
            
            original = driver.current_window_handle

            control_busqueda = driver.find_elements(by=By.CLASS_NAME, value = 'Pagination-module-scss-module__osRnkW__page') #Para una búsqueda muy general, de un juego que GAME no venda o algo que no sea un juego,
            for c in control_busqueda:#GAME devuelve muchas páginas y habria que recorrer más de 20, por ejemplo. Ponemos el límite en 8 ya que admitimos margen de páginas llenas de agotados.
                if int(c.text) > 7:
                    driver.close()
                    return respuestas
            
            urls = []
            disponibles = list()
            time.sleep(0.2)
            elementos = driver.find_elements(by=By.CLASS_NAME, value = 'ProductListCard-module-scss-module__VLNX9W__card')
            for elemento in elementos:
                if 'Agotado' not in elemento.text:
                    disponibles.append(elemento) #eliminar los agotados, game no siempre tiene filtros :[
                else:
                    control_agotados += 1
            
            no_juegos = ['Merchandising', 'Libros', 'Peliculas', 'Multi Plataforma', 'PC GAMING', 'Electronica', 'Smartphone']
            #categorias de GAME de elementos que 100% no son juegos
            filtrados = list()
            for disponible in disponibles:
               if not any(no_juego in disponible.text for no_juego in no_juegos):
                    filtrados.append(disponible)
                    url = disponible.find_element(by=By.CLASS_NAME, value = 'ProductListCard-module-scss-module__VLNX9W__infoContent').get_attribute('href')
                    urls.append(url)
            
            
            adios = []
            plataformas = []
            rebajados = []
            fechas = []
            agotados_check = []
            
            for i,candidato in enumerate(filtrados):
                enlace = urls[i]
                driver.switch_to.new_window('tab')
                time.sleep(1)
                driver.get(enlace)
                clase = driver.find_element(by=By.CLASS_NAME, value = 'ProductDetailPage-module-scss-module__vDJf9G__pdTitleInfo')
                if 'SOFTWARE' in clase.text:
                    adios.append(candidato)
                    activo = driver.find_element(By.CSS_SELECTOR, 'a[class*="fastCard"][aria-current="page"]') #Línea generada por IA
                    plataforma = activo.text
                    plataformas.append(plataforma)
                    rebaja = False
                    time.sleep(0.2)
                    caja = driver.find_element(by=By.CLASS_NAME, value='BecoBar-module-scss-module__CqWdeq__priceRow')
                    if '%' in list(caja.text):
                        rebaja =True
                    rebajados.append(rebaja)
                    textos = driver.find_element(by=By.CLASS_NAME, value ='ProductDetailPage-module-scss-module__vDJf9G__pdpMediaInfo')
                    texto_para_fechas = textos.text.split('\n')
                    for i,texto in enumerate(texto_para_fechas):
                        if texto == 'Lanzamiento':
                            fechas.append(texto_para_fechas[i+1])
                            break
                    else:
                        fechas.append('')
                    agot = driver.find_element(by=By.CLASS_NAME,value='ProductDetailPage-module-scss-module__vDJf9G__pdpTop')
                    if 'Agotado' in agot.text:
                        agotados_check.append(True)
                    else:
                        agotados_check.append(False)
                        
                driver.close()
                driver.switch_to.window(original)   
            for numero, card in enumerate(adios):
                fecha = ''
                enlace_amedias = card.find_element(by=By.CLASS_NAME, value = 'ProductListCard-module-scss-module__VLNX9W__infoContent').get_attribute('href')
                rebaja = rebajados[numero]
                plat = plataformas[numero]
                if len(fechas) !=0:
                    fecha = fechas[numero].lower()
                    if 'confirmar' not in fecha:
                        fecha = dateparser.parse(fecha, languages=["es"])
                nombre = card.find_element(by=By.CLASS_NAME, value = 'ProductListCard-module-scss-module__VLNX9W__titleRow')
                nombre_final = nombre.text.lower()
                nombre_limpio = nombre_final
                for p in plataformas_titulo:
                    nombre_limpio = nombre_limpio.replace(p, '')

                # Bloque IA
                nombre_limpio = re.sub(r'\b(?:ps|playstation|xbox|switch|wii|nintendo|series)\W*\d+', ' ', nombre_limpio)
                nombre_limpio = re.sub(r'\bseries\s+[xs]\b', ' ', nombre_limpio)
                # Bloque IA

                for palabra in re.findall(r'[a-z0-9]+', nombre_limpio):
                    numero_titulo = None
                    if palabra.isdigit():
                        numero_titulo = int(palabra)
                    elif palabra != 'i':
                        try:
                            numero_titulo = roman.fromRoman(palabra.upper())
                            if numero_titulo > 30:
                                numero_titulo = None
                        except roman.InvalidRomanNumeralError:
                            pass
                    if numero_titulo is not None and numero_titulo not in numeros_busqueda:
                        nombre_final = None
                        break
            
                grupo = card.find_element(by=By.CSS_SELECTOR, value='[class*="pricesGroup"]') #Línea generada por IA
                preciohecho = re.findall(r'\d+,\d{2}€', grupo.text)
                reserva = False
                if preciohecho == ['3,00€'] or preciohecho == ['5,00€'] or preciohecho == ['10,00€']:
                        precio = card.find_elements(by=By.CSS_SELECTOR, value='[class*="finalPriceBlock"]') #línea generada por IA
                        importes = re.findall(r'\d+,\d{2}€', precio[0].text)
            
            
                        preciohecho = [importes[-1]]
                        reserva = True
                if nombre_final is not None:  
                    objeto=Juego(nombre_final, preciohecho[-1].replace('€', ''),rebaja , plat.lower(), enlace_amedias, 'game',fecha)
                    respuestas.append(objeto)
                    
            time.sleep(0.2)
            
            siguiente = driver.find_elements(by=By.CLASS_NAME, value = 'Pagination-module-scss-module__osRnkW__navButton')
            if control_agotados >= 1:
                break
            if len(siguiente) <= 1:
                break
            siguiente = siguiente[1]
            
            if siguiente.get_attribute("disabled") is not None:
                break
        
            driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", siguiente)
            time.sleep(0.3)
            driver.execute_script("arguments[0].click();", siguiente)
            time.sleep(0.2)
        return respuestas
    finally:
        driver.quit()
