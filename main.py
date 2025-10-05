from GestionParcela import ParcelaRiego, ErrorNegocio
from ClubLectura import Publicacion, Libro, ErrorNegocio
from RegistroActividades import Actividad, Carrera, ErrorNegocio
from ParqueEstacionamiento import Vehiculo, Auto, ErrorNegocio
from CatalogoPlanetas import CuerpoCeleste, Planeta, ErrorNegocio


#EJERCICIO GestionParcela
def main():
    print("=== Sistema de Gestión de Parcelas con Riego ===\n")

    # Crear parcela
    p = ParcelaRiego("P-001", 12.30, "Trigo", tasa_riego_l_ha=900, umbral_min_litros=1000)
    print(p)

    # Actualizar cultivo
    p.actualizar_cultivo("Maíz")

    # Cargar agua
    p.cargar_agua(30000)
    print(f"Agua cargada. Saldo: {p.litros_disponibles} L")

    # Riego estricto
    try:
        aplicados = p.regar_automatico("estricto")
        print(f"Riego estricto aplicado: {aplicados} L, saldo={p.litros_disponibles} L")
    except ErrorNegocio as e:
        print("Error de negocio:", e)

    # Desactivar y probar error de riego
    p.desactivar("Fin de temporada")
    try:
        p.regar_automatico("estricto")
    except ErrorNegocio as e:
        print("Intento de riego con parcela inactiva:", e)

    print("\nHistorial de eventos:")
    for ev in p.historial_eventos:
        print(f"[{ev['fecha']}] {ev['tipo']}: {ev['detalle']}")

    print("\nEventos de riego:")
    for er in p.eventos_riego:
        print(f"[{er['fecha']}] modo={er['modo']}, aplicados={er['litros_aplicados']} L")

if __name__ == "__main__":
    main()




#EJERCICIO ClubLectura
def main():
    print("Sistema de Club de Lectura =\n")

    # Crear publicación válida
    pub = Publicacion("PUB 1", "Weona tu podi", 2019)
    print(pub)

    # Intentar crear publicación inválida (año 1400)
    try:
        Publicacion("PUB 2", "Desolacion", 1400)
    except Exception as e:
        print("Error esperado al crear publicación inválida:", e)

    # Crear libro con 300 páginas
    libro = Libro("LIB 1", "Cien años de soledad", 1967, 300)
    print(libro)

    # Leer 100 páginas
    libro.leer(100)
    print(f"Leídas 100 páginas -> progreso: {libro.consultar_progreso()}%")

    # Intentar leer 350 páginas más (supera total)
    try:
        libro.leer(350)
    except ErrorNegocio as e:
        print("Error esperado al leer más de lo posible:", e)

    # Actualizar año del libro
    libro.actualizar_anio(1967)
    print(f"Año actualizado correctamente -> {libro.anio}")

    # Mostrar historial y eventos
    print("\nHistorial de eventos:")
    for ev in libro.historial_eventos:
        print(f"[{ev['fecha']}] {ev['campo']}: {ev['detalle']}")

    print("\nEventos de lectura:")
    for ev in libro.eventos_lectura:
        print(f"[{ev['fecha']}] +{ev['paginas_leidas']} páginas (acumulado: {ev['acumulado']})")





#EJERCICIO RegistroActividades
def main():
    print("Registro de Actividades Físicas =\n")

    # Crear actividad Yoga 60 min
    actividad = Actividad("Act 1", "Yoga", 60)
    print(actividad)

    # Intentar crear con duración 0 -> error
    try:
        Actividad("Act 2", "Caminata", 0)
    except Exception as e:
        print("Error esperado al crear actividad con duración 0:", e)

    # Crear carrera 10 km, 50 min
    carrera = Carrera("Ca 1", "Carrera 10K", 50, 10)
    print(carrera)

    # Calcular ritmo
    print(f"Ritmo: {carrera.calcular_ritmo()} min/km")

    # Registrar distancia inválida (-3 km)
    try:
        carrera.registrar_distancia(-3)
    except Exception as e:
        print("Error esperado al registrar distancia negativa:", e)

    # Actualizar duración a 55 min
    carrera.actualizar_duracion(55)
    print(f"Duración actualizada. Nuevo ritmo: {carrera.calcular_ritmo()} min/km")

    # Intentar modificar distancia directamente (debe fallar)
    try:
        carrera.distancia_km = 100  # debería fallar
    except Exception as e:
        print("Intento de modificar distancia directamente ->", e)

    # Mostrar historial
    print("\nHistorial de eventos:")
    for ev in carrera.historial_eventos:
        print(f"[{ev['fecha']}] {ev['campo']}: {ev['detalle']}")

    # Mostrar registros de carrera
    print("\nEventos de registro de distancia:")
    for ev in carrera.eventos_registro:
        print(f"[{ev['fecha']}] Distancia: {ev['distancia_km']} km, Duración: {ev['duracion_min']} min")




