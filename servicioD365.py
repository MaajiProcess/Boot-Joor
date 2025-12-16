import requests
import creaciontxt
import json
import enviar_correo
from dotenv import load_dotenv
import os

load_dotenv()

#urls de los ambientes
resource_dev = os.getenv("RESOURCE_DEV")
url_joor_dev = os.getenv("URL_JOOR_DEV")
resource_testam = os.getenv("RESOURCE_TESTAM")
url_joor_testam = os.getenv("URL_JOOR_TESTAM")
resource_uat = os.getenv("RESOURCE_UAT")
url_joor_uat = os.getenv("URL_JOOR_UAT")
resource_prod = os.getenv("RESOURCE_PROD")
url_joor_prod = os.getenv("URL_JOOR_PROD")

#variables de entorno
url_token = os.getenv("URL_TOKEN_DY")
client_id = os.getenv("CLIENT_ID_DY")
client_secret = os.getenv("CLIENT_SECRET_DY")

# Valores para AMBIENTE ['devam2', 'testam', 'uat', 'prod']
AMBIENTE = "prod"
if AMBIENTE == "devam2":
    resource = resource_dev
    url_joor = url_joor_dev
elif AMBIENTE == "testam":
    resource = resource_testam
    url_joor = url_joor_testam
elif AMBIENTE == "uat":
    resource = resource_uat
    url_joor = url_joor_uat
elif AMBIENTE == "prod":
    resource = resource_prod
    url_joor = url_joor_prod

def get_token():
    url = url_token
    payload_token = {
      "grant_type": "Client_Credentials",
      "Client_ID": client_id,
      "Client_Secret": client_secret,
      "resource": resource
      
    }
    response = requests.request("POST", url, data=payload_token)
    token = response.json()["access_token"]
    return token

def send_data_d365(jsonData):
    print("entra a send data")
    # print(jsonData)
    token = get_token()
    data = json.loads(jsonData)

    # print(jsonData)
    # print(url_joor)

    header_joor = {
      "Authorization": f"Bearer {token}",
    }
    try:
        joor_response = requests.request("POST", url_joor, headers= header_joor, json=data, timeout=950)
        
        print(joor_response)

        if "no se ha transmitido" in str(joor_response.text):
            creaciontxt.append_to_file("C:/Users/integracionplm/Documents/BotJoor2024/LOG/logPedidosError.txt", str(data['_Contract']['Referenciacliente'])+": "+str(joor_response.text))
            creaciontxt.append_to_file("C:/Users/integracionplm/Documents/BotJoor2024/LOG/logCorreo.txt", str(data['_Contract']['Referenciacliente'])+": "+str(joor_response.text))
        else:
            creaciontxt.append_to_file("C:/Users/integracionplm/Documents/BotJoor2024/LOG/logPedidosProcesados.txt", str(data['_Contract']['Referenciacliente'])+": "+str(joor_response.text))
            creaciontxt.append_to_file("C:/Users/integracionplm/Documents/BotJoor2024/LOG/logCorreo.txt", str(data['_Contract']['Referenciacliente'])+": "+str(joor_response.text))

        # enviar_correo.email(str(joor_response.text),True, "Carga actual")
    # except requests.exceptions.Timeout as e:
    #     # Manejar el error de timeout
    #     print('Error de timeout:', e)
    #     creaciontxt.append_to_file("C:/Users/integracionplm/Documents/BotJoor2024/LOG/logPedidosProcesados.txt", str(data['_Contract']['Referenciacliente'])+": "+str(e))
    #     creaciontxt.append_to_file("C:/Users/integracionplm/Documents/BotJoor2024/LOG/logCorreo.txt", str(data['_Contract']['Referenciacliente'])+": "+"Por el tamaño del pedido no se logra obtener respuesta por parte de D365. Revisar esta referencia cliente directamente en el ERP en unos minutos.")

    except requests.exceptions.RequestException as e:
        # Manejar otras excepciones de requests
        print('Error de requests:', e)
        creaciontxt.append_to_file("C:/Users/integracionplm/Documents/BotJoor2024/LOG/logPedidosError.txt", str(data['_Contract']['Referenciacliente'])+": "+str(e))
        creaciontxt.append_to_file("C:/Users/integracionplm/Documents/BotJoor2024/LOG/logCorreo.txt", str(data['_Contract']['Referenciacliente'])+": "+"Por el tamaño del pedido no se logra obtener respuesta por parte de D365. Revisar esta referencia cliente directamente en el ERP en unos minutos.")

    # except Exception as e:
    #     creaciontxt.append_to_file("C:/Users/integracionplm/Documents/BotJoor2024/LOG/logPedidosProcesados.txt", str(data['_Contract']['Referenciacliente'])+": "+str(joor_response.text))
    #     creaciontxt.append_to_file("C:/Users/integracionplm/Documents/BotJoor2024/LOG/logCorreo.txt", str(data['_Contract']['Referenciacliente'])+": "+str(joor_response.text))

    # return response

def request_dynamics(jsonData):
    '''Func para reaizar en envio de los json a D365'''
    send_data_d365(jsonData)