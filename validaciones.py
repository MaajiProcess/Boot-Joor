from datetime import datetime
import json
import enviar_correo

now_date = datetime.today()
now_date = datetime.strftime(now_date,"%Y-%m-%d %H-%M-%S")
other_date = datetime.today()
other_date = datetime.strptime(str(other_date)[:10],"%Y-%m-%d")

def replace_single_quotes_with_double_quotes(dictionary):
    new_dict = dictionary.copy()  # Create a copy to avoid modifying the original
    for key, value in new_dict.items():
        if isinstance(value, str):
            new_dict[key] = value.replace("'", '"')
    return json.dumps(new_dict)

# def campos_obligatorios(order):
#     if order.cuenta_del_cliente == "nan":
#         mensaje = f"Ref: {order.referencia_del_cliente} Fecha de ejecución: " + str(now_date) + " | " + f"Error: El campo cuenta_del_cliente no puede estar vacío, es un campo obligatorio"
#         enviar_correo.email(mensaje,True, order.archivo)
#         return False
#     if order.id_locacion_del_cliente == "nan":
#         mensaje = f"Ref: {order.referencia_del_cliente} Fecha de ejecución: " + str(now_date) + " | " + f"Error: El campo id_locacion_del_cliente no puede estar vacío, es un campo obligatorio"
#         enviar_correo.email(mensaje,True, order.archivo)
#         return False
#     if order.referencia_del_cliente == "nan":
#         mensaje = f"Ref: {order.referencia_del_cliente} Fecha de ejecución: " + str(now_date) + " | " + f"Error: El campo referencia_del_cliente no puede estar vacío, es un campo obligatorio"
#         enviar_correo.email(mensaje,True, order.archivo)
#         return False
#     if order.pedido_del_cliente == "nan":
#         mensaje = f"Ref: {order.referencia_del_cliente} Fecha de ejecución: " + str(now_date) + " | " + f"Error: El campo pedido_del_cliente no puede estar vacío, es un campo obligatorio"
#         enviar_correo.email(mensaje,True, order.archivo)
#         return False
#     if order.fecha_solicitud_cliente == "nan":
#         mensaje = f"Ref: {order.referencia_del_cliente} Fecha de ejecución: " + str(now_date) + " | " + f"Error: El campo fecha_solicitud_cliente no puede estar vacío, es un campo obligatorio"
#         enviar_correo.email(mensaje,True, order.archivo)
#         return False
#     if order.tipo_de_pedido_PORINI == "nan":
#         mensaje = f"Ref: {order.referencia_del_cliente} Fecha de ejecución: " + str(now_date) + " | " + f"Error: El campo tipo_de_pedido_PORINI no puede estar vacío, es un campo obligatorio"
#         enviar_correo.email(mensaje,True, order.archivo)
#         return False
#     if order.fecha_envio_solicitada == "nan":
#         mensaje = f"Ref: {order.referencia_del_cliente} Fecha de ejecución: " + str(now_date) + " | " + f"Error: El campo fecha_envio_solicitada no puede estar vacío, es un campo obligatorio"
#         enviar_correo.email(mensaje,True, order.archivo)
#         return False
#     else:
#         fecha = str(order.fecha_envio_solicitada[:-9])
#         print(fecha)
#         Fechaenviosolicitada = datetime.strptime(fecha,"%Y-%m-%d")
#         if Fechaenviosolicitada < other_date:
#             mensaje = f"Ref: {order.referencia_del_cliente} Fecha de ejecución: " + str(now_date) + " | " + f"Error: La fecha de envio es antigua"
#             enviar_correo.email(mensaje,True, order.archivo)
#             return False
#     if order.divisa == "nan":
#         mensaje = f"Ref: {order.referencia_del_cliente} Fecha de ejecución: " + str(now_date) + " | " + f"Error: El campo divisa no puede estar vacío, es un campo obligatorio"
#         enviar_correo.email(mensaje,True, order.archivo)
#         return False
#     if order.responsable_venta == "nan":
#         mensaje = f"Ref: {order.referencia_del_cliente} Fecha de ejecución: " + str(now_date) + " | " + f"Error: El campo responsable_venta no puede estar vacío, es un campo obligatorio"
#         enviar_correo.email(mensaje,True, order.archivo)
#         return False
#     if order.lugar_físico == "nan":
#         mensaje = f"Ref: {order.referencia_del_cliente} Fecha de ejecución: " + str(now_date) + " | " + f"Error: El campo lugar_físico no puede estar vacío, es un campo obligatorio"
#         enviar_correo.email(mensaje,True, order.archivo)
#         return False
#     if order.reserva == "nan":
#         mensaje = f"Ref: {order.referencia_del_cliente} Fecha de ejecución: " + str(now_date) + " | " + f"Error: El campo reserva no puede estar vacío, es un campo obligatorio"
#         enviar_correo.email(mensaje,True, order.archivo)
#         return False
#     if order.calcular_impuesto_precio_cero == "nan":
#         mensaje = f"Ref: {order.referencia_del_cliente} Fecha de ejecución: " + str(now_date) + " | " + f"Error: El campo calcular_impuesto_precio_cero no puede estar vacío, es un campo obligatorio"
#         enviar_correo.email(mensaje,True, order.archivo)
#         return False
#     if order.requiere_empaque_regalo == "nan":
#         mensaje = f"Ref: {order.referencia_del_cliente} Fecha de ejecución: " + str(now_date) + " | " + f"Error: El campo requiere_empaque_regalo no puede estar vacío, es un campo obligatorio"
#         enviar_correo.email(mensaje,True, order.archivo)
#         return False
#     if order.codigo_de_articulo == "nan":
#         mensaje = f"Ref: {order.referencia_del_cliente} Fecha de ejecución: " + str(now_date) + " | " + f"Error: El campo codigo_de_articulo no puede estar vacío, es un campo obligatorio"
#         enviar_correo.email(mensaje,True, order.archivo)
#         return False
#     if order.Cantidad == "nan":
#         mensaje = f"Ref: {order.referencia_del_cliente} Fecha de ejecución: " + str(now_date) + " | " + f"Error: El campo Cantidad no puede estar vacío, es un campo obligatorio"
#         enviar_correo.email(mensaje,True, order.archivo)
#         return False
#     if order.precio_unitario_sin_iva == "nan":
#         mensaje = f"Ref: {order.referencia_del_cliente} Fecha de ejecución: " + str(now_date) + " | " + f"Error: El campo precio_unitario_sin_iva no puede estar vacío, es un campo obligatorio"
#         enviar_correo.email(mensaje,True, order.archivo)
#         return False
#     if order.descuento_porcentaje == "nan":
#         mensaje = f"Ref: {order.referencia_del_cliente} Fecha de ejecución: " + str(now_date) + " | " + f"Error: El campo descuento_porcentaje no puede estar vacío, es un campo obligatorio"
#         enviar_correo.email(mensaje,True, order.archivo)
#         return False
#     if order.descuento_valor == "nan":
#         mensaje = f"Ref: {order.referencia_del_cliente} Fecha de ejecución: " + str(now_date) + " | " + f"Error: El campo descuento_valor no puede estar vacío, es un campo obligatorio"
#         enviar_correo.email(mensaje,True, order.archivo)
#         return False
#     if order.sitio == "nan":
#         mensaje = f"Ref: {order.referencia_del_cliente} Fecha de ejecución: " + str(now_date) + " | " + f"Error: El campo sitio no puede estar vacío, es un campo obligatorio"
#         enviar_correo.email(mensaje,True, order.archivo)
#         return False
#     if order.almacen == "nan":
#         mensaje = f"Ref: {order.referencia_del_cliente} Fecha de ejecución: " + str(now_date) + " | " + f"Error: El campo almacen no puede estar vacío, es un campo obligatorio"
#         enviar_correo.email(mensaje,True, order.archivo)
#         return False
#     if order.grupo_de_impuesto_de_articulos == "nan":
#         mensaje = f"Ref: {order.referencia_del_cliente} Fecha de ejecución: " + str(now_date) + " | " + f"Error: El campo grupo_de_impuesto_de_articulos no puede estar vacío, es un campo obligatorio"
#         enviar_correo.email(mensaje,True, order.archivo)
#         return False
#     if order.fecha_canelacion == "nan":
#         mensaje = f"Ref: {order.referencia_del_cliente} Fecha de ejecución: " + str(now_date) + " | " + f"Error: El campo fecha_cancelacion no puede estar vacío, es un campo obligatorio"
#         enviar_correo.email(mensaje,True, order.archivo)
#         return False
#     else:
#         Fechacancelacion = datetime.strptime(order.fecha_canelacion[:-9],"%Y-%m-%d")
#         if Fechacancelacion < other_date:
#             mensaje = f"Ref: {order.referencia_del_cliente} Fecha de ejecución: " + str(now_date) + " | " + f"Error: La fecha de cancelación es antigua"
#             enviar_correo.email(mensaje,True, order.archivo)
#             return False
        
