from rich.console import Console
from rich.prompt import Prompt, IntPrompt
from rich.table import Table

# Clase Jugador
# Tiene 3 atributos:
# - nombre: str
# - edad: int
# - puntos: int
class Jugador:
    # El metodo contructor
    def __init__(self, nombre: str, edad: int, puntos: int):
        self.nombre = nombre
        self.edad = edad
        self.puntos = puntos


# Interfaz para generar los objetos
console = Console()
# Lista de jugadores
jugadores = []
while True:
    # Pedimos el nombre del jugador
    nombre = Prompt.ask("Intrduzca el nombre del jugador")
    edad = IntPrompt.ask("Introduzca la edad del jugador",default=18)
    puntos = IntPrompt.ask("Introduzca los puntos del jugador",default=0)

    # Generamos el jugador
    # jugador = Jugador(nombre, edad, puntos)
    # Lo añadimos a la lista
    # jugadores.append(jugador)
    jugadores.append(Jugador(nombre, edad, puntos))

    # Preguntamos si queremos añadir otro jugador
    respuesta = Prompt.ask("¿Desea añadir otro jugador? (s/n)", choices=["s", "n"], default="s")
    if respuesta == "n":
        break

# Mostramos los jugadores en una tabla
table = Table(title="Equipo de jugadores")
table.add_column("Nombre", justify="left", style="cyan", no_wrap=True)
table.add_column("Edad", justify="center", style="magenta")
table.add_column("Puntos", justify="right", style="green")

for jugador in jugadores:
    table.add_row(jugador.nombre, str(jugador.edad), str(jugador.puntos))

console.print(table)


