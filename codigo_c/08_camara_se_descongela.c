/*
    CONVERSION FAH CEL
*/

#include <stdio.h>
#include <stdlib.h>
#include <time.h> /* Nueva librería necesaria para la función srand */

int main(){
    //Variables
    int num_temperaturas=0;
    int temperatura;

    //Generamos número aleatorio con semilla a la hora actual
    srand(time(NULL)); 

    //Bucle para comprobar si la camara se descongela
    while(num_temperaturas<=24){
        //Obtener una temperatura aleatoria entre 0 y 15
        temperatura = rand () % 15;
        printf("Temperatura %d",temperatura);
        if(temperatura>=10){
            printf("LA CAMARA SE DESCOGELA");
            break;
        }
        num_temperaturas++;
    }

    //Finalizamos correctamente el programa
    return 0;
}