# Reto cap. 6: adivina el número
import random

secreto = random.randint(1, 100)
intentos = 0

while True:
    intento = int(input("Adivina (1 a 100): "))
    intentos += 1          # cuenta cada intento
    if intento < secreto:
        print("Más alto.")
    elif intento > secreto:
        print("Más bajo.")
    else:
        print(f"¡Acertaste en {intentos} intentos!")
        break              # sale del ciclo
