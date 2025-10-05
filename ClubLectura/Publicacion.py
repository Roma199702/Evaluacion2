from datetime import datetime
from ClubLectura.Errores import ErrorNegocio

class Publicacion:
    """Modelo base: Publicación con título y año."""

    def __init__(self, id_publicacion: str, titulo: str, anio: int):
        if not titulo.strip():
            raise ValueError("El título no puede estar vacío.")
        if anio < 1450:
            raise ValueError("El año debe ser mayor o igual a 1450.")

        self.__id_publicacion = id_publicacion
        self.__titulo = titulo.strip()
        self.__anio = int(anio)
        self.__historial_eventos = []

        self.__registrar_evento("creación", f"Publicación creada: '{self.__titulo}' ({self.__anio})")

    # --- propiedades ---
    @property
    def id_publicacion(self):
        return self.__id_publicacion

    @property
    def titulo(self):
        return self.__titulo

    @property
    def anio(self):
        return self.__anio

    @property
    def historial_eventos(self):
        return list(self.__historial_eventos)

    # --- operaciones ---
    def actualizar_titulo(self, nuevo_titulo: str):
        if not nuevo_titulo.strip():
            raise ValueError("El nuevo título no puede estar vacío.")
        anterior = self.__titulo
        self.__titulo = nuevo_titulo.strip()
        self.__registrar_evento("actualizar_titulo", f"{anterior} -> {self.__titulo}")

    def actualizar_anio(self, nuevo_anio: int):
        if nuevo_anio < 1450:
            raise ErrorNegocio("El año debe ser mayor o igual a 1450.")
        anterior = self.__anio
        self.__anio = int(nuevo_anio)
        self.__registrar_evento("actualizar_anio", f"{anterior} -> {self.__anio}")

    # --- método auxiliar ---
    def __registrar_evento(self, campo: str, detalle: str):
        fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.__historial_eventos.append({
            "fecha": fecha,
            "campo": campo,
            "detalle": detalle
        })

    def __str__(self):
        return f"Publicación '{self.__titulo}' ({self.__anio})"