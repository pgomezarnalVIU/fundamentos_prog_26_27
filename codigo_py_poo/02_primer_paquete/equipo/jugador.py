from enum import Enum

class Posicion(Enum):
    BASE = "Base"
    ESCOLTA = "Escolta"
    ALERO = "Alero"
    PIVOT = "Pívot"

class JugadorBaloncesto:
    def __init__(self, nombre, equipo, dorsal, posicion, altura):
        # Características del jugador
        # Reutilizamos los setters para validar los valores iniciales.
        self.set_nombre(nombre)
        self.set_altura(altura)

        # Sin validación, asignamos directamente los atributos.
        self.equipo = equipo
        self.dorsal = dorsal
        if isinstance(posicion, Posicion):
            self.posicion = posicion.value
        else:
            raise TypeError("La posición debe ser un valor válido del enum Posicion.")

        # Puntos anotados en cada partido.
        # Cada jugador tiene su propia lista.
        self.__puntuaciones = []

    # Devuelve el nombre del jugador
    def get_nombre(self):
        return self.__nombre

    # Asigna un nombre no vacío.
    def set_nombre(self, nombre):
        # isinstance() devuelve True si el primer argumento es una instancia del segundo argumento.
        if not isinstance(nombre, str):
            raise TypeError("El nombre debe ser una cadena de texto.")

        # Elimina espacios en blanco al principio y al final.
        nombre = nombre.strip()

        if not nombre:
            raise ValueError("El nombre no puede estar vacío.")

        self.__nombre = nombre

    # Devuelve la altura en metros.
    def get_altura(self):
        return self.__altura

    # Asigna una altura positiva.
    def set_altura(self, altura):
        if isinstance(altura, bool) or not isinstance(altura, (int, float)):
            raise TypeError("La altura debe ser un número.")

        if not 0 < altura < float("inf"):
            raise ValueError("La altura debe ser positiva y finita.")

        self.__altura = float(altura)

    # Añade los puntos anotados en una canasta
    def registrar_puntuacion(self, puntos):
        if puntos < 0:
            raise ValueError("Los puntos deben ser un entero no negativo.")

        self.__puntuaciones.append(puntos)

    # Devuelve los puntos acumulados.
    def calcular_total_puntos(self):
        return sum(self.__puntuaciones)

    # Devuelve la media de puntos por partido.
    def calcular_promedio_puntos(self):
        if len(self.__puntuaciones) == 0:
            return 0.0

        return self.calcular_total_puntos() / len(self.__puntuaciones)

    # Devuelve una representación legible de la ficha.
    def __str__(self):
        
        return (
            f"FICHA DEL JUGADOR\n"
            f"Nombre: {self.get_nombre()}\n"
            f"Equipo: {self.equipo}\n"
            f"Dorsal: {self.dorsal}\n"
            f"Posición: {self.posicion}\n"
            f"Altura: {self.get_altura():.2f} m\n"
            f"Partidos registrados: {len(self.__puntuaciones)}\n"
            f"Puntuaciones: {self.__puntuaciones}\n"
            f"Total de puntos: {self.calcular_total_puntos()}\n"
            f"Promedio por partido: "
            f"{self.calcular_promedio_puntos():.2f}"
        )

    @staticmethod
    def calcular_porcentaje_acierto(aciertos, intentos):
        """Calcula el porcentaje de tiros acertados."""
        if intentos < 0 or aciertos < 0 or aciertos > intentos:
            raise ValueError(
                "Debe cumplirse: 0 <= aciertos <= intentos."
            )

        if intentos == 0:
            return 0.0

        return aciertos / intentos * 100