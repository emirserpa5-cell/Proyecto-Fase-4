from cliente import Cliente
from servicio import Sala, Equipo, Asesoria
from reserva import Reserva
from excepciones import ErrorSistema, ClienteInvalido, ReservaError
import logging

# Configuración estricta de logs
logging.basicConfig(
    filename="errores.log",
    level=logging.ERROR,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

class SistemaCentral:
    def __init__(self):
        # Uso de listas internas en lugar de bases de datos
        self.clientes = []
        self.servicios = []
        self.reservas = []

    def registrar_cliente(self, nombre, correo):
        try:
            cliente = Cliente(nombre, correo)
        except ClienteInvalido as e:
            logging.error(f"Fallo registro cliente '{nombre}': {e}")
            print(f"❌ Error al registrar cliente: {e}")
        else:
            self.clientes.append(cliente)
            print(f"✅ Cliente '{nombre}' registrado exitosamente.")
        finally:
            print("-> Proceso de registro de cliente concluido.\n")

    def registrar_servicio(self, tipo_servicio, nombre, costo):
        try:
            if tipo_servicio == "Sala":
                servicio = Sala(nombre, costo)
            elif tipo_servicio == "Equipo":
                servicio = Equipo(nombre, costo)
            elif tipo_servicio == "Asesoria":
                servicio = Asesoria(nombre, costo)
            else:
                raise ValueError(f"Tipo de servicio '{tipo_servicio}' desconocido.")
        except ValueError as e:
            logging.error(f"Datos inválidos en servicio '{nombre}': {e}")
            print(f"❌ Error al crear servicio: {e}")
        except Exception as e:
            error_msg = f"Error crítico al crear servicio '{nombre}'"
            logging.error(error_msg, exc_info=True)
            raise ErrorSistema(error_msg) from e
        else:
            self.servicios.append(servicio)
            print(f"✅ Servicio '{nombre}' ({tipo_servicio}) registrado exitosamente.")
        finally:
            print("-> Proceso de registro de servicio concluido.\n")

    def crear_reserva(self, cliente, servicio, duracion):
        try:
            reserva = Reserva(cliente, servicio, duracion)
            reserva.procesar()
        except ReservaError as e:
            logging.error(f"Error de reserva: {e}")
            print(f"❌ Error en la reserva: {e}")
        else:
            self.reservas.append(reserva)
            print(f"✅ Reserva generada y confirmada: {reserva.obtener_informacion()}")
        finally:
            print("-> Proceso de creación de reserva concluido.\n")

def main():
    print("=== SOFTWARE FJ: SISTEMA DE GESTIÓN DE RESERVAS ===\n")
    sistema = SistemaCentral()

    # Operación 1: Registro válido de Cliente
    print("1. Intentando registrar un cliente válido...")
    sistema.registrar_cliente("Carlos Pérez", "carlos@mail.com")

    # Operación 2: Registro inválido (Correo incorrecto)
    print("2. Intentando registrar cliente con correo inválido...")
    sistema.registrar_cliente("Ana Gómez", "correo-falso")

    # Operación 3: Registro inválido (Nombre demasiado corto)
    print("3. Intentando registrar cliente con nombre inválido...")
    sistema.registrar_cliente("Lu", "lu@mail.com")

    # Operación 4: Registro válido de Servicio (Sala)
    print("4. Intentando registrar servicio de Sala...")
    sistema.registrar_servicio("Sala", "Sala de Conferencias A", 100)

    # Operación 5: Registro inválido de Servicio (Costo negativo)
    print("5. Intentando registrar servicio con costo inválido...")
    sistema.registrar_servicio("Equipo", "Proyector HD", -50)

    # Operación 6: Registro válido de Servicio (Asesoría)
    print("6. Intentando registrar servicio de Asesoría...")
    sistema.registrar_servicio("Asesoria", "Consultoría Arquitectura de Software", 200)

    # Operación 7: Reserva exitosa
    print("7. Intentando crear una reserva exitosa...")
    if sistema.clientes and sistema.servicios:
        sistema.crear_reserva(sistema.clientes[0], sistema.servicios[0], 4)

    # Operación 8: Reserva fallida (Duración incorrecta)
    print("8. Intentando crear reserva con duración inválida...")
    if sistema.clientes and sistema.servicios:
        sistema.crear_reserva(sistema.clientes[0], sistema.servicios[0], 0)

    # Operación 9: Cancelación de reserva
    print("9. Cancelando una reserva existente...")
    if sistema.reservas:
        reserva_activa = sistema.reservas[0]
        reserva_activa.cancelar()
        print(f"✅ Reserva cambiada a estado: {reserva_activa.estado}")
        print(f"-> {reserva_activa.obtener_informacion()}\n")

    # Operación 10: Prueba de métodos sobrecargados (cálculo de costos variantes)
    print("10. Simulando sobrecarga: Cálculo de costos con diferentes parámetros...")
    if len(sistema.servicios) > 1:
        servicio_prueba = sistema.servicios[1] # Asesoría
        print(f"Servicio: {servicio_prueba.nombre}")
        print(f" - Costo Estándar: ${servicio_prueba.calcular_costo():.2f}")
        print(f" - Costo con 19% IVA: ${servicio_prueba.calcular_costo(impuesto=0.19):.2f}")
        print(f" - Costo con 15% Descuento: ${servicio_prueba.calcular_costo(descuento=0.15):.2f}\n")

    print("=== RESUMEN FINAL DEL SISTEMA (LISTAS INTERNAS) ===")
    print(f"Total Clientes Registrados: {len(sistema.clientes)}")
    print(f"Total Servicios Registrados: {len(sistema.servicios)}")
    print(f"Total Reservas Gestionadas: {len(sistema.reservas)}")

if __name__ == "__main__":
    main()