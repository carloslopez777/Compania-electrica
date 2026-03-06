from entidades.cliente import Cliente
from entidades.recibo import Recibo
from enums.tarifa import Tarifa
from datetime import datetime

PRECIO_KWH_HORA = 0.80

print("===========Datos del Cliente============")

print("Nombre:")
nombre = input("")

print("Dirección:")
dirección = input("")

print("Teléfono:")
teléfono = input("")

print("Código Postal:")
código_postal = input("")

cliente1 = Cliente(nombre, dirección, teléfono, código_postal)

print("===========Datos del recibo============")

print("Fecha actual: ")
fecha = input(datetime.now())

print("Medición del útlimo mes del cliente: ")
medición_anterior = float(input(""))

print("Medición actual del cliente: ")
medición_actual = float(input(""))

print("Tarifa del cliente: ")
for tarifa in Tarifa:
    print(f"{tarifa.value} - {tarifa.name}")
print("Ingresa el tipo de tarifa del cliente: ")
opcion = float(input())

recibo1 = Recibo(cliente1, fecha, medición_anterior, medición_actual, Tarifa(opcion))

consumo_total = recibo1.calcular_consumo_mensual(PRECIO_KWH_HORA)

print(f"El consumo total del cliente es de: {consumo_total}")
print("")