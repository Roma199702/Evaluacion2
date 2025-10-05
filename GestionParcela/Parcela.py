from datetime import datetime
from GestionParcela.Errores import ErrorNegocio

class Parcela:
    "Representa una parcela agrícola."

    def __init__(self, id_parcela: str, superficie_ha: float, cultivo_actual: str, estado: str = 'activa'):
        if superficie_ha <= 0:
            raise ValueError('superficie_ha debe ser > 0')
        if not cultivo_actual.strip():
            raise ValueError('cultivo_actual no puede estar vacío')
        if estado not in ('activa', 'inactiva'):
            raise ValueError("estado debe ser 'activa' o 'inactiva'")

        self.__id_parcela = id_parcela
        self.__superficie_ha = round(float(superficie_ha), 2)
        self.__cultivo_actual = cultivo_actual.strip()
        self.__estado = estado
        self.__historial_eventos = []

        self.__registrar_evento('creación', f'Parcela creada con {self.__superficie_ha} ha, cultivo={self.__cultivo_actual}')

    # --- propiedades ---
    @property
    def id_parcela(self):
        return self.__id_parcela

    @property
    def superficie_ha(self):
        return self.__superficie_ha

    @property
    def cultivo_actual(self):
        return self.__cultivo_actual

    @property
    def estado(self):
        return self.__estado

    @property
    def historial_eventos(self):
        return list(self.__historial_eventos)

    # --- métodos ---
    def actualizar_cultivo(self, nuevo_cultivo: str):
        if self.__estado == 'inactiva':
            raise ErrorNegocio('No se puede actualizar el cultivo: parcela inactiva')
        if not nuevo_cultivo.strip():
            raise ValueError('nuevo_cultivo no puede estar vacío')
        anterior = self.__cultivo_actual
        self.__cultivo_actual = nuevo_cultivo.strip()
        self.__registrar_evento('actualizar_cultivo', f'{anterior} -> {self.__cultivo_actual}')

    def activar(self, motivo: str):
        if self.__estado == 'activa':
            return
        self.__estado = 'activa'
        self.__registrar_evento('activar', motivo)

    def desactivar(self, motivo: str):
        if self.__estado == 'inactiva':
            return
        self.__estado = 'inactiva'
        self.__registrar_evento('desactivar', motivo)

    def rectificar_superficie(self, nueva_superficie: float, motivo: str):
        if nueva_superficie <= 0:
            raise ValueError('nueva_superficie debe ser > 0')
        anterior = self.__superficie_ha
        self.__superficie_ha = round(float(nueva_superficie), 2)
        self.__registrar_evento('rectificar_superficie', f'{anterior} -> {self.__superficie_ha}. Motivo: {motivo}')

    def __registrar_evento(self, tipo, detalle):
        fecha = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        self.__historial_eventos.append({
            'fecha': fecha,
            'tipo': tipo,
            'detalle': detalle
        })

    def __str__(self):
        return f'Parcela {self.__id_parcela} ({self.__superficie_ha} ha, cultivo={self.__cultivo_actual}, estado={self.__estado})'
    