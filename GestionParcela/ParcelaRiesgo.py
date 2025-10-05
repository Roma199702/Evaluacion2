from datetime import datetime
from GestionParcela.Parcela import Parcela
from GestionParcela.Errores import ErrorNegocio

class ParcelaRiego(Parcela):
    "Extiende Parcela incorporando gestión de riego automatizado."

    def __init__(self, id_parcela, superficie_ha, cultivo_actual, tasa_riego_l_ha=1000, umbral_min_litros=0, estado='activa'):
        super().__init__(id_parcela, superficie_ha, cultivo_actual, estado)
        if tasa_riego_l_ha <= 0:
            raise ValueError('tasa_riego_l_ha debe ser > 0')
        if umbral_min_litros < 0:
            raise ValueError('umbral_min_litros debe ser >= 0')

        self.__litros_disponibles = 0.0
        self.__tasa_riego_l_ha = float(tasa_riego_l_ha)
        self.__umbral_min_litros = float(umbral_min_litros)
        self.__estado_riego = 'habilitado' if self.estado == 'activa' else 'inhabilitado'
        self.__eventos_riego = []

    # --- propiedades ---
    @property
    def litros_disponibles(self):
        return self.__litros_disponibles

    @property
    def estado_riego(self):
        return self.__estado_riego

    @property
    def eventos_riego(self):
        return list(self.__eventos_riego)

    # --- operaciones ---
    def cargar_agua(self, litros):
        if litros <= 0:
            raise ValueError('litros debe ser > 0')
        antes = self.__litros_disponibles
        self.__litros_disponibles += litros
        self._Parcela__registrar_evento('cargar_agua', f'{litros} L añadidos. Saldo: {antes} -> {self.__litros_disponibles}')

    def regar_automatico(self, modo):
        if modo not in ('estricto', 'parcial'):
            raise ValueError('modo inválido')
        if self.estado == 'inactiva':
            raise ErrorNegocio('Parcela inactiva')
        if self.__estado_riego == 'inhabilitado':
            raise ErrorNegocio('Riego inhabilitado')

        demanda = self.superficie_ha * self.__tasa_riego_l_ha
        antes = self.__litros_disponibles

        if modo == 'estricto':
            if antes - demanda < self.__umbral_min_litros:
                raise ErrorNegocio('No hay agua suficiente para modo estricto')
            aplicados = demanda
        else:  # parcial
            aplicados = max(0, min(demanda, antes - self.__umbral_min_litros))
            if aplicados == 0:
                raise ErrorNegocio('No hay agua suficiente para modo parcial')

        self.__litros_disponibles -= aplicados
        self._Parcela__registrar_evento('regar', f'modo={modo}, aplicados={aplicados}, saldo={antes}->{self.__litros_disponibles}')

        # registrar en eventos_riego
        fecha = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        self.__eventos_riego.append({
            'fecha': fecha,
            'modo': modo,
            'saldo_antes': antes,
            'saldo_despues': self.__litros_disponibles,
            'litros_solicitados': demanda,
            'litros_aplicados': aplicados
        })
        return aplicados

    def desactivar(self, motivo: str):
        """Sobrescribe desactivar para inhabilitar riego automáticamente."""
        super().desactivar(motivo)
        self.__estado_riego = 'inhabilitado'

    def __str__(self):
        return f'{super().__str__()} | Riego: {self.__estado_riego}, saldo={self.__litros_disponibles} L'
    