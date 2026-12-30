# Reto cap. 5: clasificar el consumo de una guagua
km = float(input("Kilómetros recorridos: "))
galones = float(input("Galones gastados: "))

consumo = km / galones
print(f"Consumo: {consumo:.1f} km por galón")

# Se revisa de menor a mayor; solo entra una rama
if consumo < 20:
    print("La guagua gasta mucho.")
elif consumo <= 30:
    print("Consumo normal.")
else:
    print("La guagua es ahorradora.")
