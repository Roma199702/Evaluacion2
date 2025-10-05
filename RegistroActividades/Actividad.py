from datetime import datetime
from RegistroActividades.Errores import ErrorNegocio

class Actividad:
    """Modelo base para registrar actividades físicas."""

    def __init__(self, id_actividad: str, nombre: str, duracion_min: int):
        if not nombre.strip():
            raise ValueError("El nombre de la actividad no puede estar vacío.")
        if duracion_min < 1:
            raise ValueError("La duración mínima aceptada es 1 minuto.")

        self.__id_actividad = id_actividad
        self.__nombre = nombre.strip()
        self.__duracion_min = int(duracion_min)
        self.__historial_eventos = []

        self.__registrar_evento("creación", f"Actividad '{self.__nombre}' creada con duración {self.__duracion_min} min.")

    # --- propiedades ---
    @property
    def id_actividad(self):
        return self.__id_actividad

    @property
    def nombre(self):
        return self.__nombre

    @property
    def duracion_min(self):
        return self.__duracion_min

    @property
    def historial_eventos(self):
        return list(self.__historial_eventos)

    # --- operaciones ---
    def actualizar_nombre(self, nuevo_nombre: str):
        if not nuevo_nombre.strip():
            raise ValueError("El nuevo nombre no puede estar vacío.")
        anterior = self.__nombre
        self.__nombre = nuevo_nombre.strip()
        self.__registrar_evento("actualizar_nombre", f"{anterior} -> {self.__nombre}")

    def actualizar_duracion(self, nueva_duracion: int):
        if nueva_duracion < 1:
            raise ErrorNegocio("La duración mínima aceptada es 1 minuto.")
        anterior = self.__duracion_min
        self.__duracion_min = int(nueva_duracion)
        self.__registrar_evento("actualizar_duracion", f"{anterior} -> {self.__duracion_min} min")

    # --- método auxiliar ---
    def __registrar_evento(self, campo: str, detalle: str):
        fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.__historial_eventos.append({
            "fecha": fecha,
            "campo": campo,
            "detalle": detalle
        })

    def __str__(self):
        return f"Actividad '{self.__nombre}' ({self.__duracion_min} min)"