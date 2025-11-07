#ifndef LIBRARY_H
#define LIBRARY_H

#ifdef _WIN32
    #ifdef BUILD_DLL
        #define DLL_EXPORT __declspec(dllexport)
    #else
        #define DLL_EXPORT __declspec(dllimport)
    #endif
#else
    #define DLL_EXPORT
#endif

DLL_EXPORT extern double result;

DLL_EXPORT void add(double a, double b);
DLL_EXPORT void subtract(double a, double b);
DLL_EXPORT void multiply(double a, double b);
DLL_EXPORT void divide(double a, double b);

#endif
