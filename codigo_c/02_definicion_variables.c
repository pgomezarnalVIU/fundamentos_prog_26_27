#include <stdio.h>

// Programa que define variables y muestra su valor
int main(void) {
    //Definición de variables sin inicializar
    int edad, altura;               // Variable entera
    // Definición de variables
    float flotante = 3.14f;       // Variable de punto flotante
    char caracter = 'A';           // Variable de carácter
    double doble = 2.7182818284;   // Variable de doble precisión

    edad = 25; // Inicialización de la variable edad
    altura = 175; // Inicialización de la variable altura

    // Mostrar los valores de las variables
    printf("Edad: %d - Altura: %d\n", edad, altura);
    printf("Valor de la variable flotante: %.2f\n", flotante);
    printf("Valor de la variable caracter: %c\n", caracter);
    printf("Valor de la variable doble: %.10f\n", doble);

    return 0;
}