from datetime import datetime
import re
from ParqueEstacionamiento.Errores import ErrorNegocio


def _now():
    return datetime.now().strftime('%Y-%m-%d %H:%M:%S')


class Vehiculo:
    """
    Modelo Vehículo:
    - patente: no modificable tras creación (valida por regex configurable).
    - peso_kg: > 0, sólo mediante actualizar_peso.
    - estado: 'habilitado' | 'inhabilitado' (por defecto 'habilitado').
    - historial_eventos: lista de dicts con fecha, usuario, tipo_evento, detalle (previo->nuevo).
    """

    # regex por defecto: letras mayúsculas y dígitos, 4-7 caracteres (acepta 'ABCD12')
    PATENTE_REGEX_DEF = r'^[A-Z0-9]{4,7}$'

    def __init__(self, id_vehiculo: str, patente: str, peso_kg: float, patente_regex: str = None, estado: str = 'habilitado'):
        if not patente or not patente.strip():
            raise ValueError('patente no puede estar vacía')
        regex = patente_regex or Vehiculo.PATENTE_REGEX_DEF
        if not re.match(regex, patente.strip().upper()):
            raise ValueError(f'patente inválida según el patrón {regex}')
        if peso_kg <= 0:
            raise ValueError('peso_kg debe ser > 0')
        if estado not in ('habilitado', 'inhabilitado'):
            raise ValueError("estado debe ser 'habilitado' o 'inhabilitado'")

        self.__id_vehiculo = id_vehiculo
        self.__patente = patente.strip().upper()
        self.__peso_kg = float(peso_kg)
        self.__estado = estado
        self.__historial_eventos = []
        self.__ultimo_pesaje = _now()
        self.__conteo_cambios_estado = 0

        # registrar creación (usuario opcional en operaciones; aquí 'sistema')
        self.__registrar_evento('creación', 'sistema', f'patente={self.__patente}, peso_kg={self.__peso_kg}, estado={self.__estado}')

    # --- propiedades de sólo lectura / protegidas ---
    @property
    def id_vehiculo(self):
        return self.__id_vehiculo

    @property
    def patente(self):
        return self.__patente

    @property
    def peso_kg(self):
        return self.__peso_kg

    @property
    def estado(self):
        return self.__estado

    @property
    def historial_eventos(self):
        return list(self.__historial_eventos)

    @property
    def fecha_ultimo_pesaje(self):
        return self.__ultimo_pesaje

    @property
    def conteo_cambios_estado(self):
        return self.__conteo_cambios_estado

    # --- operaciones ---
    def actualizar_peso(self, nuevo_peso_kg: float, usuario: str = 'sistema'):
        if self.__estado == 'inhabilitado':
            raise ErrorNegocio('No se puede actualizar peso: vehículo inhabilitado')
        if nuevo_peso_kg <= 0:
            raise ValueError('nuevo_peso_kg debe ser > 0')
        previo = self.__peso_kg
        self.__peso_kg = float(nuevo_peso_kg)
        self.__ultimo_pesaje = _now()
        self.__registrar_evento('actualizar_peso', usuario, f'{previo} -> {self.__peso_kg}')
        return True

    def inhabilitar(self, motivo: str, usuario: str = 'sistema'):
        if self.__estado == 'inhabilitado':
            self.__registrar_evento('inhabilitar_intento', usuario, f'ya inhabilitado. motivo: {motivo}')
            return
        previo = self.__estado
        self.__estado = 'inhabilitado'
        self.__conteo_cambios_estado += 1
        self.__registrar_evento('inhabilitar', usuario, f'{previo} -> {self.__estado}. motivo: {motivo}')

    def habilitar(self, motivo: str, usuario: str = 'sistema'):
        if self.__estado == 'habilitado':
            self.__registrar_evento('habilitar_intento', usuario, f'ya habilitado. motivo: {motivo}')
            return
        previo = self.__estado
        self.__estado = 'habilitado'
        self.__conteo_cambios_estado += 1
        self.__registrar_evento('habilitar', usuario, f'{previo} -> {self.__estado}. motivo: {motivo}')

    def consultar_ficha(self):
        """
        Devuelve un dict con datos actuales y últimas marcas de auditoría.
        No expone directamente atributos privados editables.
        """
        ultima = self.__historial_eventos[-1] if self.__historial_eventos else None
        return {
            'id_vehiculo': self.__id_vehiculo,
            'patente': self.__patente,
            'peso_kg': self.__peso_kg,
            'estado': self.__estado,
            'fecha_ultimo_pesaje': self.__ultimo_pesaje,
            'conteo_cambios_estado': self.__conteo_cambios_estado,
            'ultima_auditoria': ultima
        }

    # --- auxiliares ---
    def __registrar_evento(self, tipo_evento: str, usuario: str, detalle: str):
        evento = {
            'fecha': _now(),
            'usuario': usuario,
            'tipo_evento': tipo_evento,
            'detalle': detalle
        }
        self.__historial_eventos.append(evento)