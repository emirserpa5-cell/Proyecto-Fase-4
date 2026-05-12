from excepciones import ReservaError
from entidad import EntidadGeneral

class Reserva(EntidadGeneral):
    def __init__(self, cliente, servicio, duracion):
        super().__init__()
        if duracion <= 0:
            raise ReservaError("La duración de la reserva debe ser mayor a 0.")

        self.cliente = cliente
        self.servicio = servicio
        self.duracion = duracion
        self.estado = "Pendiente"

    def confirmar(self):
        if self.estado == "Cancelada":
            raise ReservaError("No se puede confirmar una reserva que ha sido cancelada.")
        self.estado = "Confirmada"

    def cancelar(self):
        self.estado = "Cancelada"

    def procesar(self):
        try:
            if not self.cliente or not self.servicio:
                raise ValueError("Datos incompletos.")
            self.confirmar()
        except ValueError as e:
            # Encadenamiento de excepciones
            raise ReservaError(f"Error procesando la reserva ID {self.id_entidad}") from e

    def calcular_total(self, impuesto=0.0, descuento=0.0):
        # Utiliza el método sobrecargado del servicio multiplicándolo por la duración
        costo_servicio = self.servicio.calcular_costo(impuesto, descuento)
        return costo_servicio * self.duracion

    def obtener_informacion(self):
        return (f"Reserva [{self.estado}] - "
                f"Cliente: {self.cliente.nombre} - "
                f"Servicio: {self.servicio.nombre} - "
                f"Duración: {self.duracion}h - "
                f"Total a pagar: ${self.calcular_total():.2f}")