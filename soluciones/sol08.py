# Reto cap. 8: contar vocales con un diccionario
palabra = input("Escribe una palabra: ").lower()

conteo = {"a": 0, "e": 0, "i": 0, "o": 0, "u": 0}

for letra in palabra:
    if letra in conteo:     # solo cuenta las vocales
        conteo[letra] += 1

for vocal, veces in conteo.items():
    print(f"{vocal}: {veces}")
