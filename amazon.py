from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import re
import requests
from selenium.common.exceptions import NoSuchElementException
from rapidfuzz import fuzz
from datetime import date
import roman
import dateparser
from class_juego import Juego

def busqueda_amazon(nombre):

 driver = webdriver.Firefox()
 try:
    driver.get("https://www.amazon.es/ref=nav_logo")
    driver.maximize_window()

    time.sleep(1)

    try:
        cancel_cookies = driver.find_element(by=By.ID, value= 'sp-cc-accept') #a veces salen cookies pero no siempre, esto se puede arreglar con un if
        cancel_cookies.click()
    except NoSuchElementException:
        pass
        
    filtro = driver.find_element(by=By.ID, value='searchDropdownBox')
    opcion = filtro.find_element(By.CSS_SELECTOR, 'option[value="search-alias=videogames"]')
    opcion.click()
    busqueda = driver.find_element(by=By.ID, value='twotabsearchtextbox')
    busqueda.send_keys(nombre) 
    buscar = driver.find_element(by=By.ID, value='nav-search-submit-text')
    buscar.click()
    filtro1 = driver.find_element(by=By.ID, value='searchDropdownBox')
    seleccionado = filtro1.find_element(By.CSS_SELECTOR, 'option:checked')
    if seleccionado.text != 'Videojuegos':
        opcion1 = filtro1.find_element(By.CSS_SELECTOR, 'option[value="search-alias=videogames"]')
        opcion1.click()
        time.sleep(0.5)
        try:
            sugerencia = driver.find_element(by=By.CSS_SELECTOR,value='div.s-suggestion[role="button"]')
            sugerencia.click()
        except:
            buscar1 = driver.find_element(by=By.ID, value='nav-search-submit-text')
            buscar1.click()
    
    def texto(elemento, selector):
        encontrado = elemento.find_elements(By.CSS_SELECTOR, selector)
        if not encontrado: return None
        return encontrado[0].get_attribute("textContent").strip()
        
    ## Inicio del código generado por IA##
    def partir(s):
        s = s.lower()
        s = re.sub(r'\b(?:ps|playstation|xbox|switch|wii|nintendo|series)\W*\d+', ' ', s)
        s = re.sub(r'\b3ds\b|\b(?:series|one)\s+[xs]\b', ' ', s)
        palabras = []
        for palabra in re.findall(r'[a-z0-9]+', s):
            try:
                n = roman.fromRoman(palabra.upper())
                if palabra != 'i' and n <= 30:
                    palabra = str(n)
            except roman.InvalidRomanNumeralError:
                pass
            palabras.append(palabra)
        s = " ".join(palabras)
        numeros = set(re.findall(r"\d+", s))
        texto = " ".join(re.sub(r"\d+", " ", s).split())
        return texto, numeros

    def coincide(consulta, titulo, umbral=95):
        texto_q, nums_q = partir(consulta)
        texto_t, nums_t = partir(titulo)
        if nums_q != nums_t: return False
        return fuzz.partial_ratio(texto_q, texto_t) >= umbral
    ## Fin del código generado por IA ##


    juegos = []
    vistos = []

    while True:
        time.sleep(3)
        resultados = driver.find_elements(By.CSS_SELECTOR, 'div.s-main-slot [data-component-type="s-search-result"]')
        antes = len(vistos)

        for r in resultados:
            asin = r.get_attribute("data-asin")
            if not asin or asin in vistos: continue
            vistos.append(asin)
            nombre_juego = texto(r, '[data-cy="title-recipe"] a')
            precio = texto(r, 'span.a-price span.a-offscreen')
            plataforma = texto(r, 'a.a-text-bold')
            time.sleep(0.3)
            fecha = ''
            texto_para_fechas = r.text.split('\n')
            for i,n in enumerate(texto_para_fechas):
                if 'Este producto saldrá a la venta el' in n:
                    fecha = n
                    fecha= fecha.split(' ')
                    for ni, palabra in enumerate(fecha):
                        if palabra == 'el':
                            fecha = fecha[ni+1:]
                            fecha = ' '.join(fecha)
                            fecha = dateparser.parse(fecha, languages=["es"])
                    
                    break
            oferta = bool(r.find_elements(By.CSS_SELECTOR, 'span.a-badge[data-a-badge-type="deal"]'))
            enlace = r.find_elements(By.CSS_SELECTOR, '[data-cy="title-recipe"] a')
            if enlace: url = enlace[0].get_attribute("href")
            else: url = None
            if not (nombre_juego and precio and plataforma): continue
            precio = precio.replace("\xa0€", "")
            if coincide(nombre, nombre_juego) and not any(cadena in nombre_juego.lower() for cadena in ["+", "&", "/", "código de descarga", "consola", "console", "controller", "mando", "figura", "amiibo"]) and any(cadena in plataforma.lower() for cadena in ["switch", "playstation", "xbox", "nintendo switch", "no operating system"]):
                juegos.append(Juego(nombre_juego, precio, oferta, plataforma, url,'amazon',fecha))
        if len(vistos) == antes:break
        siguiente = driver.find_elements(By.CSS_SELECTOR, "a.s-pagination-next")
        if not siguiente: break                                  
        driver.get(siguiente[0].get_attribute("href"))
    return juegos
 finally:
     driver.quit()
