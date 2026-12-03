#include <stdio.h>

// Programa en C con un ejemplo de estructuras de control
int main() {
    // Edad
    int edad= 19;
    int control = 0;
    // Variable semaforica, 0=rojo, 1=amarillo, 2=verde
    int semaforo = 2;

    //Control de mayor de edad
    if (edad >= 18) {
        printf("Eres mayor de edad.\n");
    } else {
        printf("Eres menor de edad.\n");
        control = 1;
    }

    // Control de estadio de vida
    if (edad < 13) {
        printf("Eres un niño.\n");
    } else if (edad < 20) {
        printf("Eres un adolescente.\n");
    } else if (edad < 65) {
        printf("Eres un adulto.\n");
    } else {
        printf("Eres un adulto mayor.\n");
    }

    // Control de semáforo con switch
    switch (semaforo) {
        case 0:
            printf("Semáforo en rojo: Detente.\n");
            break;
        case 1:
            printf("Semáforo en amarillo: Precaución.\n");
            break;
        case 2:
            printf("Semáforo en verde: Avanza.\n");
            break;
        default:
            printf("Semáforo en estado desconocido.\n");
            break;
    }

}