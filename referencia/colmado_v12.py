# ==============================
# colmado.py — versión 0.12
# App del Colmado Don Fello
# Capítulo 12: random, datetime — producto del día y diario
# ==============================

import csv
# NUEVO
import math
import random
from datetime import datetime
from pathlib import Path

LIMITE_FIAO  = 500.0
# NUEVO
# 10 % de descuento al producto del día
DESCUENTO_DIA = 0.10
SEP          = "=" * 42
DIRECTORIO   = Path(__file__).parent

ARCHIVO_INV   = DIRECTORIO / "inventario.csv"
ARCHIVO_FIAO  = DIRECTORIO / "libreta_fiao.csv"
# NUEVO
ARCHIVO_VENTAS = DIRECTORIO / "ventas.csv"

INVENTARIO_DEFAULT = {
    "Arroz": {"precio": 42.0, "stock": 50, "unidad": "lb"},
    "Leche": {"precio": 85.0, "stock": 30, "unidad": "L"},
    "Aceite": {"precio": 120.0, "stock": 20, "unidad": "L"},
    "Azúcar": {"precio": 55.0, "stock": 40, "unidad": "lb"},
    "Café": {"precio": 90.0, "stock": 15, "unidad": "lb"},
}
inventario      = {}
libreta_fiao    = {}
# NUEVO
# nombre del producto con descuento
producto_del_dia = None

# ── Persistencia ──────────────────────────────

def cargar_inventario():
    global inventario
    arch = ARCHIVO_INV.name
    try:
        with open(ARCHIVO_INV, "r", newline="",
                  encoding="utf-8") as f:
            lector = csv.reader(f)
            cabecera = next(lector, None)
            # CAMBIÓ
            if cabecera not in (None, ["producto", "precio",
                                       "stock", "unidad"]):
                print(f"  {arch}, línea 1:")
                print("  debe ser producto,precio,stock,unidad")
                raise SystemExit
            for n, fila in enumerate(lector, start=2):
                try:
                    nombre, precio, stock, unidad = fila
                    if nombre in inventario:
                        print(f"  {arch}, línea {n}:")
                        print(f"  '{nombre}' está repetido.")
                        raise SystemExit
                    precio, stock = float(precio), int(stock)
                    if not 0 < precio < 1e9 or stock < 0:
                        raise ValueError
                    inventario[nombre] = {
                        "precio": precio,
                        "stock":  stock,
                        "unidad": unidad,
                    }
                except ValueError:
                    print(f"  Fila {n} dañada en "
                          f"{ARCHIVO_INV.name}: {fila}")
                    print("  Corrígela y abre la app.")
                    raise SystemExit
        if not inventario:   # archivo vacío: como si no
            raise FileNotFoundError   # existiera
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

def cargar_libreta():
    global libreta_fiao
    arch = ARCHIVO_FIAO.name
    try:
        with open(ARCHIVO_FIAO, "r", newline="",
                  encoding="utf-8") as f:
            lector = csv.reader(f)
            cabecera = next(lector, None)
            # CAMBIÓ
            if cabecera not in (None, ["cliente", "deuda"]):
                print(f"  {arch}, línea 1:")
                print("  debe ser cliente,deuda")
                raise SystemExit
            for n, fila in enumerate(lector, start=2):
                try:
                    cliente, deuda = fila
                    if cliente in libreta_fiao:
                        print(f"  {arch}, línea {n}:")
                        print(f"  '{cliente}' está repetido.")
                        raise SystemExit
                    deuda = float(deuda)
                    if not 0 <= deuda < 1e9:
                        raise ValueError
                    libreta_fiao[cliente] = deuda
                except ValueError:
                    print(f"  Fila {n} dañada en "
                          f"{ARCHIVO_FIAO.name}: {fila}")
                    print("  Corrígela y abre la app.")
                    raise SystemExit
        print(
            f"  Libreta cargada ({len(libreta_fiao)} "
            f"clientes con fiao)."
        )
    except FileNotFoundError:
        libreta_fiao = {}

def guardar_inventario():
    with open(ARCHIVO_INV, "w", newline="",
              encoding="utf-8") as f:
        escritor = csv.writer(f)
        escritor.writerow(["producto", "precio", "stock",
                           "unidad"])
        for nombre, d in inventario.items():
            escritor.writerow([nombre, d["precio"],
                               d["stock"], d["unidad"]])
    print("  Inventario guardado.")

def guardar_libreta():
    with open(ARCHIVO_FIAO, "w", newline="",
              encoding="utf-8") as f:
        escritor = csv.writer(f)
        escritor.writerow(["cliente", "deuda"])
        for cliente, deuda in libreta_fiao.items():
            escritor.writerow([cliente, deuda])
    print("  Libreta de fiao guardada.")

