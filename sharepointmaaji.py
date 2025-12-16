import os, glob, io, sys, requests, math, base64, smtplib
from office365.runtime.auth.client_credential import ClientCredential
from office365.sharepoint.client_context import ClientContext
from office365.sharepoint.files.file import File
import pandas as pd
import time
from dotenv import load_dotenv
import os

load_dotenv()

DEBUG = False

site_url = os.getenv("SITE_URL_SHAREPOINT")
client_id = os.getenv("CLIENT_ID_SHAREPOINT")
client_secret = os.getenv("CLIENT_SECRET_SHAREPOINT")

if DEBUG:
    folder_relative_path_in_process = '/sites/MaajiB2B/Documentos compartidos/OFICIAL TOM + CX B2B -B2C/TOM + Accounts Operations/Procesos TOM B2B/12. Macros/JOOR/UPLOAD ORDERS JOOR-D365/En Proceso pruebas'
    folder_relative_path_reject = '/sites/MaajiB2B/Documentos compartidos/OFICIAL TOM + CX B2B -B2C/TOM + Accounts Operations/Procesos TOM B2B/12. Macros/JOOR/UPLOAD ORDERS JOOR-D365/Cancelado pruebas'
    folder_relative_path_finalized = '/sites/MaajiB2B/Documentos compartidos/OFICIAL TOM + CX B2B -B2C/TOM + Accounts Operations/Procesos TOM B2B/12. Macros/JOOR/UPLOAD ORDERS JOOR-D365/Terminado pruebas'
    folder_relative_path_log = '/sites/MaajiB2B/Documentos compartidos/OFICIAL TOM + CX B2B -B2C/TOM + Accounts Operations/Procesos TOM B2B/12. Macros/JOOR/UPLOAD ORDERS JOOR-D365/LogPruebas'
    folder_relative_path_json = '/sites/MaajiB2B/Documentos compartidos/OFICIAL TOM + CX B2B -B2C/TOM + Accounts Operations/Procesos TOM B2B/12. Macros/JOOR/UPLOAD ORDERS JOOR-D365/Json pruebas'
else:
    folder_relative_path_in_process = '/sites/MaajiB2B/Documentos compartidos/OFICIAL TOM + CX B2B -B2C/TOM + Accounts Operations/Procesos TOM B2B/12. Macros/JOOR/UPLOAD ORDERS JOOR-D365/En Proceso'
    folder_relative_path_reject = '/sites/MaajiB2B/Documentos compartidos/OFICIAL TOM + CX B2B -B2C/TOM + Accounts Operations/Procesos TOM B2B/12. Macros/JOOR/UPLOAD ORDERS JOOR-D365/Cancelado'
    folder_relative_path_finalized = '/sites/MaajiB2B/Documentos compartidos/OFICIAL TOM + CX B2B -B2C/TOM + Accounts Operations/Procesos TOM B2B/12. Macros/JOOR/UPLOAD ORDERS JOOR-D365/Terminado'
    folder_relative_path_log = '/sites/MaajiB2B/Documentos compartidos/OFICIAL TOM + CX B2B -B2C/TOM + Accounts Operations/Procesos TOM B2B/12. Macros/JOOR/UPLOAD ORDERS JOOR-D365/Log'
    folder_relative_path_json = '/sites/MaajiB2B/Documentos compartidos/OFICIAL TOM + CX B2B -B2C/TOM + Accounts Operations/Procesos TOM B2B/12. Macros/JOOR/UPLOAD ORDERS JOOR-D365/Json'

def sharepoint_connection():
    client_credentials = ClientCredential(client_id, client_secret)
    ctx = ClientContext(site_url).with_credentials(client_credentials)
    web = ctx.web
    ctx.load(web)
    ctx.execute_query()
    print('Authenticated into SharePoint as:', web.properties['Title'])
    return ctx

def folder_details(ctx, folder_relative_path_in_process):
    '''
    LECTURA DE ARCHIVOS EN LA CARPETA
    @PARAM: ctx = VARIABLE DE CONEXIÓN AL SHAREPOINT
    @PARAM: folder_relative_path = RUTA DE LA CARPETA DONDE SE QUIEREN LEER LOS ARCHIVOS
    '''
    folder = ctx.web.get_folder_by_server_relative_url(folder_relative_path_in_process)
    fold_names = []
    sub_folders = folder.files
    ctx.load(sub_folders)
    ctx.execute_query()
    for s_folder in sub_folders:
        fold_names.append(s_folder.properties['Name'])
    return fold_names

