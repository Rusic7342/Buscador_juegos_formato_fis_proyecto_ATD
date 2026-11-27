from socket import *

socket_servidor = socket(AF_INET, SOCK_STREAM)
socket_servidor.bind(('', 200))
socket_servidor.listen()
print('Servidor TCP is ready to receive')
enviar = dict()
enviado = dict()

# envia un JSON
while True:

	(socket_conexion, direccion) = socket_servidor.accept()
	recibido = socket_conexion.recv(4096).decode()
	recibido.rstrip('\r\n') # necesario para Telnet
	
	print(f'Mensaje recibido: {recibido}')
	partes = recibido.split(';')
	pet = partes[0]
	distino = partes[1]
	
	if pet == 'ENVIAR':
		if distino not in enviar.keys():
			enviar[distino] = [partes[2]]
		else:
			enviar[distino].append(partes[2])
		print('Mensaje ',partes[2],' para ',partes[1],' guardado; Ya tiene ', len(enviar[distino]),' mensajes')
	
	else:
		mensajes = '::'.join(enviar[distino])
		socket_conexion.send(mensajes.encode())
		print('La solicitud ha llegado')
		if distino not in enviado.keys():
			enviado[distino] = enviar[distino]
		else:
			enviado[distino].append(enviar[distino])
		
		print('Mensajes ',enviar[distino],' recibidos por ',distino)
		enviar[distino] = list()
	
	
	if recibido == 'stop':
		socket_conexion.close()
