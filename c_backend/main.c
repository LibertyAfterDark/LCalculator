#include <stdio.h>
#include <math.h>
#include "library.h"

extern double result;

int main()
{
    // Variables
    double a, b;
    char operation;

    // First number input
    printf("Enter the first number: ");
    scanf("%lf", &a);

    // Eliminating null character
    getchar();

    // Operation input
    printf("Choose the operation (+,-,*,/): ");
    scanf("%c", &operation);

    // Eliminating null character
    getchar();

    //Second number input
    printf("Enter the second number: ");
    scanf("%lf", &b);

    // Calculating result
    switch(operation)
    {
        case '+':
            add(a, b);
            break;

        case '-':
            subtract(a, b);
            break;

        case '*':
            multiply(a, b);
            break;

        case '/':
            divide(a, b);
            break;
        default:
            printf("Invalid operation!\n");
            return 1;
    }

    // Printing result
    if(isnan(result) || isinf(result))
    {
        printf("Undefined\n");
    }
    else
    {
        printf("Result: %lf\n", result);
    }

    return 0;
}
