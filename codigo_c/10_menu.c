//Librerias necesarias
#include <stdio.h>

// Programa que muestre 4 opciones de menu
// 1.- Cambia semaforo a verde
// 2.- Cambia semaforo a amarillo
// 3.- Cambia semaforo a rojo

void mostrarMenu() {
    printf("Menu de opciones:\n");
    printf("1.- Cambia semaforo a verde\n");
    printf("2.- Cambia semaforo a amarillo\n");
    printf("3.- Cambia semaforo a rojo\n");
}

int obtenerOpcion() {
    int opcion;
    mostrarMenu();
    printf("Ingrese una opcion (1-3): ");
    scanf("%d", &opcion); // Lectura de la opcion del usuario
    return opcion;
}

int main() {
    // Declaracion de variables
    int opcion;

    // Impresion del menu
    do{
        printf("Menu de opciones:\n");
        printf("1.- Cambia semaforo a verde\n");
        printf("2.- Cambia semaforo a amarillo\n");
        printf("3.- Cambia semaforo a rojo\n");
        printf("Ingrese una opcion (1-3): ");
        scanf("%d", &opcion); // Lectura de la opcion del usuario
    }while(opcion < 1 || opcion > 3); // Validacion de la opcion ingresada

    // Evaluacion de la opcion ingresada
    switch (opcion) {
        case 1:
            printf("El semaforo ha cambiado a verde.\n");
            break;
        case 2:
            printf("El semaforo ha cambiado a amarillo.\n");
            break;
        case 3:
            printf("El semaforo ha cambiado a rojo.\n");
            break;
        default:
            printf("Opcion invalida. Por favor, ingrese un numero entre 1 y 3.\n");
            break;
    }

    return 0;
}