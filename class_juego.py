from datetime import date


class Juego:

    def __init__(self, nombre, precio, es_descuento, plataforma, url, tienda):
        self._name = str(nombre)
        self._price = float(precio.replace(',', '.'))
        self._plat = str(plataforma)
        self._shop = tienda
        self._sale = es_descuento
        self._search_date = date.today()
        self._link = url
        #self._date_realise =

    def __lt__(self, other): return self._price < other._price

    def __repr__(self): 
        return self._name+" para "+self._plat+" está en "+self._shop+" a "+str(self._price)+" oferta "+str(self._sale)

busquedas = dict()
from media_markt import busqueda_media_markt
# from amazon import busqueda_amazon
from game import busqueda_game

while True:
    juego_a_buscar = str(input('Introduce el nombre del juego (sin plataforma): '))
    if juego_a_buscar == 'stop':
        break
    resultados_busqueda_media_markt = busqueda_media_markt(juego_a_buscar)
    # resultados_busqueda_amazon = busqueda_amazon(juego_a_buscar)
    resultados_busqueda_game = busqueda_game(juego_a_buscar)
    # busquedas[juego_a_buscar] = resultados_busqueda_media_markt + resultados_busqueda_amazon + resultados_busqueda_game
