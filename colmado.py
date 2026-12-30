# ==============================
# colmado.py — versión 0.11
# App del Colmado Don Fello
# Capítulo 11: Archivos — el inventario sobrevive al cierre
# ==============================

# NUEVO
import csv
from pathlib import Path

LIMITE_FIAO = 500.0
SEP         = "=" * 42
# NUEVO
DIRECTORIO  = Path(__file__).parent
ARCHIVO_INV  = DIRECTORIO / "inventario.csv"
ARCHIVO_FIAO = DIRECTORIO / "libreta_fiao.csv"

# NUEVO
# Inventario inicial (usado solo si no existe el CSV)
INVENTARIO_DEFAULT = {
    "Arroz": {"precio": 42.0, "stock": 50, "unidad": "lb"},
    "Leche": {"precio": 85.0, "stock": 30, "unidad": "L"},
    "Aceite": {"precio": 120.0, "stock": 20, "unidad": "L"},
    "Azúcar": {"precio": 55.0, "stock": 40, "unidad": "lb"},
    "Café": {"precio": 90.0, "stock": 15, "unidad": "lb"},
}
# CAMBIÓ
inventario   = {}
libreta_fiao = {}

# ── Persistencia: cargar ──────────────────────────────

# NUEVO
def cargar_inventario():
    """Carga inventario.csv; si no existe usa el inventario
    por defecto."""
    global inventario
    try:
        with open(ARCHIVO_INV, "r", newline="",
                  encoding="utf-8") as f:
            lector = csv.reader(f)
            # saltar cabecera
            next(lector, None)
            for fila in lector:
                nombre, precio, stock, unidad = fila
                inventario[nombre] = {
                    "precio": float(precio),
                    "stock":  int(stock),
                    "unidad": unidad,
                }
        print(
            f"  Inventario cargado ({len(inventario)} "
            f"productos)."
        )
    except FileNotFoundError:
        inventario = dict(INVENTARIO_DEFAULT)
        print(
            "  Inventario nuevo iniciado con valores por "
            "defecto."
        )

# NUEVO
def cargar_libreta():
    """Carga libreta_fiao.csv; si no existe, libreta vacía.
    """
    global libreta_fiao
    try:
        with open(ARCHIVO_FIAO, "r", newline="",
                  encoding="utf-8") as f:
            lector = csv.reader(f)
            # saltar cabecera
            next(lector, None)
            for fila in lector:
                cliente, deuda = fila
                libreta_fiao[cliente] = float(deuda)
        print(
            f"  Libreta cargada ({len(libreta_fiao)} "
            f"clientes con fiao)."
        )
    except FileNotFoundError:
        libreta_fiao = {}

# ── Persistencia: guardar ──────────────────────────────

# NUEVO
def guardar_inventario():
    """Escribe el inventario actual en inventario.csv."""
    with open(ARCHIVO_INV, "w", newline="",
              encoding="utf-8") as f:
        escritor = csv.writer(f)
        escritor.writerow(["producto", "precio", "stock",
                           "unidad"])
        for nombre, d in inventario.items():
            escritor.writerow([nombre, d["precio"],
                               d["stock"], d["unidad"]])
    print("  Inventario guardado.")

# NUEVO
def guardar_libreta():
    """Escribe la libreta de fiao en libreta_fiao.csv."""
    with open(ARCHIVO_FIAO, "w", newline="",
              encoding="utf-8") as f:
        escritor = csv.writer(f)
        escritor.writerow(["cliente", "deuda"])
        for cliente, deuda in libreta_fiao.items():
            escritor.writerow([cliente, deuda])
    print("  Libreta de fiao guardada.")

# ── Funciones de entrada robusta ──────────────────────────

def pedir_entero(mensaje, minimo=None, maximo=None):
    while True:
        try:
            valor = int(input(mensaje))
            if minimo is not None and valor < minimo:
                print(f"  Debe ser {minimo} o más.")
            elif maximo is not None and valor > maximo:
                print(f"  Debe ser {maximo} o menos.")
            else:
                return valor
        except ValueError:
            print("  Escribe un número entero, por favor.")

def pedir_flotante(mensaje, minimo=None, maximo=None):
    while True:
        try:
            valor = float(input(mensaje))
            if minimo is not None and valor < minimo:
                print(f"  Debe ser {minimo:.2f} o más.")
            elif maximo is not None and valor > maximo:
                print(f"  Debe ser {maximo:.2f} o menos.")
            else:
                return valor
        except ValueError:
            print(
                "  Escribe un número (usa punto para "
                "decimales)."
            )

