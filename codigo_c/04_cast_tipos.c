#include <stdio.h>

// Programa ejemplos de casting implicitos y explicitos en C
int main() {
    // Casting implícito
    int a = 10;
    float b = 3.5;
    float resultado = a + b; // a se convierte implícitamente a float
    printf("Resultado de la suma (casting implícito): %.2f\n", resultado);

    // Casting explícito
    int c = 7;
    int d = 2;
    float division = (float)c / d; // c se convierte explícitamente a float
    printf("Resultado de la división (casting explícito): %.2f\n", division);
    printf("El valor de c es: %d\n", c);

    // Casting caracteres
    char letra = 'A';
    int valor_ascii = (int)letra; // Conversión explícita de char a int
    printf("Valor ASCII de '%c': %d\n", letra, valor_ascii);

    return 0;
}