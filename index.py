from concurrent.futures import ThreadPoolExecutor
import pandas as pd
from datetime import datetime
import os, glob, io, sys, requests, math, base64, smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import time
from datetime import datetime, timedelta
import sharepointmaaji as conexion_maaji
from convertir_archivo import conversion
import basededatos
import mover_archivos_a_ejecutados
import logging


logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('main.log', encoding='utf-8'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

def esperar_hora_proceso():
    """
    Espera hasta la siguiente hora puntual:
    hh:00 o hh:30
    """
    ahora = datetime.now()

    if ahora.minute < 30:
        objetivo = ahora.replace(minute=30, second=0, microsecond=0)
    else:
        objetivo = (ahora + timedelta(hours=1)).replace(
            minute=0, second=0, microsecond=0
        )

    tiempo_espera = (objetivo - ahora).total_seconds()

    logger.info(
        f"Esperando hasta {objetivo.strftime('%Y-%m-%d %H:%M:%S')} "
        f"({tiempo_espera/60:.2f} minutos)"
    )

    time.sleep(tiempo_espera)
    logger.info("Hora puntual alcanzada. Iniciando proceso...")


#RUTAS LOCALES PARA LOS ARCHIVOS TIPO LOG crear carpetas LOG y JSON
path_base = "/home/automatizacion/Documents/BotJoor2024/"
processed_path = f"{path_base}LOG/logPedidosProcesados.txt"
fail_path = f"{path_base}LOG/logPedidosError.txt"
developer_path = f"{path_base}LOG/logDeveloper.txt"
json_path = f"{path_base}JSON/"

def main():

    #VARIABLES GLOBALES
    now_date = datetime.today()
    now_date = datetime.strftime(now_date,"%Y-%m-%d %H-%M-%S")
    other_date = datetime.today()
    other_date = datetime.strftime(other_date,"%Y-%m-%d")


    CONEXION_SHAREPOINT = conexion_maaji.sharepoint_connection()
    LISTA_ARCHIVOS_CARPET_PROCESO = conexion_maaji.folder_details(CONEXION_SHAREPOINT, conexion_maaji.folder_relative_path_in_process)

    count = 0
    for archivo in LISTA_ARCHIVOS_CARPET_PROCESO:
        if archivo:
            file_relative_path = f'{conexion_maaji.folder_relative_path_in_process}/{LISTA_ARCHIVOS_CARPET_PROCESO[count]}'
            conexion_maaji.download_file_from_sharepoint(CONEXION_SHAREPOINT, file_relative_path, path_base)
            # conversion()
            # # conexion_maaji.upload_file_joor(CONEXION_SHAREPOINT, conexion_maaji.folder_relative_path_reject, LISTA_ARCHIVOS_CARPET_PROCESO[count], file_relative_path)
            # conexion_maaji.upload_file_joor(CONEXION_SHAREPOINT, conexion_maaji.folder_relative_path_finalized, LISTA_ARCHIVOS_CARPET_PROCESO[count], file_relative_path)
            # conexion_maaji.delete_file_joor(CONEXION_SHAREPOINT, file_relative_path)
            count += 1

    conversion()

    count = 0
    for archivo in LISTA_ARCHIVOS_CARPET_PROCESO:
        if archivo:
            time.sleep(15)
            file_relative_path = f'{conexion_maaji.folder_relative_path_in_process}/{LISTA_ARCHIVOS_CARPET_PROCESO[count]}'
            conexion_maaji.upload_file_joor(CONEXION_SHAREPOINT, conexion_maaji.folder_relative_path_finalized, LISTA_ARCHIVOS_CARPET_PROCESO[count], file_relative_path)
            count += 1

    count = 0
    for archivo in LISTA_ARCHIVOS_CARPET_PROCESO:
        if archivo:
            time.sleep(15)
            file_relative_path = f'{conexion_maaji.folder_relative_path_in_process}/{LISTA_ARCHIVOS_CARPET_PROCESO[count]}'
            conexion_maaji.delete_file_joor(CONEXION_SHAREPOINT, file_relative_path)
            # conexion_maaji.delete_file_joor(CONEXION_SHAREPOINT, file_relative_path, LISTA_ARCHIVOS_CARPET_PROCESO[count])
            count += 1


    conexion_maaji.upload_file_log_joor(CONEXION_SHAREPOINT, conexion_maaji.folder_relative_path_log, path_base)
    # conexion_maaji.upload_file_json_joor(CONEXION_SHAREPOINT, conexion_maaji.folder_relative_path_json, path_base)
    # mover_archivos_a_ejecutados.mover_archivos_ejecutados()


if __name__ == "__main__":
    while True:
        try:
            esperar_hora_proceso()
            success = main()

        except Exception as e:
            logger.error(
                f"Error general en el proceso: {e}",
                exc_info=True
            )

        logger.info("Ciclo completado, esperando siguiente ejecución")
