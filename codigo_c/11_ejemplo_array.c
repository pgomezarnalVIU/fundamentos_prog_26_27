#include <stdio.h>

// Ejemplo de uso de arrays en C
// con numeros enteros
int main() {
    // Declaracion de un array de 5 elementos
    int numeros_usuario[5];
    int array_contador[5]={0, 0, 0, 0, 0}; // Inicializacion del array contador con ceros

    // Asignacion de valores al array
    for(int i = 0; i < 5; i++) {
        printf("Ingrese un numero entero para la posicion %d: ", i);
        scanf("%d", &numeros_usuario[i]);
        // Asignamos el contador
        array_contador[i] = i;
    }

    // Impresion de los valores del array
    printf("Los numeros ingresados son:\n");
    for(int i = 0; i < 5; i++) {
        printf("Posicion %d: %d\n", i, numeros_usuario[i]);
    }

    return 0;
}