from abc import abstractmethod
from entidad import EntidadGeneral

class Servicio(EntidadGeneral):
    def __init__(self, nombre, costo):
        super().__init__()
        self.validar_parametros(nombre, costo)
        self.nombre = nombre
        self.costo = costo

    def validar_parametros(self, nombre, costo):
        if not nombre:
            raise ValueError("El nombre del servicio no puede estar vacío.")
        if costo <= 0:
            raise ValueError("El costo base debe ser mayor a 0.")

    @abstractmethod
    def calcular_costo(self, impuesto=0.0, descuento=0.0):
        """Simulación de método sobrecargado mediante parámetros opcionales."""
        pass

    @abstractmethod
    def describir_servicio(self):
        pass

class Sala(Servicio):
    def calcular_costo(self, impuesto=0.0, descuento=0.0):
        costo_base = self.costo * 1.1
        return costo_base + (costo_base * impuesto) - (costo_base * descuento)

    def describir_servicio(self):
        return f"Reserva de Sala '{self.nombre}' (Costo base: ${self.costo})"
        
    def obtener_informacion(self):
        return self.describir_servicio()

class Equipo(Servicio):
    def calcular_costo(self, impuesto=0.0, descuento=0.0):
        costo_base = self.costo * 1.2
        return costo_base + (costo_base * impuesto) - (costo_base * descuento)

    def describir_servicio(self):
        return f"Alquiler de Equipo '{self.nombre}' (Costo base: ${self.costo})"

    def obtener_informacion(self):
        return self.describir_servicio()

class Asesoria(Servicio):
    def calcular_costo(self, impuesto=0.0, descuento=0.0):
        costo_base = self.costo * 1.5
        return costo_base + (costo_base * impuesto) - (costo_base * descuento)

    def describir_servicio(self):
        return f"Asesoría Especializada '{self.nombre}' (Costo base: ${self.costo})"

    def obtener_informacion(self):
        return self.describir_servicio()