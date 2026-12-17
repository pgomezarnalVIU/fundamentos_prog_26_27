# Clase Perro con atributos
# 2 atributos:
# - nombre, str
# - raza, str
class Perro:
    # Constructor de la clase Perro
    def __init__(self, nombre, raza):
        print(f"Iniciando Perro: {nombre}, Raza: {raza}")

        # Atributos de la clase Perro/ atributos de instancia
        self.nombre = nombre
        self.raza = raza

# Generando objetos
caniche = Perro("Zeus", "Caniche")
pastor_aleman = Perro("Adonis", "Pastor Alemán")
san_bernardo = Perro("Tuti", "San Bernardo")

# Imprimiendo atributos de los objetos
print(f"Nombre: {caniche.nombre}, Raza: {caniche.raza}")
print(f"Nombre: {pastor_aleman.nombre}, Raza: {pastor_aleman.raza}")
print(f"Nombre: {san_bernardo.nombre}, Raza: {san_bernardo.raza}")