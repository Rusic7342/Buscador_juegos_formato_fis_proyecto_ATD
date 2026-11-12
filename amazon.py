driver = webdriver.Firefox()
driver.get("https://www.amazon.es/ref=nav_logo")
driver.maximize_window()
nombre = str(input('Introdue el nombre del juego (nombre sin plataforma): '))

time.sleep(2)

try:
    cancel_cookies = driver.find_element(by=By.ID, value= 'sp-cc-accept') #a veces salen cookies pero no siempre, esto se puede arreglar con un if
    cancel_cookies.click()
except NoSuchElementException:
    pass
time.sleep(2)
busqueda = driver.find_element(by=By.ID, value='twotabsearchtextbox')
busqueda.send_keys(nombre) 
buscar = driver.find_element(by=By.ID, value='nav-search-submit-text')
buscar.click()

filtro = driver.find_element(By.ID, value='n/599382031')
a_fil = filtro.find_element(by=By.LINK_TEXT, value='Videojuegos')
a_fil.click()

time.sleep(2)
resultados = driver.find_elements(By.CSS_SELECTOR, 'div.s-main-slot [data-component-type="s-search-result"]')

def texto(elemento, selector):
    encontrado = elemento.find_elements(By.CSS_SELECTOR, selector)
    if not encontrado: return None
    return encontrado[0].get_attribute("textContent").strip()

juegos = []

for r in resultados:
    if not r.get_attribute("data-asin"):continue
    nombre_juego = str(texto(r, '[data-cy="title-recipe"] a'))
    precio = str(texto(r, 'span.a-price span.a-offscreen'))
    precio = precio.replace("\xa0€", "")
    plataforma = str(texto(r, 'a.a-text-bold'))

    juegos.append((nombre_juego, precio, plataforma))

print(juegos)