# ── Funciones de cálculo ──────────────────────────────

def desglosar(subtotal, tasa=0.18):
    itbis = subtotal * tasa
    return subtotal, itbis, subtotal + itbis

# ── Funciones de presentación ─────────────────────────────

def mostrar_inventario():
    print(f"\n  {'Producto':18} {'Precio':>9} {'Stock':>7}")
    print("  " + "-" * 38)
    for nombre, d in inventario.items():
        print(
            f"  {nombre:18} {d['precio']:>8.2f}  "
            f"{d['stock']:>5} {d['unidad']}"
        )
    print("  " + "-" * 38)

def mostrar_libreta():
    if not libreta_fiao:
        print("\n  La libreta está vacía. ¡Qué bien!")
        return
    print(f"\n  {'Cliente':25} {'Deuda':>10}")
    print("  " + "-" * 37)
    for cliente, deuda in libreta_fiao.items():
        print(f"  {cliente:25} {deuda:>9.2f} pesos")
    print("  " + "-" * 37)
    print(
        f"  {'Total fiado:':25} "
        f"{sum(libreta_fiao.values()):>9.2f} pesos"
    )

# ── Lógica de fiao ──────────────────────────────

def gestionar_fiao(nombre, faltante):
    deuda_prev  = libreta_fiao.get(nombre, 0.0)
    nueva_deuda = deuda_prev + faltante
    if nueva_deuda > LIMITE_FIAO:
        print(
            f"  No se puede fiar. Deuda llegaría a "
            f"{nueva_deuda:.2f} pesos."
        )
        return False
    libreta_fiao[nombre] = nueva_deuda
    print(
        f"  Deuda de {nombre}: {nueva_deuda:.2f} pesos. "
        f"¡Gracias!"
    )
    return True

# ── Venta ──────────────────────────────

def registrar_venta():
    mostrar_inventario()
    nombre_p = input(
        "\n  ¿Qué producto? "
    ).strip().capitalize()

    if nombre_p not in inventario:
        print(f"  '{nombre_p}' no está en el inventario.")
        return

    d        = inventario[nombre_p]
    if d["stock"] <= 0:
        print(
            f"  {nombre_p}: agotado. No hay nada que "
            f"vender."
        )
        return
    cantidad = pedir_entero(
        f"  Cantidad ({d['unidad']}): ",
        minimo=1, maximo=d["stock"]
    )

    sub, itbis, total = desglosar(d["precio"] * cantidad)

    print(f"\n  {cantidad} {d['unidad']} de {nombre_p}")
    print(f"  Subtotal: {sub:.2f} pesos")
    print(f"  ITBIS:    {itbis:.2f} pesos")
    print(f"  TOTAL:    {total:.2f} pesos")

    pago = pedir_flotante("  ¿Con cuánto paga? RD$ ",
                          minimo=0.01)

    if pago >= total:
        inventario[nombre_p]["stock"] -= cantidad
        print(
            f"  Vuelto: {pago - total:.2f} pesos. ¡Gracias!"
        )
    else:
        faltante = total - pago
        print(f"  Faltan {faltante:.2f} pesos.")
        resp = input("  ¿Fiar el resto? (s/n): ").lower()
        if resp == "s":
            nombre_c = input(
                "  Nombre del cliente: "
            ).strip().title()
            if gestionar_fiao(nombre_c, faltante):
                inventario[nombre_p]["stock"] -= cantidad
        else:
            print("  Venta cancelada.")

# ── Menú principal ──────────────────────────────

def main():
    # NUEVO
    print(f"\n{SEP}")
    print("       Colmado Don Fello — arrancando")
    print(SEP)
    cargar_inventario()
    cargar_libreta()

    while True:
        print(f"\n{SEP}")
        print("           Colmado Don Fello")
        print(SEP)
        print("  1. Ver inventario")
        print("  2. Registrar venta")
        print("  3. Ver libreta de fiao")
        print("  4. Salir")
        print(SEP)

        try:
            opcion = input("  Elige una opción: ").strip()
            if   opcion == "1": mostrar_inventario()
            elif opcion == "2": registrar_venta()
            elif opcion == "3": mostrar_libreta()
            elif opcion == "4":
                # NUEVO
                guardar_inventario()
                guardar_libreta()
                print("\n¡Hasta mañana, Don Fello!")
                break
            else:
                print(
                    "  Opción no válida. Elige 1, 2, 3 o 4."
                )
        except Exception as e:
            print(f"  Ocurrió un error inesperado: {e}")
            print("  El programa continúa.")

if __name__ == "__main__":
    main()
