from socket import *
import json
import threading
import queue
import gradio as gr
from prettytable import PrettyTable
from correo import enviar_programado
from datetime import datetime


# Empieza el código generado por IA

entradas = queue.Queue()   # lo que escribe el usuario en el chat
salidas = queue.Queue()    # lo que el programa quiere mostrar en el chat
ESPERA = object()          # marca: el programa espera una respuesta del usuario
FIN = object()             # marca: la operación ha terminado

def input(pregunta=''):
    if entradas.empty():          # si ya hay una respuesta pendiente, no repetimos la pregunta
        salidas.put(pregunta)
        salidas.put(ESPERA)
    return entradas.get()         # espera a que el usuario escriba en el chat

def print(*args, **kwargs):
    partes = []
    for a in args:
        texto = str(a)
        if isinstance(a, PrettyTable) or texto.lstrip().startswith(('[', '{')):
            texto = f'```\n{texto}\n```'   # bloque de código: conserva la tabla / el JSON
        partes.append(texto)
    salidas.put(' '.join(partes))

def ejecutar_sesion():
    try:
        sesion_cliente()
    except Exception as e:
        salidas.put(f'Error: {e}')
    finally:
        salidas.put(FIN)
        
# Acaba el código generado por IA

sesion = None

def vaciar(cola):
    while not cola.empty():
        cola.get()

def responder(mensaje, historial):
    global sesion
    if sesion is None or not sesion.is_alive():
        vaciar(entradas)
        vaciar(salidas)
        entradas.put(mensaje)                       # el primer mensaje responde al menú
        sesion = threading.Thread(target=ejecutar_sesion, daemon=True)
        sesion.start()
    else:                                           # hay una pregunta pendiente: es su respuesta
        entradas.put(mensaje)

    texto = ''
    while True:
        item = salidas.get()
        if item is ESPERA:
            break
        if item is FIN:
            texto += '\n\n*(Fin de la operación. Escribe 1, 2, 3, 4 o 5 para hacer otra.)*'
            break
        texto += item + '\n\n'
        yield texto
    yield texto

MENU = ('**¿Qué operación quieres hacer?** Escribe el número:\n\n'
        '- **1** - Encontrar apariencias de un juego\n'
        '- **2** - Ver los resultados de la búsqueda (con parámetros)\n'
        '- **3** - Consultar el historial\n'
        '- **4** - Ver fecha de salida\n'
        '- **5** - Consultar el producto en la página')

def sesion_cliente():
    clientSocket = socket(AF_INET, SOCK_STREAM)
    clientSocket.connect((serverName,serverPort))
    inputado = input('Encontar apariencias de un juego - 1' \
                    '\nVer los resultados de la búsqueda (con parámetros) - 2' \
                    '\nConsultar el historial - 3\n')
    diccionario_funcionalidad[int(inputado)](clientSocket)

gr.ChatInterface(responder, title='Buscador de videojuegos', description=MENU).launch()




