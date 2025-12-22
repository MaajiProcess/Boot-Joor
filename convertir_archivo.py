import os
import pandas
import basededatos
import creaciontxt
import json
import validaciones
from datetime import datetime
import servicioD365
from concurrent.futures import ThreadPoolExecutor
import time
import enviar_correo
import mover_archivos_a_ejecutados

def conversion():
    # Especificar la ruta de la carpeta
    folder_path = '/home/automatizacion/Documents/BotJoor2024/EXCEL/PROCESO/'
    folder_json = '/home/automatizacion/Documents/BotJoor2024/JSON/'

    # folder_path = 'C:/Users/dtrivino/OneDrive - MAS S.A.S/Documentos/BotJoor2024/EXCEL/PROCESO/'
    # folder_json = 'C:/Users/dtrivino/OneDrive - MAS S.A.S/Documentos/BotJoor2024/JSON/'

    # eliminar datos de la db
    basededatos.delete_order()
    
    # Obtener la lista de archivos en la carpeta
    files = os.listdir(folder_path)
    
    # Iterar sobre la lista de archivos
    for file_name in files:
        file_path = os.path.join(folder_path, file_name)
        # Verificar si es un archivo
        if os.path.isfile(file_path):
            print(f'Archivo: {file_name}')
            print(file_path)
            df = pandas.read_excel(file_path)
            for index, row in df.iterrows():
                basededatos.save_order(row, file_name)
    #Mover archivos a ejecutados
    # mover_archivos_a_ejecutados.mover_archivos_excel()

    lista_json=[]
    for order in basededatos.Order.select(basededatos.Order.referencia_del_cliente).distinct():
        print(order.referencia_del_cliente)
        print("--------------------------")
        header_order = basededatos.Order.select().where(basededatos.Order.referencia_del_cliente == order.referencia_del_cliente).first()
        lineas = []
        errores_totales = []
        referencia_invalida = False
        for linea in basededatos.Order.select().where(basededatos.Order.referencia_del_cliente == order.referencia_del_cliente):
            # obligatorios_ok = validaciones.campos_obligatorios(linea)
            # print("obligatorios Ok: " + str(obligatorios_ok))
            # if obligatorios_ok:
            #     talla_validada = validaciones.modificar_talla(linea.talla)
            #     lineas.append({"Cantidad": linea.Cantidad,"Precio": linea.precio_unitario_sin_iva,"Referenciacorta": linea.codigo_de_articulo,"Talla": talla_validada,"Descuentoporcentaje": linea.descuento_porcentaje,"Descuentovalor": linea.descuento_valor})
            # else:
            #     break


            errores = validaciones.campos_obligatorios(linea)

            if errores:
                referencia_invalida = True  # ⬅️ marca la referencia completa
                for error in errores:
                    errores_totales.append(
                        f"Ref: {linea.referencia_del_cliente} | "
                        f"Error: {error}"
                    )
                continue  # ⬅️ pasa a la siguiente línea

            #Si encontro error, esa referencia no se debe crear asi tenga lineas validas
            
            # ⚠️ Si la referencia ya es inválida, NO guardes líneas buenas
            if referencia_invalida:
                continue

            # Línea válida → se procesa
            talla_validada = validaciones.modificar_talla(linea.talla)
            lineas.append({"Cantidad": linea.Cantidad,"Precio": linea.precio_unitario_sin_iva,"Referenciacorta": linea.codigo_de_articulo,"Talla": talla_validada,"Descuentoporcentaje": linea.descuento_porcentaje,"Descuentovalor": linea.descuento_valor})

        if referencia_invalida:
        # ❌ NO se crea el pedido en D365
            if errores_totales:
                mensaje = (
                    f"Se encontraron errores en algunas líneas "
                    f"de la referencia {order.referencia_del_cliente}\n\n"
                    + "\n".join(errores_totales)
                )

                enviar_correo.email(mensaje, True, linea.archivo)
        else:    
            # if obligatorios_ok:
            if lineas:
                #Hasta aqui hice cambios - antiguo es obligatorios_ok

                Fechaenviosolicitada = datetime.strptime(header_order.fecha_envio_solicitada[:-9],"%Y-%m-%d")
                Fechacancelacion = datetime.strptime(header_order.fecha_canelacion[:-9],"%Y-%m-%d")
                cuentaCliente = ""
                if header_order.cuenta_del_cliente == "nan":
                    cuentaCliente = ""
                else:
                    if header_order.cuenta_del_cliente == "6,1423E+12":
                        cuentaCliente = "6142301540044"
                    elif header_order.cuenta_del_cliente == "911759512":
                        cuentaCliente = "0911759512"
                    else:
                        cuentaCliente = header_order.cuenta_del_cliente

                    if (header_order.fecha_envio_confirmada == "nan" or header_order.fecha_envio_confirmada == "NaT"): 
                        fechanevioconfirmada = "1900-01-01"
                    else:
                        fechanevioconfirmada = header_order.fecha_envio_confirmada
                data = {
                    "_Contract": {
                        "Cuentacliente": cuentaCliente.replace("_", ""),
                        "Idlocacioncliente": "" if header_order.id_locacion_del_cliente.replace("_", "") == "nan" else header_order.id_locacion_del_cliente.replace("_", ""),
                        "Referenciacliente": "" if header_order.referencia_del_cliente.split(".")[0] == "nan" else header_order.referencia_del_cliente.split(".")[0],
                        "PedidodelCliente": "" if header_order.pedido_del_cliente == "nan" else header_order.pedido_del_cliente,
                        "Fechasolicitudcliente": "" if header_order.fecha_solicitud_cliente == "nan" else header_order.fecha_solicitud_cliente,
                        "TipodePedidoPORINI": "" if header_order.tipo_de_pedido_PORINI == "nan" else header_order.tipo_de_pedido_PORINI,
                        "Fechaenviosolicitada": "" if str(Fechaenviosolicitada) == "nan" else str(Fechaenviosolicitada),
                        "Fechaenvioconfirmada": fechanevioconfirmada,
                        "Fechacancelacion": "1900-01-01" if str(Fechacancelacion) == "nan" else str(Fechacancelacion),
                        "Divisa": "" if header_order.divisa == "nan" else header_order.divisa,
                        "Conjunto": "" if header_order.Conjunto == "nan" else header_order.Conjunto,
                        "Responsableventa": "" if header_order.responsable_venta == "nan" else header_order.responsable_venta,
                        "Lugarfisico": "" if header_order.lugar_físico == "nan" else header_order.lugar_físico,
                        "Reserva": "" if header_order.reserva == "nan" else header_order.reserva,
                        "Calcularimpuesto": "" if header_order.calcular_impuesto_precio_cero == "nan" else header_order.calcular_impuesto_precio_cero,
                        "Requiereempaquederegalo": "" if header_order.requiere_empaque_regalo == "nan" else header_order.requiere_empaque_regalo,
                        "SalesLines": "" if lineas == "nan" else lineas,
                        "Sitio": "" if header_order.sitio == "nan" else header_order.sitio,
                        "Almacen": "" if header_order.almacen == "nan" else header_order.almacen,
                        "Ubicacion": "" if header_order.ubicacion == "nan" else header_order.ubicacion,
                        "Grupoimpuestosarticulos": "" if header_order.grupo_de_impuesto_de_articulos == "nan" else header_order.grupo_de_impuesto_de_articulos,
                        "Restriccion": "" if header_order.restriccion == "nan" else header_order.restriccion,
                        "Descripcion": "" if header_order.descripcion == "nan" else header_order.descripcion,
                        "Tipo": "" if header_order.tipo == "nan" else header_order.tipo,
                        "Esadjunto": "" if header_order.por_defecto_es_adjunto == "nan" else header_order.por_defecto_es_adjunto,
                        "Notas": "" if header_order.Notas == "nan" else header_order.Notas
                    }
                }
                json_string = validaciones.replace_single_quotes_with_double_quotes(data)
                lista_json.append(json_string)

    if len(lista_json) > 0:
        # print json
        for file in lista_json:
            # print(file)
            data = json.loads(file)
            ref = str(data['_Contract']['Referenciacliente']).replace("/","-")
            creaciontxt.append_to_file(folder_json+ref+".json", file)

        print(len(lista_json))
        executor = ThreadPoolExecutor(max_workers=len(lista_json))


        for i in lista_json:
            future = executor.submit(servicioD365.request_dynamics, i)
            future.daemon = True

        # mover_archivos_a_ejecutados.mover_archivos_json()

        for x in range(980):
            time.sleep(1)
            print(x)

    mover_archivos_a_ejecutados.mover_archivos_ejecutados()

    file_correo = "/home/automatizacion/Documents/BotJoor2024/LOG/logCorreo.txt"
    # file_correo = "C:/Users/dtrivino/OneDrive - MAS S.A.S/Documentos/BotJoor2024/LOG/logCorreo.txt"
    with open(file_correo, 'r') as f:
        textCorreo = f.read()

    try:
        if textCorreo != "":
            enviar_correo.email(str(textCorreo),True, "Carga actual")
    except Exception as e:
        print("Error en envio de correo")
        print(e)

    with open(file_correo, 'w') as f:
        pass
    
    # mover_archivos_a_ejecutados.mover_archivos_ejecutados()