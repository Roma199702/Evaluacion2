from datetime import datetime
from ClubLectura.Publicacion import Publicacion
from ClubLectura.Errores import ErrorNegocio


class Libro(Publicacion):
    """Modelo extendido: Libro con control de páginas y progreso de lectura."""

    def __init__(self, id_publicacion: str, titulo: str, anio: int, paginas_totales: int):
        super().__init__(id_publicacion, titulo, anio)
        if paginas_totales <= 0:
            raise ValueError("El número de páginas debe ser mayor que 0.")
        self.__paginas_totales = int(paginas_totales)
        self.__paginas_leidas = 0
        self.__eventos_lectura = []

    # --- propiedades ---
    @property
    def paginas_totales(self):
        return self.__paginas_totales

    @property
    def paginas_leidas(self):
        return self.__paginas_leidas

    @property
    def eventos_lectura(self):
        return list(self.__eventos_lectura)

    # --- operaciones ---
    def leer(self, paginas: int):
        if paginas <= 0:
            raise ValueError("Las páginas leídas deben ser mayores que 0.")
        if self.__paginas_leidas + paginas > self.__paginas_totales:
            raise ErrorNegocio("No se pueden leer más páginas que las totales.")

        antes = self.__paginas_leidas
        self.__paginas_leidas += paginas
        self.__registrar_evento_lectura(paginas, self.__paginas_leidas)

    def consultar_progreso(self):
        progreso = (self.__paginas_leidas / self.__paginas_totales) * 100
        return round(progreso, 2)

    # --- método auxiliar ---
    def __registrar_evento_lectura(self, paginas, acumulado):
        fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.__eventos_lectura.append({
            "fecha": fecha,
            "paginas_leidas": paginas,
            "acumulado": acumulado
        })

    def __str__(self):
        progreso = self.consultar_progreso()
        return f"Libro '{self.titulo}' ({self.anio}) - {self.__paginas_leidas}/{self.__paginas_totales} páginas ({progreso}%)"