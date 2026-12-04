from socket import *
import json
from prettytable import PrettyTable # permite trabajar con tablas mediante listas de forma comoda
# tabulate no es tan bonito

def encontrar_en_paginas_cliente(conexion):
    '''
    esta operación tiene código 1
    '''
    nombre_juego = input('Introduce el nombre del juego a buscar: ')
    mensaje = '1' + nombre_juego.lower().replace(':', '').replace(';', '') # limpiamos el input()
    conexion.send(mensaje.encode())
    print('Petición enviada')
    recibido_json = conexion.recv(2048).decode()
    print('Respuesta recibida')
    print(recibido_json)
    conexion.close()

def buscar_en_resultados_cliente(conexion):
    '''
    esta operación tiene código 2
    '''
    nombre_juego = input('Introduce el nombre del juego a buscar: ')
    mensaje = '2' + nombre_juego.lower().replace(':', '').replace(';', '') # limpiamos el input()
    conexion.send(mensaje.encode())
    print('Petición enviada')
    # creamos objeto de tipo tabla, por ahor solo tiene cabeceras
    table_resultante = PrettyTable(['Nombre del articulo', 'Precio', '¿Oferta?', 'Plataforma', 'Tienda', 'Fecha de búsqueda'])
    recibido_json = str()
    while True:
        recibido_json += conexion.recv(4096).decode()
        if '\n' in recibido_json:
            break
    recibido_json = recibido_json.split('\n')[0].split('|') # quitamos el ultimo salto de linea y cogemos la primera parte
    print('Respuesta recibida')
    # lo recibe como '{ "name":"John", "age":30, "city":"New York"} | { "name":"Robin", "age":999, "city":"New Jersey"}'
    # print(recibido_json)
    for objeto in recibido_json:
        if len(objeto) > 0:
            diccionario_temporal = json.loads(objeto) # convierte en un diccionario {'name' : 'John', 'age' : 30, 'city' : 'New York'}
            table_resultante.add_row(diccionario_temporal.values())
    print(table_resultante)
    conexion.close()

def consultar_historial_cliente(conexion):
    '''
    esta operación tiene código 3
    '''
    conexion.send('3'.encode())
    print('Petición enviada')
    table_resultante = PrettyTable(['Nombre del juego', 'Fecha de búsqueda'])
    recibido_json = str()
    while True:
        recibido_json += conexion.recv(4096).decode()
        if '\n' in recibido_json:
            break
    recibido_json = recibido_json.split('\n')[0].split('|') # quitamos el ultimo salto de linea y cogemos la primera parte
    print('Respuesta recibida')
    #print(recibido_json)
    for fila in recibido_json:
        if len(fila) > 0:
            diccionario_temporal = json.loads(fila) # convierte en un diccionario {'name' : 'John', 'age' : 30, 'city' : 'New York'}
            juego, fecha = diccionario_temporal.items()
            table_resultante.add_row([juego, fecha])
    print(table_resultante)
    conexion.close()

serverName = 'MY_LAPTOP'
serverPort = 200

diccionario_funcionalidad = {1 : encontrar_en_paginas_cliente, 
                                2 : buscar_en_resultados_cliente,
                                3 : consultar_historial_cliente}

clientSocket = socket(AF_INET, SOCK_STREAM)
clientSocket.connect((serverName,serverPort))
inputado = input('Encontar apariencias de un juego - 1' \
                '\nVer los resultados de la búsqueda (con parámetros) - 2' \
                '\nConsultar el historial - 3\n')

diccionario_funcionalidad[int(inputado)](clientSocket)


