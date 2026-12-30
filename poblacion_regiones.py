# poblacion_regiones.py — población por región
# Fuente: ONE — X Censo Nacional (2022)
# Capítulo 13: matplotlib con datos dominicanos

import matplotlib.pyplot as plt

regiones = ["Ozama", "Cibao Norte", "Valdesia", "Yuma",
            "Cibao Sur", "Cibao Nordeste", "Higuamo",
            "El Valle", "Cibao Noroeste", "Enriquillo"]
poblacion = [3.80, 1.65, 0.97, 0.83, 0.80,
             0.67, 0.64, 0.55, 0.45, 0.40]   # millones

fig, ax = plt.subplots(figsize=(9, 5))
ax.barh(regiones, poblacion, color="#002D62")
ax.invert_yaxis()          # la región más grande arriba
ax.set_title("Población por región de desarrollo, 2022",
             fontsize=13, fontweight="bold")
ax.set_xlabel("Millones de habitantes")
plt.tight_layout()
plt.savefig("poblacion_regiones.png", dpi=150)
print("Gráfico guardado como poblacion_regiones.png")
plt.show()
