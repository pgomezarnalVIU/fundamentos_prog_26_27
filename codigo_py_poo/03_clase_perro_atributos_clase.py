# Clase Perro
# Tiene 3 atributos
#- raza, str (instancia)
#- nombre, str (instancia)
#- especie, str (clase)

class Perro:
    # Atributo de clase especie
    especie = "Canis familiaris"

    def __init__(self, nombre, raza):
        print(f"Iniciando Perro: {nombre}, Raza: {raza}")

        # Atributos de instancia
        self.nombre = nombre
        self.raza = raza

# Generando objetos
print(f"Los perros son de la especie: {Perro.especie}")
Perro.especie = "Canis lupus familiaris"
print(f"Los perros son de la especie: {Perro.especie}")
caniche = Perro("Zeus", "Caniche")
pastor_aleman = Perro("Adonis", "Pastor Alemán")
san_bernardo = Perro("Tuti", "San Bernardo")
print(f"Nombre: {caniche.nombre}, Raza: {caniche.raza}, Especie: {caniche.especie}")
print(10*"-")

# Cambio el atributo de especie de la clase Perro
pastor_aleman.especie = "Canis familiaris" # No tiene ningun sentido
print(f"Nombre: {pastor_aleman.nombre}, Raza: {pastor_aleman.raza}, Especie: {pastor_aleman.especie}")
print(f"Nombre: {caniche.nombre}, Raza: {caniche.raza}, Especie: {caniche.especie}")