from equipo import JugadorBaloncesto, EquipoBaloncesto, Posicion

jugador1 = JugadorBaloncesto(
    "Álex García", "Club Central", 7, Posicion.BASE, 1.88
)

jugador2 = JugadorBaloncesto(
    "Marta López", "Club Central", 12, Posicion.ALERO, 1.85
)

jugador1.registrar_puntuacion(18)
jugador1.registrar_puntuacion(24)
jugador2.registrar_puntuacion(15)

equipo = EquipoBaloncesto()

equipo.anadir_jugador(jugador1)
equipo.anadir_jugador(jugador2)

print(equipo.calcular_total_puntos())  # 57

equipo.eliminar_jugador(jugador1)

print(equipo.calcular_total_puntos())  # 15