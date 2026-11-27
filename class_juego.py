from datetime import date


class Juego:

    def __init__(self, nombre, precio, es_descuento, plataforma, url, tienda, busqueda_day):
        self._name = str(nombre)
        self._price = float(precio.replace(',', '.'))
        self._plat = str(plataforma)
        self._shop = tienda
        self._sale = es_descuento
        self._search_date = date.today()
        self._link = url
        self._busqueda_day = busqueda_day
        #self._date_realise =

    def __lt__(self, other): return self._price < other._price

    def __repr__(self): 
        return self._name+" para "+self._plat+" está en "+self._shop+" a "+str(self._price)+" oferta "+str(self._sale)
