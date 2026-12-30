# Reto cap. 4: consumo de una guagua (km por galón)
km = float(input("Kilómetros recorridos: "))
galones = float(input("Galones gastados: "))

# input() devuelve texto: se convierte con float()
consumo = km / galones

print(f"Consumo: {consumo:.1f} km por galón")
