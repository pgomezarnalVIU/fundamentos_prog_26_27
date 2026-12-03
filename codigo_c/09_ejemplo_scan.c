//Librerias necesarias
#include <stdio.h>

// Programa ejemplo de uso de la funcion scanf
int main() {
    // Declaracion de variables
    int edad;
    char nombre[20]; // Array de caracteres para almacenar el nombre del usuario

    // Solicitud de datos al usuario
    printf("Ingrese su edad: ");
    scanf("%d", &edad); // Lectura de entero

    printf("Ingrese su nombre: ");
    scanf("%s", nombre); // Lectura de cadena de caracteres

    // Impresion de los datos ingresados
    printf("Hola %s, tienes %d años.\n", nombre, edad);

    return 0;
}    