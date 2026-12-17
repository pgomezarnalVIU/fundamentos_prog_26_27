# Clase Jugador
# 1 atributo de clase:
# - deporte: str
# Tiene 5 atributos de instancia:
# - nombre: str
# - edad: int
# - dorsal: int
# - puntos: int
# - activo: bool

class Jugador:
    deporte: str = "Baloncesto"

    # El metodo contructor
    def __init__(self, nombre: str, edad: int, dorsal: int, puntos: int, activo: bool):
        self.nombre: str = nombre
        self.edad: int = edad
        self.dorsal: int = dorsal
        self.puntos: int = puntos
        self.activo: bool = activo


# Generar 3 jugadores
jugador1 = Jugador("Juan", 25, 10, 100, True)
jugador2 = Jugador("Pedro", 30, 15, 200, False)
jugador3 = Jugador("Luis", 20, 5, 50, True)

# Imprimir los jugadores
print(f"Jugador 1: {jugador1.nombre}, {jugador1.edad}, {jugador1.dorsal}, {jugador1.puntos}, {jugador1.activo}, {jugador1.deporte}")
print(f"Jugador 2: {jugador2.nombre}, {jugador2.edad}, {jugador2.dorsal}, {jugador2.puntos}, {jugador2.activo}, {jugador2.deporte}")
print(f"Jugador 3: {jugador3.nombre}, {jugador3.edad}, {jugador3.dorsal}, {jugador3.puntos}, {jugador3.activo}, {jugador3.deporte}")
print(10*"-")

# Ejemplo de mal uso de los atributos y de su tipado
jugador1.nombre = 123  # Error: nombre debe ser str
jugador1.edad = "veinticinco"  # Error: edad debe ser int
print(f"Jugador 1: {jugador1.nombre}, {jugador1.edad}, {jugador1.dorsal}, {jugador1.puntos}, {jugador1.activo}, {jugador1.deporte}")