def download_file_from_sharepoint(ctx, file_relative_path, path_base):
    '''
    Se carga los archivos de folder_relative_path_in_process
    DESCARGA DE ARCHIVOS DE LA CARPETA A UNA RUTA LOCAL
    @PARAM: ctx = VARIABLE DE CONEXIÓN AL SHAREPOINT
    @PARAM: file_relative_path = RUTA DEL ARCHIVO
    '''
    try:
        file_name = file_relative_path.split('/')[-1]
        response = File.open_binary(ctx, file_relative_path)
        df = pd.read_excel(io.BytesIO(response.content), engine='openpyxl')
        download_path = f'{path_base}EXCEL/PROCESO/{file_name}'
        df.to_excel(download_path, index=False)
        print(f'File "{file_name}" downloaded to: {download_path}')
    except Exception as e:
        print(f"***Error al descargar el archivo {file_name}***")

    return "Archivo cargado"

def upload_file_log_joor(ctx, folder_relative_path, path_base):
    '''
    CARGA DE ARCHIVOS LOG A SHAREPOINT
    @PARAM: ctx = VARIABLE DE CONEXIÓN AL SHAREPOINT
    @PARAM: folder_relative_path = RUTA DE LA CARPETA DE DONDE SE VAN A CARGAR LOS ARCHIVOS
    '''
    target_folder = ctx.web.get_folder_by_server_relative_url(folder_relative_path)
    log_list = glob.glob(os.path.join(f"{path_base}LOG/","*.txt"))
    for l in log_list:
        file_content = open(l,"r")
        file_text = file_content.read()
        name = l.replace(f"{path_base}LOG\\","")
        target_folder.upload_file(name, file_text.encode('utf-8')).execute_query()

def upload_file_json_joor(ctx, folder_relative_path, path_base):
    '''
    CARGA DE ARCHIVOS JSON A SHAREPOINT
    @PARAM: ctx = VARIABLE DE CONEXIÓN AL SHAREPOINT
    @PARAM: folder_relative_path = RUTA DE LA CARPETA DE DONDE SE VAN A CARGAR LOS ARCHIVOS
    '''
    target_folder = ctx.web.get_folder_by_server_relative_url(folder_relative_path)
    log_list = glob.glob(os.path.join(f"{path_base}JSON/","*.json"))
    for l in log_list:
        file_content = open(l,"r")
        file_text = file_content.read()
        name = l.replace(f"{path_base}JSON\\","")
        target_folder.upload_file(name, file_text.encode('utf-8')).execute_query()

def upload_file_joor(ctx, folder_relative_path, name, file_relative_path):
    response = File.open_binary(ctx, file_relative_path)
    df = pd.read_excel(io.BytesIO(response.content))
    target_folder = ctx.web.get_folder_by_server_relative_url(folder_relative_path)
    buffer = io.BytesIO()
    df.to_excel(buffer, index=False)
    buffer.seek(0)
    file_content = buffer.read()
    target_folder.upload_file(name, file_content).execute_query()

def delete_file_joor(ctx, file_relative_path):
# def delete_file_joor(ctx, file_relative_path, file_name):
    '''
    BORRADO DE ARCHIVOS A SHAREPOINT
    @PARAM: ctx = VARIABLE DE CONEXIÓN AL SHAREPOINT
    @PARAM: file_relative_path = RUTA DEL ARCHIVO DE DONDE SE VAN A ELIMINAR
    '''
    file_to_delete = ctx.web.get_file_by_server_relative_path(file_relative_path)
    ctx.load(file_to_delete)
    ctx.execute_query()
    file_to_delete.delete_object()
    ctx.execute_query()
    # try:

    #     folder = ctx.web.get_folder_by_server_relative_url(file_relative_path)
    #     ctx.load(folder)
    #     ctx.execute_query()
    #     file = folder.files.get_by_url(file_name)
    #     file.delete_object()
    #     ctx.execute_query()

    #     print(f"Archivo '{file_name}' eliminado correctamente.")

    # except Exception as e:
    #     print(f"No se pudo eliminar el archivo '{file_name}'. Error: {e}")