#2) Desarrolla un programa que solicite al usuario un número entero y determine la cantidad de
#dígitos que contiene.

numero = int(input("Ingrese un número entero: "))
cantidad_digitos = len(str(abs(numero)))
print("La cantidad de dígitos es:", cantidad_digitos)