# NUEVO
def registrar_en_diario(nombre_p, cantidad, total):
    """Agrega una fila al diario de ventas (modo append)."""
    es_nuevo = (not ARCHIVO_VENTAS.exists()
                or ARCHIVO_VENTAS.stat().st_size == 0)
    with open(ARCHIVO_VENTAS, "a", newline="",
              encoding="utf-8") as f:
        escritor = csv.writer(f)
        if es_nuevo:
            escritor.writerow(["fecha_hora", "producto",
                               "cantidad", "total"])
        ahora = datetime.now().strftime("%Y-%m-%d %H:%M")
        escritor.writerow([ahora, nombre_p, cantidad,
                           f"{total:.2f}"])

# ── Producto del día ──────────────────────────────

# NUEVO
def elegir_producto_del_dia():
    global producto_del_dia
    if not inventario:
        return
    producto_del_dia = random.choice(
        list(inventario.keys()))
    precio_orig = inventario[producto_del_dia]["precio"]
    precio_desc = precio_orig * (1 - DESCUENTO_DIA)
    print(f"\n  ¡PRODUCTO DEL DÍA: {producto_del_dia}!")
    print(f"     Precio normal:  {precio_orig:.2f} pesos")
    print(
        f"     Precio HOY:     {precio_desc:.2f} pesos "
        f"(-{DESCUENTO_DIA*100:.0f}%)"
    )

# NUEVO
def precio_efectivo(nombre_p):
    """Devuelve el precio del producto, con descuento si es
    el del día."""
    precio = inventario[nombre_p]["precio"]
    if nombre_p == producto_del_dia:
        return precio * (1 - DESCUENTO_DIA)
    return precio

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

# CAMBIÓ
def pedir_flotante(mensaje, minimo=None, maximo=None):
    while True:
        try:
            valor = float(input(mensaje))
            if not math.isfinite(valor):
                print("  Escribe un número válido.")
            elif minimo is not None and valor < minimo:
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

# CAMBIÓ
def desglosar(subtotal, tasa=0.18):
    # Se redondea a centavos: se cobra lo que ves
    subtotal = round(subtotal, 2)
    itbis = round(subtotal * tasa, 2)
    return subtotal, itbis, round(subtotal + itbis, 2)



# ── Funciones de presentación ─────────────────────────────

def mostrar_inventario():
    # CAMBIÓ
    print(
        f"\n  {'Producto':18} {'Precio':>9} {'Stock':>7}  "
        f"{'Oferta':>6}"
    )
    print("  " + "-" * 46)
    for nombre, d in inventario.items():
        # CAMBIÓ
        precio = precio_efectivo(nombre)
        marca  = " *" if nombre == producto_del_dia else ""
        print(
            f"  {nombre:18} {precio:>8.2f}  "
            f"{d['stock']:>5} {d['unidad']}{marca}"
        )
    # CAMBIÓ
    print("  " + "-" * 46)
    # NUEVO
    if producto_del_dia:
        print(
            f"  * = {producto_del_dia} con "
            f"{DESCUENTO_DIA*100:.0f}% de descuento hoy"
        )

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
    # CAMBIÓ
    nueva_deuda = round(deuda_prev + faltante, 2)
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

    # CAMBIÓ
    precio  = precio_efectivo(nombre_p)
    sub, itbis, total = desglosar(precio * cantidad)

    # NUEVO
    if nombre_p == producto_del_dia:
        print(f"\n  * Precio especial del día aplicado.")
    print(f"\n  {cantidad} {d['unidad']} de {nombre_p}")
    print(f"  Subtotal: {sub:.2f} pesos")
    print(f"  ITBIS:    {itbis:.2f} pesos")
    print(f"  TOTAL:    {total:.2f} pesos")

    # CAMBIÓ
    pago = round(pedir_flotante("  ¿Con cuánto paga? RD$ ",
                                minimo=0.01), 2)

    if pago >= total:
        inventario[nombre_p]["stock"] -= cantidad
        # NUEVO
        registrar_en_diario(nombre_p, cantidad, total)
        guardar_inventario()
        guardar_libreta()
        print(
            f"  Vuelto: {pago - total:.2f} pesos. ¡Gracias!"
        )
    else:
        # CAMBIÓ
        faltante = round(total - pago, 2)
        print(f"  Faltan {faltante:.2f} pesos.")
        resp = input("  ¿Fiar el resto? (s/n): ").lower()
        if resp == "s":
            # CAMBIÓ
            nombre_c = ""
            while nombre_c == "":
                nombre_c = input(
                    "  Nombre del cliente: "
                ).strip().title()
            if gestionar_fiao(nombre_c, faltante):
                inventario[nombre_p]["stock"] -= cantidad
                # NUEVO
                registrar_en_diario(nombre_p, cantidad,
                                    total)
                guardar_inventario()
                guardar_libreta()
        else:
            print("  Venta cancelada.")
# ── Menú principal ──────────────────────────────

def main():
    print(f"\n{SEP}")
    print("       Colmado Don Fello — arrancando")
    print(SEP)
    cargar_inventario()
    cargar_libreta()
    # NUEVO
    elegir_producto_del_dia()

    while True:
        print(f"\n{SEP}")
        print("           Colmado Don Fello")
        # NUEVO
        ahora = datetime.now().strftime("%d/%m/%Y  %H:%M")
        print(f"  {ahora}")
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
