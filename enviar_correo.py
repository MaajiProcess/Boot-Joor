import os, glob, io, sys, requests, math, base64, smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv
import os

load_dotenv()

CORREOS_PRUEBA = False
if CORREOS_PRUEBA:
    receiver_emails = ['dtrivino@maaji.co', 'ameneses@maaji.co']
else:
    receiver_emails = ['helpb2b@maaji.co','dtrivino@maaji.co','ycorrea@maaji.co', 'ameneses@maaji.co','scorrales@maaji.co']

def email(message,flag,file):
    '''
    EMITIR CORREO ELECTRÓNICO A LOS RESPONSABLES DEL PROCESO
    @PARAM: message = MENSAJE RELACIONADO AL RESULTADO DEL PROCESO
    @PARAM: flag = VARIABLE BANDERA QUE DEFINE A QUIEN SE LE DEBE ENVIAR EL CORREO ELECTRÓNICO
    '''

    email_address = os.getenv("EMAIL_ADDRESS")
    encode_str = os.getenv("PASSWORD_BASE64")

    if not encode_str:
        raise ValueError("PASSWORD_BASE64 no está definida")
    
    # Convertir a bytes
    encode_bytes = encode_str.encode("utf-8")
    
    # Decodificar Base64
    password = base64.b64decode(encode_bytes).decode("utf-8")

    #CONFIGURACIÓN DEL SERVIDOR
    smtp_server = 'smtp-mail.outlook.com'
    smtp_port = 587
    smtp_username = email_address
    smtp_password = password

    if flag == True:

        #CONFIGURACIÓN DEL MENSAJE
        sender_email = email_address
        receiver_email = receiver_emails
        subject = 'INTEGRACIÓN JOOR-DYNAMICS '+str(file)
        body = message  
    else:
        #CONFIGURACIÓN DEL MENSAJE
        sender_email = email_address
        receiver_email = receiver_emails
        subject = 'INTEGRACIÓN JOOR-DYNAMICS '+str(file)
        body = message

    for email in receiver_email:

        message = MIMEMultipart()
        message['From'] = sender_email
        message['To'] = email
        message['Subject'] = subject
        message.attach(MIMEText(body, 'plain'))

        #CONEXIÓN CON EL SERVIDOR
        with smtplib.SMTP(smtp_server, smtp_port) as server:

            server.starttls()
            server.login(smtp_username, smtp_password)
            server.sendmail(sender_email, email, message.as_string())

        print("Correo electrónico enviado exitosamente.")