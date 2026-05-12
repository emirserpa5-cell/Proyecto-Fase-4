from abc import ABC, abstractmethod
import uuid

class EntidadGeneral(ABC):
    def __init__(self):
        # Asigna un identificador único a cualquier entidad del sistema
        self.id_entidad = str(uuid.uuid4())[:8]

    @abstractmethod
    def obtener_informacion(self):
        """Método que deben implementar todas las clases hijas"""
        pass