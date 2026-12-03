//Librerias necesarias
#include <stdio.h>

// Programa para convertir de Fahrenheit a Celsius
int main() {
    // Declaracion de variables
    float fahrenheit, celsius;
    int min, max, paso; //min = 0ºF, max = 300ºF, paso = 20ºF
    // Inicializacion de variables
    min = 0;
    max = 300;
    paso = 20;

    // Impresion de encabezado de la tabla
    printf("Fahrenheit\tCelsius\n");
    //Bucle con while para generar la tabla de conversion
    while (min <= max) {
        fahrenheit = min;
        // Conversion de Fahrenheit a Celsius
        celsius = (fahrenheit - 32) / 1.8;
        // Impresion de la fila de la tabla
        printf("%d\t\t%.2f\n", fahrenheit, celsius);
        // Incremento del valor de Fahrenheit
        min += paso;
    }
    return 0;
}






//C = (°F - 32) / 1,8