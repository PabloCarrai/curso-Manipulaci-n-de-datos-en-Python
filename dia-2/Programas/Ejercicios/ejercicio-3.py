"""
Escribir un programa que pida al usuario un numero
entero y muestre por pantalla si es par o impar
"""

nmro = int(input("Ingrese un numero:  "))

if nmro % 2 == 0:
    print("El numero " + str(nmro) + "  es par  ")
else:
    print("El numero " + str(nmro) + " es impar   ")
