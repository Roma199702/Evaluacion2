from datetime import datetime
from ParqueEstacionamiento.Vehiculo import Vehiculo
from ParqueEstacionamiento.Errores import ErrorNegocio


def _now():
    return datetime.now().strftime('%Y-%m-%d %H:%M:%S')

class Auto (Vehiculo):
    """
    Auto extiende Vehiculo:
    - asientos_totales >= 1
    - ocupantes_actuales entre 0 y asientos_totales (no editable directamente)
    - sistema_retencion_infantil: 'si'|'no' (opcional)
    - eventos_ocupacion: regista fecha, usuario, ocupantes_antes, ocupantes_despues, accion, cantidad
    """

    def __init__(self, id_vehiculo: str, patente: str, peso_kg: float, asientos_totales: int = 4,
                 sistema_retencion_infantil: str = 'si', patente_regex: str = None, estado: str = 'habilitado'):
        super().__init__(id_vehiculo, patente, peso_kg, patente_regex=patente_regex, estado=estado)
        if asientos_totales < 1:
            raise ValueError('asientos_totales debe ser >= 1')
        if sistema_retencion_infantil not in ('si', 'no'):
            raise ValueError("sistema_retencion_infantil debe ser 'si' o 'no'")

        self.__asientos_totales = int(asientos_totales)
        self.__ocupantes_actuales = 0
        self.__sistema_retencion_infantil = sistema_retencion_infantil
        self.__eventos_ocupacion = []

        # registrar estado inicial en eventos_ocupacion
        self.__registrar_evento_ocupacion('inicial', 'sistema', 0, 0, 0)

    # --- propiedades ---
    @property
    def asientos_totales(self):
        return self.__asientos_totales

    @property
    def ocupantes_actuales(self):
        return self.__ocupantes_actuales

    @property
    def sistema_retencion_infantil(self):
        return self.__sistema_retencion_infantil

    @property
    def eventos_ocupacion(self):
        return list(self.__eventos_ocupacion)

    # --- operaciones de ocupación ---
    def subir_personas(self, n: int, usuario: str = 'sistema', hay_menor: bool = False):
        """
        Sube n personas (n>=1) si hay espacio y vehículo habilitado.
        Si sistema_retencion_infantil == 'no' y hay_menor True, registra advertencia.
        """
        if n < 1:
            raise ValueError('n debe ser >= 1')
        if self.estado == 'inhabilitado':
            raise ErrorNegocio('No se puede subir personas: vehículo inhabilitado')
        if self.__ocupantes_actuales + n > self.__asientos_totales:
            raise ErrorNegocio('No hay asientos suficientes para subir esas personas')

        antes = self.__ocupantes_actuales
        self.__ocupantes_actuales += n
        despues = self.__ocupantes_actuales
        self.__registrar_evento_ocupacion('subir', usuario, antes, despues, n)

        # política opcional: registrar advertencia si no hay sistema de retención y hay menor detectado
        if self.__sistema_retencion_infantil == 'no' and hay_menor:
            self._Vehiculo__registrar_evento('advertencia_retencion_infantil', usuario,
                                             'sistema_retencion_infantil=no; se subió menor; revisar políticas')

    def bajar_personas(self, n: int, usuario: str = 'sistema'):
        if n < 1:
            raise ValueError('n debe ser >= 1')
        if self.estado == 'inhabilitado':
            raise ErrorNegocio('No se puede bajar personas: vehículo inhabilitado')
        if self.__ocupantes_actuales - n < 0:
            raise ErrorNegocio('No se puede quedar con ocupantes negativos')

        antes = self.__ocupantes_actuales
        self.__ocupantes_actuales -= n
        despues = self.__ocupantes_actuales
        self.__registrar_evento_ocupacion('bajar', usuario, antes, despues, n)

    def reconfigurar_asientos(self, nuevo_total: int, motivo: str, usuario: str = 'sistema'):
        if nuevo_total < 1:
            raise ValueError('nuevo_total debe ser >= 1')
        if nuevo_total < self.__ocupantes_actuales:
            raise ErrorNegocio('No se puede reconfigurar asientos por debajo de ocupantes actuales')
        previo = self.__asientos_totales
        self.__asientos_totales = int(nuevo_total)
        # registrar en historial del vehículo (operación heredada no expuesta directamente): usar método protegido
        self._Vehiculo__registrar_evento('reconfigurar_asientos', usuario, f'{previo} -> {self.__asientos_totales}. motivo: {motivo}')

    def vaciar_auto(self, motivo: str, usuario: str = 'sistema'):
        antes = self.__ocupantes_actuales
        if antes == 0:
            # registrar intento de vaciado sin cambios
            self.__registrar_evento_ocupacion('vaciar_intento', usuario, antes, antes, 0)
            return
        self.__ocupantes_actuales = 0
        self.__registrar_evento_ocupacion('vaciar', usuario, antes, 0, antes)
        self._Vehiculo__registrar_evento('vaciar_auto', usuario, f'ocupantes {antes} -> 0. motivo: {motivo}')

    def consultar_ocupacion(self):
        libres = self.__asientos_totales - self.__ocupantes_actuales
        tasa = (self.__ocupantes_actuales / self.__asientos_totales) * 100 if self.__asientos_totales > 0 else 0
        return {
            'ocupantes_actuales': self.__ocupantes_actuales,
            'asientos_libres': libres,
            'tasa_ocupacion_pct': round(tasa, 2)
        }

    # --- auxiliares ---
    def __registrar_evento_ocupacion(self, accion: str, usuario: str, ocupantes_antes: int, ocupantes_despues: int, cantidad: int):
        evento = {
            'fecha': _now(),
            'usuario': usuario,
            'accion': accion,
            'ocupantes_antes': ocupantes_antes,
            'ocupantes_despues': ocupantes_despues,
            'cantidad': cantidad
        }
        self.__eventos_ocupacion.append(evento) 