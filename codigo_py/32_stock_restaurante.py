# Librerias
from pathlib import Path

from faker import Faker
import pandas as pd
from rich import print
from rich.prompt import Confirm, IntPrompt, Prompt


# El CSV se guarda junto al programa, dentro de la carpeta datos_csv.
FICHERO_CSV = "stock_restaurante.csv"


def generar_stock(numero_filas):
    # Genera una lista de alimentos
    fake = Faker("es_ES")
    alimentos = [
        "Tomate", "Patata", "Arroz", "Pollo", "Salmón",
        "Lechuga", "Cebolla", "Zanahoria", "Harina", "Lentejas",
    ]
    stock = []
    # Genera una fila
    for _ in range(numero_filas):
        lote = {
            "alimento": fake.random_element(elements=alimentos),
            "cantidad": fake.random_int(min=1, max=100),  # Unidades en stock
            "fecha_almacenamiento": fake.date_between(
                start_date="-30d", end_date="today"
            ),
        }
        stock.append(lote)
    return stock


def guardar_stock(stock):
    # Comprobamos si hemos generado el stock
    if not stock:
        print("[yellow]Primero debes generar los datos con la opción 1.[/]")
        return

    df = pd.DataFrame(stock)
    df.to_csv(FICHERO_CSV, index=False, encoding="utf-8")
    print(f"[green]CSV guardado en: {FICHERO_CSV}[/]")


def cargar_stock():
    # Cargamos fichero
    df = pd.read_csv(FICHERO_CSV, encoding="utf-8")
    print("[bold cyan]Primeros cinco registros del CSV:[/]")
    print(df.head(5).to_string(index=False))
    # Devolvemos el DataFrame para poder usarlo si se desea
    return df

# Funcion que visulice todos los datos cargados en el CSV
# la funcion recoge como parametro el DataFrame que devuelve la funcion cargar_stock
def visualizar_stock(df):
    print("[bold cyan]Todos los registros del CSV:[/]")
    print(df.to_string(index=False))

def main():
    stock = []
    while True:
        print("\n[bold blue]Stock del restaurante[/]")
        print("1. Generar datos automáticamente")
        print("2. Guardar los datos en CSV")
        print("3. Cargar el CSV y mostrar los primeros cinco registros")
        opcion = Prompt.ask("Elige una opción", choices=["1", "2", "3"])

        try:
            if opcion == "1":
                numero_filas = IntPrompt.ask("¿Cuántas filas quieres generar?")
                while numero_filas <= 0:
                    print("[yellow]Introduce un número mayor que cero.[/]")
                    numero_filas = IntPrompt.ask("Número de filas")

                # Cada generación sustituye la colección anterior en memoria.
                stock = generar_stock(numero_filas)
                print(f"[green]Se han generado {len(stock)} registros.[/]")
            elif opcion == "2":
                guardar_stock(stock)
            elif opcion == "3":
                df=cargar_stock()
                visualizar_stock(df)
        except FileNotFoundError:
            print("[red]El CSV no existe. Guarda primero los datos con la opción 2.[/]")
        except (OSError, ValueError, pd.errors.ParserError) as error:
            print(f"[red]No se ha podido procesar el CSV: {error}[/]")

        # Permite salir manteniendo exactamente tres opciones en el menú.
        if not Confirm.ask("¿Volver al menú?", default=True):
            break


if __name__ == "__main__":
    main()
