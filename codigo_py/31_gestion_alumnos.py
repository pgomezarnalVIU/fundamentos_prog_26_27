# Librerias
from faker import Faker
import os
import pandas as pd
from rich import print
from rich.prompt import Prompt, IntPrompt


# Definir una primera funcion para generar alumnos iniciales
def generar_alumnos(num_alumnos):
    # Generamos los alumnos con Fake
    fake = Faker("es_ES")
    alumnos = []
    for i in range(num_alumnos):
        alumno = {
            'id': i + 1,
            "Nombre": fake.first_name(),
            "Apellido": fake.last_name(),
            "M": fake.random_int(1, 10),  # Mates
            "F": fake.random_int(1, 10),  # Fisica y Quimica
            "T": fake.random_int(1, 10),  # Tecnologia
        }
        alumnos.append(alumno)
    return alumnos


# Generamos un menu de usuario
# 1.- Añadir un nuevo alumno
# 2.- Buscar un/os alumno/s por calificacion minima
# 3.- Guardar en CSV
# 4.- Salir del programa
def menu(df_alumnos):
    while True:
        print("[bold blue]Menú de opciones[/]")
        print("[bold green]1.- Añadir nuevo alumno[/]")
        print("[bold green]2.- Buscar registros que superen cierta calificacion[/]")
        print("[bold green]3.- Guardar registros[/]")
        print("[bold green]4.- Salir[/]")
        opcion = int(Prompt.ask("Elige opcion", choices=[str(i) for i in range(1, 5)]))

        # Opciones del usuario
        if opcion == 1:
            nombre = Prompt.ask("Introduce el nombre del alumno")
            apellidos = Prompt.ask("Introduce los apellidos del alumno")
            calf_mates = int(IntPrompt.ask("Introduce la nota de matematicas del alumno"))
            calf_fis_qui = int(IntPrompt.ask("Introduce la nota de Fisica y Quimica del alumno"))
            calf_tecno = int(IntPrompt.ask("Introduce la nota de Tecnologia del alumno"))
            nuevo_alumno = [{
                "id": len(df_alumnos) + 1,
                "Nombre": nombre,
                "Apellido": apellidos,
                "M": calf_mates,
                "F": calf_fis_qui,
                "T": calf_tecno,
            }]
            df_alumnos = pd.concat([df_alumnos, pd.DataFrame(nuevo_alumno)])

        elif opcion == 2:
            asignatura = Prompt.ask("Elige asignattura [M/F/T] ")
            calificacion_minima = int(IntPrompt.ask("Introduce la calificacion minima del alumno"))
            df_filtrado = df_alumnos[df_alumnos[asignatura] >= calificacion_minima]
            print(df_filtrado)

        elif opcion == 3:
            try:
                df_alumnos.to_csv("datos_csv/alumnos_universidad.csv", index=False, encoding="utf-8")
                print("[green]Archivo guardado correctamente[/]")
            except Exception as e:
                print(f"[red] Error al guardar el CSV {e}[/]")
                os.makedirs("datos_csv", exist_ok=True)
                ruta = os.path.join("datos_csv", "alumnos_universidad.csv")
                df_alumnos.to_csv(ruta, index=False, encoding="utf-8")

        elif opcion == 4:
            print(f"[red] SALIENDO DEL PROGRAMA[/]")
            break

        else:
            print(f"[red] ELECCION INCORRECTA[/]")


# Bloque principal
if __name__ == "__main__":
    # Preguntamos al usuario cuantos alumnos desea generar
    num_alumnos = IntPrompt.ask("Dame un numero de alumnos a generar")
    alumnos = generar_alumnos(int(num_alumnos))
    # Creamos el dataFrame
    df = pd.DataFrame(alumnos)
    menu(df)
