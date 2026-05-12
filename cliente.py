import re
from excepciones import ClienteInvalido
from entidad import EntidadGeneral

class Cliente(EntidadGeneral):
    def __init__(self, nombre, correo):
        super().__init__()
        # Al asignar aquí, se llaman automáticamente los setters con sus validaciones
        self.nombre = nombre
        self.correo = correo

    @property
    def nombre(self):
        return self.__nombre

    @nombre.setter
    def nombre(self, valor):
        if not valor or len(valor.strip()) < 3:
            raise ClienteInvalido("El nombre debe tener al menos 3 caracteres.")
        self.__nombre = valor.strip()

    @property
    def correo(self):
        return self.__correo

    @correo.setter
    def correo(self, valor):
        patron_correo = r'^[\w\.-]+@[\w\.-]+\.\w+$'
        if not valor or not re.match(patron_correo, valor):
            raise ClienteInvalido(f"El correo '{valor}' no tiene un formato válido.")
        self.__correo = valor

    def obtener_informacion(self):
        return f"Cliente: {self.nombre} - Correo: {self.correo} (ID: {self.id_entidad})"
        
    def obtener_datos(self):
        return self.obtener_informacion()