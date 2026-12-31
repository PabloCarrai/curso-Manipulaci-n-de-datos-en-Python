numero = int(input("Ingrese un numero:   "))
numero1 = int(input("Ingrese un numero:   "))

if numero == numero1:
    print("Ambos numeros " + str(numero) + " y " + str(numero1) + " son iguales")
elif numero > numero1:
    print("El primer numero " + str(numero) + " es mayor a  " + str(numero1))
else:
    print("El segundo numero " + str(numero1) + " es mayor a  " + str(numero))
