# Reto cap. 13: qué parte del valor del inventario
# corresponde a cada producto
import matplotlib.pyplot as plt

# producto: (existencias, precio de lista en pesos)
inventario = {"Arroz": (50, 42), "Leche": (30, 85),
              "Aceite": (20, 120), "Azúcar": (40, 55),
              "Café": (15, 90)}

nombres = list(inventario.keys())
# Valor en pesos = existencias x precio
valores = [s * p for s, p in inventario.values()]
total = sum(valores)

print(f"Valor total: RD${total:,.0f}")
for nombre, valor in zip(nombres, valores):
    print(f"{nombre}: RD${valor:,.0f} "
          f"({valor / total * 100:.1f} %)")

plt.pie(valores, labels=nombres, autopct="%1.1f%%")
plt.title("Valor del inventario a precios de lista")
plt.savefig("torta_inventario.png")
plt.show()
