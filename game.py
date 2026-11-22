from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys #
import time
import re

def busqueda_game(name):
    driver = webdriver.Firefox()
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
    
    respuestas={}
    #______________________________________________________________
    while True:
        for _ in range(5):
            driver.execute_script("window.scrollTo(0, document.body.scrollHeight)")
            time.sleep(0.2)
        
        original = driver.current_window_handle
        
        urls = []
        disponibles = list()
        time.sleep(0.2)
        elementos = driver.find_elements(by=By.CLASS_NAME, value = 'ProductListCard-module-scss-module__VLNX9W__card')
        for elemento in elementos:
            if 'Agotado' not in elemento.text:
                disponibles.append(elemento) #eliminar los agotados, game no siempre tiene filtros :[
        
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
        
        for i,candidato in enumerate(filtrados):
            enlace = urls[i]
            driver.switch_to.new_window('tab')
            time.sleep(1)
            driver.get(enlace)
            clase = driver.find_element(by=By.CLASS_NAME, value = 'ProductDetailPage-module-scss-module__vDJf9G__pdTitleInfo')
            if 'SOFTWARE' in clase.text:
                adios.append(candidato)
                activo = driver.find_element(By.CSS_SELECTOR, 'a[class*="fastCard"][aria-current="page"]')
                plataforma = activo.text
                plataformas.append(plataforma)
                rebaja = False
                caja = driver.find_element(by=By.CLASS_NAME, value='BecoBar-module-scss-module__CqWdeq__priceRow')
                if '%' in list(caja.text):
                    rebaja =True
                rebajados.append(rebaja)
                    
            driver.close()
            driver.switch_to.window(original)
                
        for numero, card in enumerate(adios):
        
            #nombre se puede obtener de una, plataforma se debe entrar y comprobar disponibilidad, el precio dentro tambien y la rebaja tambien, 
            rebaja = rebajados[numero]
            plat = plataformas[numero]
            nombre = card.find_element(by=By.CLASS_NAME, value = 'ProductListCard-module-scss-module__VLNX9W__titleRow')
        
            grupo = card.find_element(by=By.CSS_SELECTOR, value='[class*="pricesGroup"]')
            preciohecho = re.findall(r'\d+,\d{2}€', grupo.text)
            reserva = False
            if preciohecho == ['3,00€'] or preciohecho == ['5,00€'] or preciohecho == ['10,00€']:
                    precio = card.find_elements(by=By.CSS_SELECTOR, value='[class*="finalPriceBlock"]')
                    importes = re.findall(r'\d+,\d{2}€', precio[0].text)
        
        
                    preciohecho = [importes[-1]]
                    reserva = True
                
            respuestas[name+str(numero)]=[nombre.text.lower(), preciohecho[-1].replace('€', ''), rebaja, plat.lower()] 
                
        time.sleep(0.7)
        
        siguiente = driver.find_elements(by=By.CLASS_NAME, value = 'Pagination-module-scss-module__osRnkW__navButton')
        siguiente = siguiente[1]
        
        if siguiente.get_attribute("disabled") is not None:
            break
    
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", siguiente)
        time.sleep(0.3)
        driver.execute_script("arguments[0].click();", siguiente)
        time.sleep(2)
    driver.close()
    return respuestas
# busqueda_game('assassins creed shadows')
