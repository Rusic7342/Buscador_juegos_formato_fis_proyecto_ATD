import os
import smtplib
import time
from datetime import datetime
from email.message import EmailMessage
import threading
import re

def enviar(mail, juego):
    remitente = "botsalidajuegoatd@gmail.com"
    clave = "zjej nmvl jdel yupf"

    msg = EmailMessage()
    msg["From"] = remitente
    msg["To"] = mail
    msg["Subject"] = f"Ya ha salido {nom_juego}!"
    msg.set_content("Hola, este correo se ha enviado desde un script.")

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as servidor:
        servidor.login(remitente, clave)
        servidor.send_message(msg)

def enviar_programado(fecha, nom_juego):
    mail = input("escribe tu correo: ")
    while datetime.now() < fecha:
        time.sleep(30)
    enviar(mail, nom_juego)
    print("Correo enviado")
