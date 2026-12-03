//Librerias necesarias
#include <stdio.h>
#include <stdlib.h>
// Libreria para la funcion time()
#include <time.h>

/* 
Progrmama simulacion de control de temperaturas 

Genracion 1 número aleatorio entre 0 y 45, representando temperaturas. 
Sacaremos un mensaje dependiendo de la temperatura obtenida:
0 a 10, Hace mucho frio
11 a 20, Hace fresquito
21 a 30, No se está mal 
31 a 40, Comienza a hacer calor
41 a 45, Muero achicharrado
*/
int main() {
    //Declaracion de variables
    int temperatura;
    //Inicializacion de la semilla para la generacion de numeros aleatorios
    srand(time(NULL));

    //Generacion de numero aleatorio entre 0 y 45
    temperatura = rand() % 46; // Genera un número entre 0 y 45

    //Impresion de la temperatura generada
    printf("La temperatura generada es: %d\n", temperatura);

    //Condicionales para determinar el mensaje a mostrar
    if (temperatura >= 0 && temperatura <= 10) {
        printf("Hace mucho frio\n");
    } else if (temperatura >= 11 && temperatura <= 20) {
        printf("Hace fresquito\n");
    } else if (temperatura >= 21 && temperatura <= 30) {
        printf("No se está mal\n");
    } else if (temperatura >= 31 && temperatura <= 40) {
        printf("Comienza a hacer calor\n");
    } else if (temperatura >= 41 && temperatura <= 45) {
        printf("Muero achicharrado\n");
    } else {
        printf("Temperatura fuera de rango\n");
    }

    return 0;
}