def encontrar_en_paginas_cliente(conexion):
    '''
    esta operación tiene código 1
    '''
    nombre_juego = input('Introduce el nombre del juego a buscar: ')
    mensaje = '1' + nombre_juego.lower().replace(':', '').replace(';', '') # limpiamos el input()
    conexion.send(mensaje.encode())
    print('Petición enviada')
    recibido_json = str()
    while True:
        datos = conexion.recv(4096)
        recibido_json += datos.decode()
        if '\n' in recibido_json:
            break
    recibido_json = recibido_json.split('\n')[0] # quitamos el ultimo salto de linea y cogemos la primera parte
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
        datos = conexion.recv(4096)
        recibido_json += datos.decode()
        if '\n' in recibido_json:
            break
    recibido_json = recibido_json.split('\n')[0] # quitamos el ultimo salto de linea y cogemos la primera parte
    print('Respuesta recibida')
    # lo recibe como '{ "name":"John", "age":30, "city":"New York"} | { "name":"Robin", "age":999, "city":"New Jersey"}'
    # print(recibido_json)
    precio_min = None
    precio_max = None
    solo_ofertas = False
    tiendas_seleccionadas = None
    plataformas_seleccionadas = None

    respuesta = input('Establecer precio mínimo? (s/n): ').lower()
    if respuesta == 's':
        precio_min = float(input('Introduce el precio mínimo: ').replace(',', '.'))
    
    respuesta = input('Establecer precio máximo? (s/n): ').lower()
    if respuesta == 's':
        precio_max = float(input('Introduce el precio máximo: ').replace(',', '.'))
    
    respuesta = input('Aplicar filtro sobre ofertas? (s/n): ').lower()
    if respuesta == 's':
        solo_ofertas = True
    
    respuesta = input('Seleccionar tiendas específicas? (s/n): ').lower()
    if respuesta == 's':
        print('Tiendas disponibles: 1 - MediaMarkt, 2 - GAME, 3 - Amazon')
        seleccion = input('Introduce los números separados por comas: ')
        tiendas_seleccionadas = set()
        dict_tiendas = {'1': 'mediamarkt', '2': 'game', '3': 'amazon'}
        for x in seleccion.split(','):
            if x.strip() in dict_tiendas:
                tiendas_seleccionadas.add(dict_tiendas[x.strip()])

    respuesta = input('Seleccionar plataformas específicas? (s/n): ').lower()
    if respuesta == 's':
        print('Plataformas disponibles: \n 1 - PlayStation 5 \n 2 - PlayStation 4 \n 3 - Xbox Series X|S \n 4 - Xbox One \
                \n 5 - Nintendo Switch 2 \n 6 - Nintendo Switch')
        seleccion = input('Introduce los números separados por comas: ')
        plataformas_seleccionadas = set(seleccion.split(','))
        dict_plataformas = {'1': ['playstation 5', 'ps5'], '2': ['playstation 4', 'ps4'],'3': ['xbox series x|s', 'xbox series x'],
            '4': ['xbox one'], '5': ['nintendo switch 2'], '6': ['nintendo switch']}
        plataformas_seleccionadas = set()
        for x in seleccion.split(','):
            if x.strip() in dict_plataformas:
                for plataforma in dict_plataformas[x.strip()]:
                    plataformas_seleccionadas.add(plataforma)

    for diccionario_temporal in json.loads(recibido_json):
        if precio_min is not None:
            if float(diccionario_temporal['precio']) < precio_min: continue
        if precio_max is not None:
            if float(diccionario_temporal['precio']) > precio_max: continue
        if solo_ofertas:
            if not diccionario_temporal['oferta']: continue
        if tiendas_seleccionadas is not None:
            if diccionario_temporal['tienda'].lower() not in tiendas_seleccionadas: continue
        if plataformas_seleccionadas is not None:
            if diccionario_temporal['plataforma'].lower() not in plataformas_seleccionadas: continue
        # si articulo na pasa alguno de los filtros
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
        datos = conexion.recv(4096)
        recibido_json += datos.decode()
        if '\n' in recibido_json:
            break
    recibido_json = recibido_json.split('\n')[0] # quitamos el ultimo salto de linea y cogemos la primera parte
    print('Respuesta recibida')
    #print(recibido_json)
    for diccionario_temporal in json.loads(recibido_json):
        for juego, fecha in diccionario_temporal.items():
            table_resultante.add_row([juego, fecha])
    print(table_resultante)
    conexion.close()

def fecha_de_salida(conexion):
    '''
    esta operación tiene código 4
    '''
    nombre_juego = input('Introduce el nombre del juego a buscar: ')
    mensaje = '4' + nombre_juego.lower().replace(':', '').replace(';', '') # limpiamos el input()
    conexion.send(mensaje.encode())
    print('Petición enviada')
    table_resultante = PrettyTable(['Nombre del juego', 'Fecha de búsqueda'])
    datos = conexion.recv(4096)
    recibido_json = datos.decode()
    lista = json.loads(recibido_json)
    recibido_json = recibido_json.split('\n')[0] # quitamos el ultimo salto de linea y cogemos la primera parte
    print('Respuesta recibida')
    #print(recibido_json)
    for diccionario_temporal in json.loads(recibido_json):
        for juego, fecha in diccionario_temporal.items():
            table_resultante.add_row([juego, fecha])
            
    print(table_resultante)

    
    respuesta = input('Quieres un recordatorio cuando salga el juego? (s/n): ').lower()
    if respuesta == 's':
        mail = input("Escribe tu correo: ")
        fecha = min(x['fecha_salida'] for x in lista if x['fecha_salida'] != '')
        tipo_fecha = datetime.strptime(fecha, "%Y-%m-%d %H:%M:%S")
        hilo = threading.Thread(target=enviar_programado, args=(tipo_fecha, nombre_juego, mail))
        hilo.start()
        
        
    conexion.close()

def link(conexion):
    '''
    esta operación tiene código 5
    '''
    nombre_juego = input('Introduce el nombre del juego a buscar: ')
    mensaje = '5' + nombre_juego.lower().replace(':', '').replace(';', '') # limpiamos el input()
    conexion.sendall(mensaje.encode())
    print('Petición enviada')
    table_resultante = PrettyTable(['Nombre del juego', 'URL'])
    recibido_json = str()
    while True:
        datos = conexion.recv(4096)
        recibido_json += datos.decode()
        if '\n' in recibido_json:
            break
    print('Respuesta recibida')
    recibido_json = recibido_json.split('\n')[0]
    lista = json.loads(recibido_json) # quitamos el ultimo salto de linea y cogemos la primera parte
    #print(recibido_json)
    for diccionario_temporal in lista:
        table_resultante.add_row([
            diccionario_temporal['nombre'],
            diccionario_temporal['link']
        ])

    print(table_resultante)
    conexion.close()

serverName = 'Nombre del pispositivo'
serverPort = 200

diccionario_funcionalidad = {1 : encontrar_en_paginas_cliente, 
                                2 : buscar_en_resultados_cliente,
                                3 : consultar_historial_cliente,
                            4 : fecha_de_salida,
                            5 : link}
