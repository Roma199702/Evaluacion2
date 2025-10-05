from datetime import datetime
from RegistroActividades.Actividad import Actividad
from RegistroActividades.Errores import ErrorNegocio

class Carrera(Actividad):
    """Modelo extendido para carreras, con control de distancia y cálculo de ritmo."""

    def __init__(self, id_actividad: str, nombre: str, duracion_min: int, distancia_km: float):
        super().__init__(id_actividad, nombre, duracion_min)
        if distancia_km <= 0:
            raise ValueError("La distancia debe ser mayor que 0.")
        self.__distancia_km = float(distancia_km)
        self.__eventos_registro = []

        self.__registrar_evento_registro(self.__distancia_km, self.duracion_min)

    # --- propiedades ---
    @property
    def distancia_km(self):
        return self.__distancia_km

    @property
    def eventos_registro(self):
        return list(self.__eventos_registro)

    # --- operaciones ---
    def registrar_distancia(self, nueva_distancia: float):
        if nueva_distancia <= 0:
            raise ValueError("La distancia registrada debe ser mayor que 0.")
        self.__distancia_km = float(nueva_distancia)
        self.__registrar_evento_registro(nueva_distancia, self.duracion_min)

    def calcular_ritmo(self):
        if self.__distancia_km <= 0:
            raise ErrorNegocio("No se puede calcular ritmo sin distancia válida.")
        ritmo = self.duracion_min / self.__distancia_km
        return round(ritmo, 2)

    def actualizar_duracion(self, nueva_duracion: int):
        """Permite actualizar duración manteniendo registro en historial."""
        super().actualizar_duracion(nueva_duracion)
        # registrar evento también en el registro de carrera
        self.__registrar_evento_registro(self.__distancia_km, nueva_duracion)

    # --- método auxiliar ---
    def __registrar_evento_registro(self, distancia, duracion):
        fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.__eventos_registro.append({
            "fecha": fecha,
            "distancia_km": distancia,
            "duracion_min": duracion
        })

    def __str__(self):
        try:
            ritmo = self.calcular_ritmo()
            return f"Carrera '{self.nombre}' - {self.distancia_km} km en {self.duracion_min} min ({ritmo} min/km)"
        except Exception:
            return f"Carrera '{self.nombre}' - {self.distancia_km} km, duración {self.duracion_min} min"