from .jugador import JugadorBaloncesto

class EquipoBaloncesto:
    def __init__(self):
        self.plantilla = []

    # Añade un jugador a la plantilla
    def anadir_jugador(self, jugador):
        if not isinstance(jugador, JugadorBaloncesto):
            raise TypeError("Debe ser un objeto JugadorBaloncesto.")

        if jugador not in self.plantilla:
            self.plantilla.append(jugador)

    # Elimina un jugador de la plantilla
    def eliminar_jugador(self, jugador):

        if jugador in self.plantilla:
            self.plantilla.remove(jugador)
            return True

        return False

    # Calcula el total de puntos anotados por todos los jugadores
    def calcular_total_puntos(self):
        """Devuelve la suma de los puntos de todos los jugadores."""
        return sum(
            jugador.calcular_total_puntos()
            for jugador in self.plantilla
        )