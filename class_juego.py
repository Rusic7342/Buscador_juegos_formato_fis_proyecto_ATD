from datetime import date


class Juego:

    def __init__(self, nombre, precio, es_descuento, plataforma, url, tienda, date_check = ''):
        self._name = str(nombre)
        self._price = float(precio.replace(',', '.'))
        self._sale = es_descuento
        self._plat = str(plataforma)
        self._link = url
        self._shop = tienda
        self._search_date = date.today()
        # self._busqueda_day = busqueda_day
        self._date_game = str(date_check)

    def __lt__(self, other): return self._price < other._price

    def __repr__(self): 
        return self._name+" para "+self._plat+" está en "+self._shop+" a "+str(self._price)+" oferta "+str(self._sale) +  ', Fecha: ' + str(self._date_game)

    def to_diccionario(self):
        result = dict()
        result['nombre'] = self._name
        result['precio'] = self._price
        result['oferta'] = self._sale
        result['plataforma'] = self._price
        result['enlace'] = self._link
        result['tienda'] = self._shop
        result['fecha'] = f'{self._search_date}'
        return result

    def to_diccionario_sin_url(self):
        result = dict()
        result['nombre'] = self._name
        result['precio'] = self._price
        result['oferta'] = self._sale
        result['plataforma'] = self._plat
        result['tienda'] = self._shop
        result['fecha'] = f'{self._search_date}'
        return result

    def to_diccionario_salida(self):
        result = dict()
        result['nombre'] = self._name
        result['fecha_salida'] = self._date_game
        return result

    def to_diccionario_link(self):
        result = dict()
        result['nombre'] = self._name
        result['link'] = self._link
        return result
