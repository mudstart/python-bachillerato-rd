# Reto cap. 12: resumen diario desde ventas.csv
import csv
from datetime import datetime
from pathlib import Path

DIAS = ["Lunes", "Martes", "Miércoles", "Jueves",
        "Viernes", "Sábado", "Domingo"]

ARCHIVO = Path(__file__).parent / "ventas.csv"

ventas = {}      # fecha -> [cantidad de ventas, total]

with open(ARCHIVO, newline="", encoding="utf-8") as f:
    lector = csv.reader(f)
    next(lector, None)             # salta la cabecera
    for fecha_hora, _, _, total in lector:
        dt = datetime.strptime(fecha_hora,
                               "%Y-%m-%d %H:%M")
        if dt.date() not in ventas:
            ventas[dt.date()] = [0, 0.0]
        ventas[dt.date()][0] += 1
        ventas[dt.date()][1] += float(total)

for dia in sorted(ventas):
    n, suma = ventas[dia]
    nombre = DIAS[dia.weekday()]
    print(f"{nombre} {dia:%d/%m/%Y}: líneas de venta: "
          f"{n}, total: {suma:.2f} pesos")