#     return True





def campos_obligatorios(order):

    errores = []

    if order.cuenta_del_cliente == "nan":
        errores.append("El campo cuenta_del_cliente no puede estar vacío, es un campo obligatorio")
    if order.id_locacion_del_cliente == "nan":
        errores.append("El campo id_locacion_del_cliente no puede estar vacío, es un campo obligatorio")
    if order.referencia_del_cliente == "nan":
        errores.append("El campo referencia_del_cliente no puede estar vacío, es un campo obligatorio")
    if order.pedido_del_cliente == "nan":
        errores.append("El campo pedido_del_cliente no puede estar vacío, es un campo obligatorio")
    if order.fecha_solicitud_cliente == "nan":
        errores.append("El campo fecha_solicitud_cliente no puede estar vacío, es un campo obligatorio")
    if order.tipo_de_pedido_PORINI == "nan":
        errores.append("El campo tipo_de_pedido_PORINI no puede estar vacío, es un campo obligatorio")
    if order.fecha_envio_solicitada == "nan":
        errores.append("El campo fecha_envio_solicitada no puede estar vacío, es un campo obligatorio")
    else:
        # fecha = str(order.fecha_envio_solicitada[:-9])
        # print(fecha)
        # Fechaenviosolicitada = datetime.strptime(fecha,"%Y-%m-%d")
        # if Fechaenviosolicitada < other_date:
        #     errores.append("La fecha de envio es antigua")

        try:
            fecha_str = str(order.fecha_envio_solicitada)[:10]  # YYYY-MM-DD
            Fechaenviosolicitada = datetime.strptime(fecha_str, "%Y-%m-%d")

            if Fechaenviosolicitada < other_date:
                errores.append("La fecha de envío es anterior a la permitida")

        except (ValueError, TypeError):
            errores.append(f"El valor en el campo fecha envio solicitada: '{order.fecha_envio_solicitada}' no es una fecha válida (YYYY-MM-DD)")
    if order.divisa == "nan":
        errores.append("El campo divisa no puede estar vacío, es un campo obligatorio") 
    if order.responsable_venta == "nan":
        errores.append("El campo responsable_venta no puede estar vacío, es un campo obligatorio")
    if order.lugar_físico == "nan":
        errores.append("El campo lugar_físico no puede estar vacío, es un campo obligatorio")
    if order.reserva == "nan":
        errores.append("El campo reserva no puede estar vacío, es un campo obligatorio")
    if order.calcular_impuesto_precio_cero == "nan":
        errores.append("El campo calcular_impuesto_precio_cero no puede estar vacío, es un campo obligatorio")
    if order.requiere_empaque_regalo == "nan":
        errores.append("El campo requiere_empaque_regalo no puede estar vacío, es un campo obligatorio")
    if order.codigo_de_articulo == "nan":
        errores.append("El campo codigo_de_articulo no puede estar vacío, es un campo obligatorio")
    if order.Cantidad == "nan":
        errores.append("El campo Cantidad no puede estar vacío, es un campo obligatorio")
    if order.precio_unitario_sin_iva == "nan":
        errores.append("El campo precio_unitario_sin_iva no puede estar vacío, es un campo obligatorio")
    if order.descuento_porcentaje == "nan":
        errores.append("El campo descuento_porcentaje no puede estar vacío, es un campo obligatorio")
    if order.descuento_valor == "nan":
        errores.append("El campo descuento_valor no puede estar vacío, es un campo obligatorio")
    if order.sitio == "nan":
        errores.append("El campo sitio no puede estar vacío, es un campo obligatorio")
    if order.almacen == "nan":
        errores.append("El campo almacen no puede estar vacío, es un campo obligatorio")
    if order.grupo_de_impuesto_de_articulos == "nan":
        errores.append("El campo grupo_de_impuesto_de_articulos no puede estar vacío, es un campo obligatorio")
    if order.fecha_canelacion == "nan":
        errores.append("El campo fecha_cancelacion no puede estar vacío, es un campo obligatorio")
    else:
        # Fechacancelacion = datetime.strptime(order.fecha_canelacion[:-9],"%Y-%m-%d")
        # if Fechacancelacion < other_date:
        #     errores.append("La fecha de cancelación es antigua")

        try:
            Fechacancelacion_str = str(order.fecha_canelacion)[:10]  # YYYY-MM-DD
            Fechacancelacion = datetime.strptime(Fechacancelacion_str, "%Y-%m-%d")

            if Fechacancelacion < other_date:
                errores.append("La fecha de cancelación es antigua")

        except (ValueError, TypeError):
            errores.append(f"El valor en el campo fecha cancelacion '{order.fecha_canelacion}' no es una fecha válida (YYYY-MM-DD)")
        
    return errores





def modificar_talla(talla):
    if talla == "2":
        talla = "0" + talla
        return str(talla)
    elif talla == "4":
        talla = "0" + talla
        return str(talla)
    elif talla == "6":
        talla = "0" + talla
        return str(talla)
    elif talla == "8":
        talla = "0" + talla
        return str(talla)
    else:
        return str(talla)