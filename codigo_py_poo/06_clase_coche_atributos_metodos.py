# Clase Coche
# Atributos:
# + marca, str
# + color, str
# + velocidad, int (inicialmente 0)
#
# Metodos:
# + acelerar(incremento: int): incrementa la velocidad del coche en el valor del incremento
# + frenar(decremento: int): None decrementa la velocidad del coche en el valor del decremento
# + obtener_descripcion_coche(): None devuelve una cadena con la marca, color y velocidad del coche

class Coche:
    # Constructor
    def __init__(self, marca: str, color: str):
        self.marca = marca
        self.color = color
        self.velocidad = 0

    def acelerar(self, incremento: int):
        if incremento < 0:
            print("El incremento debe ser un valor positivo.")
        else:
            self.velocidad += incremento

    # El decremento debe ser un valor negativo
    def frenar(self, decremento: int):
        if decremento > 0:
            raise ValueError("El decremento debe ser un valor negativo.")
        self.velocidad += decremento

    def obtener_descripcion_coche(self) -> str:
        return f"Marca: {self.marca}, Color: {self.color}, Velocidad: {self.velocidad} km/h"


# Ejemplo de uso 
coche1 = Coche("Toyota", "Rojo")
coche1.acelerar(50)
coche1.frenar(-20)
print(coche1.obtener_descripcion_coche()) 
# Ejemplo de uso erroneo
coche1.acelerar(-10)  # Intento de acelerar con un valor negativo
coche1.frenar(10)    # Intento de frenar con un valor positivo
