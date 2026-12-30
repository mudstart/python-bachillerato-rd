# turismo_rd.py — llegadas de turistas internacionales a RD
# Fuente: Banco Central de la República Dominicana
# Capítulo 13: matplotlib con datos dominicanos

import matplotlib.pyplot as plt

anios    = [2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022,
            2023]
turistas = [5.6, 6.0, 6.2, 6.6, 6.4, 2.4, 5.0, 7.2, 8.1]
# millones de visitantes no residentes (sin cruceristas)

colores = [
    "#CE1126" if t < 4 else "#002D62" for t in turistas]

fig, ax = plt.subplots(figsize=(10, 5))
barras  = ax.bar(anios, turistas, color=colores,
                 edgecolor="white", width=0.6)

ax.set_title("Llegadas de turistas internacionales a RD",
             fontsize=14, fontweight="bold")
ax.set_xlabel("Año")
ax.set_ylabel("Millones de visitantes")
ax.set_xticks(anios)
ax.set_ylim(0, 12)

for barra, valor in zip(barras, turistas):
    ax.text(barra.get_x() + barra.get_width() / 2,
            valor + 0.15, f"{valor:.1f}M",
            ha="center", va="bottom", fontsize=9)

plt.tight_layout()
plt.savefig("turismo_rd.png", dpi=150)
print("Gráfico guardado como turismo_rd.png")
plt.show()
