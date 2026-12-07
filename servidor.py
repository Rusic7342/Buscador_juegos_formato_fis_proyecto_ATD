from socket import *
import json
from datetime import date
from busqueda_concurrente import buscar_en_tiendas

'''
es que send no garantiza que se envie toda la cantidad en una sola vez y devuelve n_bytes enviados 
entonces habría que combrobar que el resto es nulo
y sendall lo asegura 
'''

def encontrar_en_paginas_servidor(mensaje_recibido, diccionario_de_busquedas, conexion):
	nombre_juego = mensaje_recibido[1:]
	diccionario_de_busquedas[(nombre_juego, date.today())] = buscar_en_tiendas(nombre_juego)
	print('Busqueda realizdada')
	conexion.sendall(f'Se han encontrado {len(diccionario_de_busquedas[(nombre_juego, date.today())])} resultados\n'.encode())
	print('Respuesta enviada')
	conexion.close()

def buscar_en_resultados_servidor(mensaje_recibido, diccionario_de_busquedas, conexion):
	nombre_juego = mensaje_recibido[1:]
	mensaje_enviar = str()
	resultados = diccionario_de_busquedas[(nombre_juego, date.today())]
	lista_resultados = list()
	for objeto_juego in resultados:
		lista_resultados.append(objeto_juego.to_diccionario_sin_url())
	mensaje_enviar = json.dumps(lista_resultados)
	conexion.sendall((mensaje_enviar + '\n').encode())
	print('Respuesta enviada')
	conexion.close()

def consultar_historial_servidor(mensaje_recibido, diccionario_de_busquedas, conexion):
	mensaje_enviar = str()
	lista_resultados = list()
	for (juego, fecha_busqueda) in diccionario_de_busquedas.keys():
		lista_resultados.append({juego: str(fecha_busqueda)})
	mensaje_enviar = json.dumps(lista_resultados)
	conexion.sendall((mensaje_enviar + '\n').encode())
	print('Respuesta enviada')
	conexion.close()

def fecha_de_salida(mensaje_recibido, diccionario_de_busquedas, conexion):
	nombre_juego = mensaje_recibido[1:]
	mensaje_enviar = str()
	resultados = diccionario_de_busquedas[(nombre_juego, date.today())]
	lista_resultados = list()
	for objeto_juego in resultados:
		lista_resultados.append(objeto_juego.to_diccionario_salida())
	mensaje_enviar = json.dumps(lista_resultados)
	conexion.sendall((mensaje_enviar + '\n').encode())
	print('Respuesta enviada')
	conexion.close()

def link(mensaje_recibido, diccionario_de_busquedas, conexion):
	nombre_juego = mensaje_recibido[1:]
	mensaje_enviar = str()
	resultados = diccionario_de_busquedas[(nombre_juego, date.today())]
	lista_resultados = list()
	for objeto_juego in resultados:
		lista_resultados.append(objeto_juego.to_diccionario_link())
	mensaje_enviar = json.dumps(lista_resultados)
	conexion.sendall((mensaje_enviar + '\n').encode())
	print('Respuesta enviada')
	conexion.close()

socket_servidor = socket(AF_INET, SOCK_STREAM)
socket_servidor.bind(('', 200))
socket_servidor.listen()
print('Servidor TCP is ready to receive')
busquedas = dict()

diccionario_funcionalidad = {1 : encontrar_en_paginas_servidor, 
                                2 : buscar_en_resultados_servidor,
								3 : consultar_historial_servidor,
                            4 : fecha_de_salida,
                            5 : link}

# envia un JSON
while True:

	(socket_conexion, direccion) = socket_servidor.accept()
	mensaje_recibido = socket_conexion.recv(4096).decode()
	print('Petición recibida')
	diccionario_funcionalidad[int(mensaje_recibido[0])](mensaje_recibido, busquedas, socket_conexion)
