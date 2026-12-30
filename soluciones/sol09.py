# Reto cap. 9: números primos con funciones
def es_primo(n):
    """Devuelve True si n es primo."""
    if n < 2:               # 0 y 1 no son primos
        return False
    for d in range(2, n):
        if n % d == 0:      # tiene otro divisor
            return False
    return True


def primos_hasta(limite):
    """Devuelve la lista de primos hasta limite."""
    primos = []
    for n in range(2, limite + 1):
        if es_primo(n):
            primos.append(n)
    return primos


print(es_primo(1), es_primo(7), es_primo(9))
print(primos_hasta(30))
