from math import pi
from datetime import datetime
from CatalogoPlanetas.CuerpoCeleste import CuerpoCeleste
from CatalogoPlanetas.Errores import ErrorNegocio


class Planeta(CuerpoCeleste):
    """Extiende CuerpoCeleste con radio y distancia al sol."""

    def __init__(self, id_celeste: str, nombre: str, masa_kg: float, radio_km: float, distancia_sol_km: float):
        super().__init__(id_celeste, nombre, masa_kg)
        if radio_km <= 0:
            raise ValueError("El radio debe ser mayor que 0.")
        if distancia_sol_km <= 0:
            raise ValueError("La distancia al sol debe ser mayor que 0.")
        self.__radio_km = float(radio_km)
        self.__distancia_sol_km = float(distancia_sol_km)
        self.__historial_local = []
        self.__registrar_evento_local("creación_planeta", f"radio={self.__radio_km} km, distancia_sol={self.__distancia_sol_km} km")

    # --- propiedades ---
    @property
    def radio_km(self):
        return self.__radio_km

    @property
    def distancia_sol_km(self):
        return self.__distancia_sol_km

    @property
    def historial_local(self):
        return list(self.__historial_local)

    # --- operaciones ---
    def actualizar_radio(self, nuevo_radio: float):
        if nuevo_radio <= 0:
            raise ErrorNegocio("El nuevo radio debe ser mayor que 0.")
        anterior = self.__radio_km
        self.__radio_km = float(nuevo_radio)
        self.__registrar_evento_local("actualizar_radio", f"{anterior} -> {self.__radio_km}")

    def actualizar_distancia_sol(self, nueva_distancia: float):
        if nueva_distancia <= 0:
            raise ErrorNegocio("La nueva distancia al sol debe ser mayor que 0.")
        anterior = self.__distancia_sol_km
        self.__distancia_sol_km = float(nueva_distancia)
        self.__registrar_evento_local("actualizar_distancia_sol", f"{anterior} -> {self.__distancia_sol_km}")

    def calcular_densidad(self):
        volumen = (4 / 3) * pi * (self.__radio_km ** 3)
        densidad = self.masa_kg / volumen
        return round(densidad, 6)

    def comparar_distancia(self, otro_planeta):
        if not isinstance(otro_planeta, Planeta):
            raise ErrorNegocio("Solo se puede comparar distancia con otro Planeta.")
        if self.__distancia_sol_km < otro_planeta.distancia_sol_km:
            return f"{self.nombre} está más cerca del sol que {otro_planeta.nombre}."
        elif self.__distancia_sol_km > otro_planeta.distancia_sol_km:
            return f"{otro_planeta.nombre} está más cerca del sol que {self.nombre}."
        else:
            return f"{self.nombre} y {otro_planeta.nombre} están a la misma distancia del sol."

    # --- auxiliar ---
    def __registrar_evento_local(self, campo: str, detalle: str):
        fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.__historial_local.append({
            "fecha": fecha,
            "campo": campo,
            "detalle": detalle
        })

    def __str__(self):
        return f"Planeta '{self.nombre}' (masa={self.masa_kg} kg, radio={self.__radio_km} km, distancia_sol={self.__distancia_sol_km} km)"