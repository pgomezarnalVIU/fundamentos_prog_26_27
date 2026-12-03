#include <stdio.h>

// Programa de ejemplo de operadores en C
int main() {
    // Definición de variables
    int a = 10;
    int b = 5;

    // Operadores aritméticos
    int suma = a + b;
    printf("Suma: %d\n", suma);
    printf("Resta: %d\n", a - b);
    printf("Multiplicación: %d\n", a * b);
    printf("División: %d\n", a / b);
    printf("Módulo: %d\n", a % b);

    // Operadores de asignación
    a += 2; // a = a + 2
    printf("Nuevo valor de a después de += 2: %d\n", a);

    // Operadores de incremento y decremento
    a++; // Incremento
    printf("Valor de a después de incremento: %d\n", a);
    b--; // Decremento
    printf("Valor de b después de decremento: %d\n", b);

    return 0;
}