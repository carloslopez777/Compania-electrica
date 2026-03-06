from entidades.cliente import Cliente
from enums.tarifa import Tarifa
from datetime import datetime

class Recibo:
    
    def __init__(self, cliente: Cliente, fecha: datetime, medición_anterior: float 
                 ,medición_actual: float, tarifa: Tarifa):
        self.cliente = cliente
        self.fecha = fecha
        self.medición_anterior = medición_anterior
        self.medición_actual = medición_actual
        self.tarifa = tarifa
        
    def calcular_consumo_mensual(self, precio_kwh_hora) -> float:
        consumo = self.medición_actual - self.medición_anterior
        if self.tarifa == Tarifa.TARIFA_DOMÉSTICA:           
            total = consumo * Tarifa.TARIFA_DOMÉSTICA.value
        elif self.tarifa == Tarifa.TARIFA_EMPRESARIAL:    
            total = consumo * Tarifa.TARIFA_EMPRESARIAL.value
        elif self.tarifa == Tarifa.TARIFA_ALUMBRADO_PÚBLICO:
            total = consumo * Tarifa.TARIFA_ALUMBRADO_PÚBLICO.value
        return total