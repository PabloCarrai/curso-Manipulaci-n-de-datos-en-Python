"""
Escribir un programa que pida al usuario dos numeros y devuelva su division.
Si el usuario no introduce numero debe devolver un aviso de error y si el divisor es cero tambien.
"""

numero1 = int(input("Ingresa el dividendo:  "))
numero2 = int(input("Ingresa el divisor:  "))

if numero2 == 0:
    print("El divisor no puede ser 0")
else:
    print(numero1 / numero2)
