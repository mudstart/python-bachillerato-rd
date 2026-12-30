# pib_rd.py — crecimiento del PIB de República Dominicana
# Fuente: Banco Central de la República Dominicana
# Capítulo 13: gráfico de líneas

import matplotlib.pyplot as plt

anios = [2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022,
         2023]
pib   = [7.0, 6.6, 4.7, 7.0, 5.1, -6.7, 12.3, 4.9, 2.4]

plt.figure(figsize=(9, 4))
plt.plot(anios, pib,
         color="#CE1126",
         marker="o",           # punto en cada dato
         linewidth=2,
         label="Crecimiento PIB RD (%)")
plt.axhline(
    y=0, color="gray", linestyle="--", linewidth=0.8)
plt.title("Crecimiento del PIB — República Dominicana")
plt.xlabel("Año")
plt.ylabel("Variación anual (%)")
plt.legend()
plt.tight_layout()
plt.savefig("pib_rd.png", dpi=150)
plt.show()
