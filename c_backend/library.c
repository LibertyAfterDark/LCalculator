#include <stdio.h>
#include "library.h"

DLL_EXPORT double result;

DLL_EXPORT void add(double a, double b)
{
    result = a + b;
}

DLL_EXPORT void subtract(double a, double b)
{
    result = a - b;
}

DLL_EXPORT void multiply(double a, double b)
{
    result = a * b;
}

DLL_EXPORT void divide(double a, double b)
{
    result = a / b;
}
