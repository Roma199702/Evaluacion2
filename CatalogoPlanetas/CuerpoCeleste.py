from datetime import datetime
from CatalogoPlanetas.Errores import ErrorNegocio


class CuerpoCeleste:
    """Clase base para representar cuerpos celestes."""

    def __init__(self, id_celeste: str, nombre: str, masa_kg: float):
        if not nombre.strip():
            raise ValueError("El nombre no puede estar vacío.")
        if masa_kg <= 0:
            raise ValueError("La masa debe ser mayor que 0.")

        self.__id_celeste = id_celeste
        self.__nombre = nombre.strip()
        self.__masa_kg = float(masa_kg)
        self.__historial_eventos = []
        self.__ultima_actualizacion_masa = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.__modificaciones = 0

        self.__registrar_evento("creación", f"nombre={self.__nombre}, masa={self.__masa_kg} kg")

    # --- propiedades ---
    @property
    def id_celeste(self):
        return self.__id_celeste

    @property
    def nombre(self):
        return self.__nombre

    @property
    def masa_kg(self):
        return self.__masa_kg

    @property
    def historial_eventos(self):
        return list(self.__historial_eventos)

    @property
    def ultima_actualizacion_masa(self):
        return self.__ultima_actualizacion_masa

    @property
    def modificaciones(self):
        return self.__modificaciones

    # --- operaciones ---
    def actualizar_nombre(self, nuevo_nombre: str):
        if not nuevo_nombre.strip():
            raise ValueError("El nuevo nombre no puede estar vacío.")
        anterior = self.__nombre
        self.__nombre = nuevo_nombre.strip()
        self.__modificaciones += 1
        self.__registrar_evento("actualizar_nombre", f"{anterior} -> {self.__nombre}")

    def actualizar_masa(self, nueva_masa: float):
        if nueva_masa <= 0:
            raise ErrorNegocio("La masa debe ser mayor que 0.")
        anterior = self.__masa_kg
        self.__masa_kg = float(nueva_masa)
        self.__ultima_actualizacion_masa = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.__modificaciones += 1
        self.__registrar_evento("actualizar_masa", f"{anterior} -> {self.__masa_kg}")

    def consultar_ficha(self):
        ultima = self.__historial_eventos[-1] if self.__historial_eventos else None
        return {
            "id_celeste": self.__id_celeste,
            "nombre": self.__nombre,
            "masa_kg": self.__masa_kg,
            "ultima_actualizacion_masa": self.__ultima_actualizacion_masa,
            "modificaciones": self.__modificaciones,
            "ultima_auditoria": ultima
        }

    # --- auxiliar ---
    def __registrar_evento(self, campo: str, detalle: str):
        fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.__historial_eventos.append({
            "fecha": fecha,
            "campo": campo,
            "detalle": detalle
        })

    def __str__(self):
        return f"CuerpoCeleste '{self.__nombre}' (masa: {self.__masa_kg} kg)"
    