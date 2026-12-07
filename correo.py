import os
import smtplib
import time
from datetime import datetime
from email.message import EmailMessage
import threading
import re

def enviar(mail, juego):
    remitente = "bot"
    clave = "clave del bot"

    msg = EmailMessage()
    msg["From"] = remitente
    msg["To"] = mail
    msg["Subject"] = f"Ya ha salido {nom_juego}!"
    msg.set_content(f"Este es un recordatorio que programaste para avisarte de que a parir de hoy ya está disponible {nom_juego} en las tiendas")

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as servidor:
        servidor.login(remitente, clave)
        servidor.send_message(msg)

def enviar_programado(fecha, nom_juego):
    mail = input("escribe tu correo: ")
    while datetime.now() < fecha:
        time.sleep(30)
    enviar(mail, nom_juego)
    print("Correo enviado")
