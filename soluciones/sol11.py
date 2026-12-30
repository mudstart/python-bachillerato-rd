# Reto cap. 11: agenda de contactos en agenda.csv
import csv
from pathlib import Path

ARCHIVO = Path(__file__).parent / "agenda.csv"


def cargar():
    contactos = []
    if ARCHIVO.exists():
        with open(ARCHIVO, "r", newline="",
                  encoding="utf-8") as f:
            lector = csv.reader(f)
            next(lector, None)     # salta la cabecera
            for nombre, telefono in lector:
                contactos.append(
                    {"nombre": nombre,
                     "telefono": telefono})
    return contactos


def guardar(contactos):
    with open(ARCHIVO, "w", newline="",
              encoding="utf-8") as f:
        escritor = csv.writer(f)
        escritor.writerow(["nombre", "telefono"])
        for c in contactos:
            escritor.writerow(
                [c["nombre"], c["telefono"]])


contactos = cargar()           # al iniciar

while True:
    print("\n1 Ver  2 Agregar  3 Buscar  4 Salir")
    opcion = input("Elige: ").strip()
    if opcion == "1":
        for c in contactos:
            print(f"  {c['nombre']}: {c['telefono']}")
    elif opcion == "2":
        nombre = input("Nombre: ").strip()
        telefono = input("Teléfono: ").strip()
        contactos.append(
            {"nombre": nombre, "telefono": telefono})
    elif opcion == "3":
        texto = input("Buscar: ").strip().lower()
        for c in contactos:
            if texto in c["nombre"].lower():
                print(f"  {c['nombre']}: {c['telefono']}")
    elif opcion == "4":
        guardar(contactos)     # al salir
        print("Hasta luego.")
        break
    else:
        print("  Opción no válida.")
