from socket import *
from media_markt import busqueda_media_markt
from amazon import busqueda_amazon
from game import busqueda_game
import json
from datetime import date

socket_servidor = socket(AF_INET, SOCK_STREAM)
socket_servidor.bind(('', 200))
socket_servidor.listen()
print('Servidor TCP is ready to receive')
busquedas = dict()

# envia un JSON
while True:

	(socket_conexion, direccion) = socket_servidor.accept()
	mensaje_recibido = socket_conexion.recv(4096).decode()

	
	juego_a_buscar = mensaje_recibido

	resultados_busqueda_amazon = busqueda_amazon(juego_a_buscar)
	resultados_busqueda_media_markt = busqueda_media_markt(juego_a_buscar)
	resultados_busqueda_game = busqueda_game(juego_a_buscar)
	busquedas[(juego_a_buscar, date.today)] = resultados_busqueda_media_markt + resultados_busqueda_game
	mensaje_enviar = str()
	for objeto_juego in busquedas[(juego_a_buscar, date.today)]:
		mensaje_enviar += json.dumps(objeto_juego.to_diccionario_sin_url()) + '|'
	socket_conexion.send(mensaje_enviar.encode())
	socket_conexion.close()