#ACTIVIDAD ParqueEstacionamiento
def main():
    print("=== Parque de Estacionamiento — Pruebas ===\n")

    # Alta de vehículo
    v = Vehiculo("V 1", "ABCD12", 1450)
    print("Vehículo creado:", v.consultar_ficha())

    # Actualización de peso válida
    try:
        v.actualizar_peso(1500, usuario='tec1')
        print("Peso actualizado OK:", v.peso_kg, "Fecha último pesaje:", v.fecha_ultimo_pesaje)
    except Exception as e:
        print("ERROR al actualizar peso (no esperado):", e)

    # Actualización de peso inválida (0)
    try:
        v.actualizar_peso(0, usuario='tec1')
    except Exception as e:
        print("Actualización de peso 0 -> error esperado:", e)

    # Inhabilitar y luego intentar actualizar peso (debe rechazar)
    v.inhabilitar("mantención", usuario='admin')
    try:
        v.actualizar_peso(1600, usuario='tec2')
    except Exception as e:
        print("Intento actualizar peso estando inhabilitado -> error esperado:", e)

    # Habilitar de nuevo
    v.habilitar("mantención finalizada", usuario='admin')
    print("Vehículo re-habilitado. Estado:", v.estado)

    # Alta de Auto
    a = Auto("Aut 1", "ZZ99AA", 1200, asientos_totales=5, sistema_retencion_infantil='si')
    print("Auto creado. Ocupantes iniciales:", a.ocupantes_actuales)

    # Subir 3 personas
    try:
        a.subir_personas(3, usuario='conductor1')
        print("Subir 3 -> ocupantes:", a.ocupantes_actuales)
    except Exception as e:
        print("ERROR subir 3:", e)

    # Intentar subir 3 más -> rechazo (excede asientos)
    try:
        a.subir_personas(3, usuario='conductor2')
    except Exception as e:
        print("Subir 3 más -> error esperado:", e)

    # Bajar 2 personas
    try:
        a.bajar_personas(2, usuario='conductor1')
        print("Bajar 2 -> ocupantes:", a.ocupantes_actuales)
    except Exception as e:
        print("ERROR bajar 2:", e)

    # Intentar bajar 5 -> rechazo (no puede quedar negativo)
    try:
        a.bajar_personas(5, usuario='conductor1')
    except Exception as e:
        print("Bajar 5 -> error esperado:", e)

    # Reconfigurar asientos con ocupantes = 1 -> reconfigurar a 2 OK
    try:
        a.reconfigurar_asientos(2, "reparación", usuario='taller')
        print("Reconfigurar a 2 asientos -> OK. Asientos ahora:", a.asientos_totales)
    except Exception as e:
        print("ERROR reconfigurar asientos:", e)

    # Intentar reconfigurar a 0 -> rechazo
    try:
        a.reconfigurar_asientos(0, "intento inválido", usuario='taller')
    except Exception as e:
        print("Reconfigurar a 0 -> error esperado:", e)

    # Vaciar auto
    a.vaciar_auto("fin de turno", usuario='conductor1')
    print("Vaciar auto -> ocupantes:", a.ocupantes_actuales)

    # Inhabilitar y luego intentar subir_personas(1) -> rechazo
    a.inhabilitar("inspección", usuario='admin')
    try:
        a.subir_personas(1, usuario='conductor1')
    except Exception as e:
        print("Intento subir personas veh inhabilitado -> error esperado:", e)

    # Auditoría: historial_eventos y eventos_ocupacion muestran movimientos
    print("\nHistorial de eventos del vehículo (resumen):")
    for ev in v.historial_eventos[-5:]:
        print(ev)

    print("\nHistorial de eventos del auto (resumen):")
    for ev in a.historial_eventos[-10:]:
        print(ev)

    print("\nEventos de ocupación del auto:")
    for ev in a.eventos_ocupacion:
        print(ev)




#ACTIVIDAD CatalogoPlanetas
def main():
    print("=== Catálogo de Planetas ===\n")

    # Crear cuerpo celeste
    estrella = CuerpoCeleste("C 1", "Estrella X", 2e30)
    print("Cuerpo celeste creado:", estrella)

    # Crear planetas
    tierra = Planeta("P 1", "Tierra", 5.97e24, 6371, 149_600_000)
    marte = Planeta("P 2", "Marte", 6.42e23, 3389, 227_900_000)
    print("Planeta creado:", tierra)
    print("Planeta creado:", marte)

    # Calcular densidad de la Tierra
    densidad_tierra = tierra.calcular_densidad()
    print(f"Densidad Tierra: {densidad_tierra} kg/km³")

    # Comparar distancias
    comparacion = tierra.comparar_distancia(marte)
    print("Comparación de distancias:", comparacion)

    # Crear planeta con radio 0 → error
    try:
        Planeta("P-003", "ErrorPlanet", 1e22, 0, 100000)
    except Exception as e:
        print("Error esperado al crear planeta con radio 0:", e)

    # Crear planeta con distancia negativa → error
    try:
        Planeta("P-004", "ErrorPlanet2", 1e22, 5000, -1000)
    except Exception as e:
        print("Error esperado al crear planeta con distancia negativa:", e)

    # Actualizar masa (válido)
    try:
        tierra.actualizar_masa(6e24)
        print("Masa actualizada. Nueva masa:", tierra.masa_kg)
    except Exception as e:
        print("Error inesperado al actualizar masa:", e)

    # Intentar modificar atributo directamente → error esperado
    try:
        tierra.radio_km = 9999  # no se puede cambiar directamente
    except Exception as e:
        print("Intento de modificación directa → rechazo esperado:", e)

    # Mostrar historial
    print("\nHistorial de Tierra:")
    for ev in tierra.historial_eventos:
        print(ev)
    print("\nHistorial local (radio/distancia):")
    for ev in tierra.historial_local:
        print(ev)
