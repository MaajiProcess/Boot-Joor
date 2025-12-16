from peewee import *

db = SqliteDatabase('orders.db')

class Order(Model):
    cuenta_del_cliente = CharField()
    id_locacion_del_cliente = CharField()
    referencia_del_cliente = CharField()
    pedido_del_cliente = CharField()
    fecha_solicitud_cliente = CharField()
    tipo_de_pedido_PORINI = CharField()
    fecha_envio_solicitada = CharField()
    fecha_envio_confirmada = CharField()
    fecha_canelacion = CharField()
    divisa = CharField()
    Conjunto = CharField()
    responsable_venta = CharField()
    lugar_físico = CharField()
    reserva = CharField()
    calcular_impuesto_precio_cero = CharField()
    requiere_empaque_regalo = CharField()
    codigo_de_articulo = CharField()
    talla = CharField()
    Cantidad = CharField()
    precio_unitario_sin_iva = CharField()
    descuento_porcentaje = CharField()
    descuento_valor = CharField()
    sitio = CharField()
    almacen = CharField()
    ubicacion = CharField()
    grupo_de_impuesto_de_articulos = CharField()
    restriccion = CharField()
    descripcion = CharField()
    tipo = CharField()
    por_defecto_es_adjunto = CharField()
    Notas = CharField()
    archivo = CharField()

    class Meta:
        database = db # This model uses the "orders.db" database.

db.connect()
db.create_tables([Order])

def save_order(data, nombre_archivo):
    registro = Order(cuenta_del_cliente = str(data[0]),id_locacion_del_cliente = str(data[1]),referencia_del_cliente = str(data[2]),pedido_del_cliente = str(data[3]),fecha_solicitud_cliente = str(data[4]),tipo_de_pedido_PORINI = str(data[5]),fecha_envio_solicitada = str(data[6]),fecha_envio_confirmada = str(data[7]),fecha_canelacion = str(data[8]),divisa = str(data[9]),Conjunto = str(data[10]),responsable_venta = str(data[11]),lugar_físico = str(data[12]),reserva = str(data[13]),calcular_impuesto_precio_cero = str(data[14]),requiere_empaque_regalo = str(data[15]),codigo_de_articulo = str(data[16]),talla = str(data[17]),Cantidad = str(data[18]),precio_unitario_sin_iva = str(data[19]),descuento_porcentaje = str(data[20]),descuento_valor = str(data[21]),sitio = str(data[22]),almacen = str(data[23]),ubicacion = str(data[24]),grupo_de_impuesto_de_articulos = str(data[25]),restriccion = str(data[26]),descripcion = str(data[27]),tipo = str(data[28]),por_defecto_es_adjunto = str(data[29]),Notas = str(data[30]), archivo=str(nombre_archivo))
    registro.save()
    # try:
        
    # except Exception as e:
    #     print("Error guardando en la base de datos")
    #     print(e)

def delete_order():
    Order.delete().execute()
    
db.close()