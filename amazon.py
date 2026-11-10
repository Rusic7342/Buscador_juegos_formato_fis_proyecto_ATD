driver = webdriver.Firefox()
driver.get("https://www.amazon.es/ref=nav_logo")
driver.maximize_window()
nombre = str(input('Introdue el nombre del juego (nombre sin plataforma): '))

time.sleep(2)

#cancel_cookies = driver.find_element(by=By.ID, value= 'sp-cc-accept') a veces salen cookies pero no siempre, esto se puede arreglar con un if
#cancel_cookies.click()

time.sleep(2)
busqueda = driver.find_element(by=By.ID, value='twotabsearchtextbox')
busqueda.send_keys(nombre) 
buscar = driver.find_element(by=By.ID, value='nav-search-submit-text')
buscar.click()

filtro = driver.find_element(By.ID, value='n/599382031')
a_fil = filtro.find_element(by=By.LINK_TEXT, value='Videojuegos')
a_fil.click()
