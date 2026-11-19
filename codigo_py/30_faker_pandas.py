# Librerias
from faker import Faker
import pandas as pd
from rich import print
import os

# Configuramos el idioma
fake = Faker("es_ES")

# lista alumnos
alumnos = []

# Generamos 100 alumnos
# _ significa que no definimos ninguna variable de uso
for _ in range(100):
    alumno = {
        "Nombre" : fake.first_name(),
        "Apellido" : fake.last_name(),
        "Edad" : fake.random_int(min=18, max=100),
        "Correo electronico" : fake.email(),
        "Direccion" : fake.address(),
        "Telefono" : fake.phone_number(),
    }
    alumnos.append(alumno)


# Creamos el dataframe
df = pd.DataFrame(alumnos)
print(df)

# Guardar la informacion en HDD
try:
    df.to_csv("datos_csv/alumnos.csv",index=False,encoding="utf-8")
    print("[green]Archivo guardado correctamente[/]")
except Exception as e:
    print(f"[red] Error al guardar el CSV {e}[/]")
    os.makedirs("datos_csv",exist_ok=True)
    ruta = os.path.join("datos_csv","alumnos.csv")
    df.to_csv(ruta, index=False, encoding="utf-8")

