from socket import *
import json
from datetime import date
from busqueda_concurrente import buscar_en_tiendas

socket_servidor = socket(AF_INET, SOCK_STREAM)
socket_servidor.bind(('', 200))
socket_servidor.listen()
print('Servidor TCP is ready to receive')
busquedas = dict()
busquedas = dict()

# envia un JSON
while True:

	(socket_conexion, direccion) = socket_servidor.accept()
	mensaje_recibido = socket_conexion.recv(4096).decode()
	busquedas[(mensaje_recibido, date.today)] = buscar_en_tiendas(mensaje_recibido)
	mensaje_enviar = str()
	for objeto_juego in busquedas[(mensaje_recibido, date.today)]:
		mensaje_enviar += json.dumps(objeto_juego.to_diccionario_sin_url()) + '|'
	socket_conexion.send(mensaje_enviar.encode())
	socket_conexion.close()
