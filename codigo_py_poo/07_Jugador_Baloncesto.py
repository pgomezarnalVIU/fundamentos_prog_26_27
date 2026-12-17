# Clase Jugador
# 1 atributo de clase:
# - deporte: str
# Tiene 5 atributos de instancia:
# + nombre: str
# + edad: int
# + dorsal: int
# - puntuacion: lista
# + altura: int

class Jugador:
    deporte: str = "Baloncesto"

    # El metodo contructor
    def __init__(self, nombre: str, edad: int, dorsal: int, altura: int):
        self.nombre: str = nombre
        self.edad: int = edad
        self.dorsal: int = dorsal
        self.altura: int = altura

        # Inicializamos el atributo puntos a 0
        self.__puntuacion = []

    # Metodo para añadir puntos a la puntuacion del jugador
    def registrar_puntos(self, puntos: int):
        if puntos < 0:
            print("El valor de puntos debe ser un valor positivo.")
        else:
            self.__puntuacion.append(puntos)

    # Metodo para obtener la puntuacion total del jugador
    def obtener_puntuacion_total(self) -> int:
        return sum(self.__puntuacion)

    @staticmethod
    def calcular_promedio_puntos(jugadores: list) -> float:
        total_puntos = sum(jugador.obtener_puntuacion_total() for jugador in jugadores)
        return total_puntos / len(jugadores)

    # Metodo __str__ para representar al jugador como una cadena
    def __str__(self) -> str:
        return(
            f"Jugador: {self.nombre}\n"
            f"Edad: {self.edad}\n"
            f"Dorsal: {self.dorsal}\n"
            f"Altura: {self.altura} cm\n"
            f"Puntuacion Total: {self.obtener_puntuacion_total()} puntos")

# Generar 1 jugador
jugador1 = Jugador("Juan", 25, 10, 190)
# jugador1.__puntuacion.append(20)  # Error: no se puede acceder al atributo privado __puntuacion desde fuera de la clase
jugador1.registrar_puntos(10)
# Impimir el jugador
print(jugador1)

# Generar 2 jugadores más
jugador2 = Jugador("Pedro", 30, 15, 185)
jugador2.registrar_puntos(15)
jugador3 = Jugador("Luis", 20, 5, 195)
jugador3.registrar_puntos(20)

# Guardar los jugadores en una lista
jugadores = [jugador1, jugador2, jugador3]
# Calcular el promedio de puntos de los jugadores
promedio_puntos = Jugador.calcular_promedio_puntos(jugadores)
print(f"Promedio de puntos de los jugadores: {promedio_puntos:.2f}")