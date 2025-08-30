#9) Elabora un programa que permita al usuario ingresar 100 números enteros y luego calcule la
#media de esos valores. (Nota: puedes probar el programa con una cantidad menor, pero debe
#poder procesar 100 números cambiando solo un valor).

CANTIDAD = 100

suma = 0

for i in range(CANTIDAD):
    num = int(input(f"Introduce el numero {i+1}: "))
    suma += num

media = suma / CANTIDAD
print("La media de los numeros ingresados es:", media)
