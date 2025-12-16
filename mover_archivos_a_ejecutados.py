import os
import time
from datetime import datetime

path_base = "C:/Users/integracionplm/Documents/BotJoor2024/"
ruta_origen = f"{path_base}"+"EXCEL/PROCESO/"
ruta_destino = f"{path_base}"+"EXCEL/EJECUTADOS/"

ruta_origen_json_log = f"{path_base}"+"JSON/"
ruta_destino_json_log = f"{path_base}"+"JSON_LOGS/"

now_date = datetime.today()
now_date = datetime.strftime(now_date,"%Y-%m-%d %H-%M-%S")

def mover_archivos_ejecutados():

    for archivo in os.listdir(ruta_origen):
        ruta_archivo_origen = os.path.join(ruta_origen, archivo)
        ruta_archivo_destino = os.path.join(ruta_destino, str(now_date)+archivo)

        # Mover el archivo
        os.rename(ruta_archivo_origen, ruta_archivo_destino)

    for archivo_json in os.listdir(ruta_origen_json_log):
        ruta_archivo_origen_log = os.path.join(ruta_origen_json_log, archivo_json)
        ruta_archivo_destino_log = os.path.join(ruta_destino_json_log, str(now_date)+archivo_json)

        # Mover el archivo
        os.rename(ruta_archivo_origen_log, ruta_archivo_destino_log)

def mover_archivos_excel():

    for archivo in os.listdir(ruta_origen):
        ruta_archivo_origen = os.path.join(ruta_origen, archivo)
        ruta_archivo_destino = os.path.join(ruta_destino, str(now_date)+archivo)

        # Mover el archivo
        os.rename(ruta_archivo_origen, ruta_archivo_destino)

def mover_archivos_json():

    for archivo_json in os.listdir(ruta_origen_json_log):
        ruta_archivo_origen_log = os.path.join(ruta_origen_json_log, archivo_json)
        ruta_archivo_destino_log = os.path.join(ruta_destino_json_log, str(now_date)+archivo_json)

        # Mover el archivo
        os.rename(ruta_archivo_origen_log, ruta_archivo_destino_log)