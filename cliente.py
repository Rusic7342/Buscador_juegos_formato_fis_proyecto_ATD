from socket import *
import json
from prettytable import PrettyTable # permite trabajar con tablas mediante listas de forma comoda
# tabulate no es tan bonito

serverName = 'MY_LAPTOP'
serverPort = 200

diccionario_funcionalidad = dict()

clientSocket = socket(AF_INET, SOCK_STREAM)
clientSocket.connect((serverName,serverPort))
inputado = int(input('\nEncontar apariencias de un juego - 1' \
                '\nVer los resultados de la búsqueda (con parámetros) - 2' \
                '\nConsultar el historial - 3\n'))

# respuesta = diccionario_funcionalidad[inputado]

nombre_juego = input('Introduce el nombre del juego a buscar: ')
mensaje = nombre_juego.lower().replace(':', '').replace(';', '') # limpiamos el input()
# mensaje = inputado + mensaje
clientSocket.send(mensaje.encode())


# creamos objeto de tipo tabla, por ahor solo tiene cabeceras
table_resultante = PrettyTable(['Nombre del articulo', 'Precio', '¿Oferta?', 'Plataforma', 'Enlace', 'Tienda', 'Fecha de búsqueda'])

recibido_json = clientSocket.recv(4096).decode().split('|')
#lo recibe como '{ "name":"John", "age":30, "city":"New York"} | { "name":"Robin", "age":999, "city":"New Jersey"}'
print(recibido_json)
for objeto in recibido_json:
    if len(objeto) > 0:
        diccionario_temporal = json.loads(objeto) # convierte en un diccionario {'name' : 'John', 'age' : 30, 'city' : 'New York'}
        table_resultante.add_row(diccionario_temporal.values())

print(table_resultante)
clientSocket.close()
