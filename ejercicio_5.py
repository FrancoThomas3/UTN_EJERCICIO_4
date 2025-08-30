import random
numero_random = random.randint(0,9)
intentos = 0



while 0 != numero_random:
    intento = int(input("Introduce un número entre 0 y 9: "))
    if intento < numero_random:
        print("Demasiado bajo.")
        intentos += 1
    elif intento > numero_random:
        print("Demasiado alto.")
        intentos += 1
    else:
        print("¡Correcto! Has adivinado el número.")
        print("Número de intentos:", intentos)

