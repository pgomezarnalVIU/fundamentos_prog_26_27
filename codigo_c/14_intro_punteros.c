//Libreria stdio.h
#include <stdio.h>

//Principal
int main() {
    /* Declarar e inicializar un puntero. */
    int edad = 25;
    // Defino el puntero de nombre p que apunta a un entero y le asigno la direccion de edad
    int *p = &edad;

    /* 2. Consultar el valor y la dirección. */
    printf("Edad: %d\n", edad);
    printf("Direccion de edad: %p\n", &edad);
    printf("Direccion guardada en p: %p\n", p);
    printf("Valor al que apunta p: %d\n", *p);

    /* Modificar la variable a través del puntero. */
    *p = 30;
    printf("\nEdad tras modificar *p: %d\n", edad);

    /* 6. Indicar que p ya no apunta a ningún objeto. */
    p = NULL;

    return 0;
}