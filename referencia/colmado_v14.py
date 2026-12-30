# ==============================
# colmado.py — versión 0.14
# App del Colmado Don Fello
# Capítulo 14: generar_reporte() hecha con IA
# ==============================
# Nota pedagógica: generar_reporte() fue generada con un
# prompt específico a Claude, luego verificada y ajustada.
# [IA]: viene del código original de la IA.
# [ajustado]: se modificó tras la revisión.
# ==============================

import csv
import math
import random
# NUEVO
from collections import Counter
from datetime import datetime
from pathlib import Path

try:
    import matplotlib.pyplot as plt
    MATPLOTLIB_DISPONIBLE = True
except ImportError:
    MATPLOTLIB_DISPONIBLE = False

LIMITE_FIAO   = 500.0
DESCUENTO_DIA = 0.10
SEP           = "=" * 42
DIRECTORIO    = Path(__file__).parent

ARCHIVO_INV    = DIRECTORIO / "inventario.csv"
ARCHIVO_FIAO   = DIRECTORIO / "libreta_fiao.csv"
ARCHIVO_VENTAS = DIRECTORIO / "ventas.csv"
# NUEVO
ARCHIVO_REP    = DIRECTORIO / "reporte.txt"

INVENTARIO_DEFAULT = {
    "Arroz": {"precio": 42.0, "stock": 50, "unidad": "lb"},
    "Leche": {"precio": 85.0, "stock": 30, "unidad": "L"},
    "Aceite": {"precio": 120.0, "stock": 20, "unidad": "L"},
    "Azúcar": {"precio": 55.0, "stock": 40, "unidad": "lb"},
    "Café": {"precio": 90.0, "stock": 15, "unidad": "lb"},
}

inventario       = {}
libreta_fiao     = {}
producto_del_dia = None

# ── Funciones auxiliares — ventas del historial ──────────
# [IA] Generada con prompt específico; verificada con
# Counter. [ajustado] Valida cada fila y suma pesos.

# NUEVO
def leer_ventas(ruta_csv):
    """Lee ventas.csv y devuelve (validas, danadas): las
    filas buenas y las dañadas con su línea y su motivo."""
    validas, danadas = [], []
    try:
        with open(ruta_csv, "r", newline="",
                  encoding="utf-8") as f:
            lector = csv.reader(f)
            cabecera = next(lector, None)
            if cabecera and cabecera[0] != "fecha_hora":
                f.seek(0)
                lector = csv.reader(f)
            for fila in lector:
                if len(fila) != 4:
                    danadas.append((lector.line_num, fila,
                                    "debe tener 4 columnas"))
                    continue
                fecha, producto, cant, total = fila
                producto = producto.strip()
                try:
                    motivo = "fecha inválida (AAAA-MM-DD HH:MM)"
                    fecha = datetime.strptime(
                        fecha, "%Y-%m-%d %H:%M")
                    motivo = "falta el nombre del producto"
                    if producto == "":
                        raise ValueError
                    motivo = "cantidad o importe inválidos"
                    cant, total = int(cant), float(total)
                    if cant <= 0 or not 0 <= total < 1e9:
                        raise ValueError
                    validas.append(
                        (fecha, producto, cant, total))
                except ValueError:
                    danadas.append(
                        (lector.line_num, fila, motivo))
    except FileNotFoundError:
        pass
    return validas, danadas

# NUEVO
def producto_de_mayor_importe(ruta_csv):
    """Devuelve (nombre, pesos, dañadas) del mayor importe."""
    validas, danadas = leer_ventas(ruta_csv)
    importes = Counter()
    for _, producto, _, total in validas:
        importes[producto] += total
    if not importes:
        return (None, 0, danadas)
    nombre, pesos = importes.most_common(1)[0]
    return (nombre, pesos, danadas)

# ── Reporte de texto ──────────────────────────────
# [IA] Estructura general generada con el prompt.
# [ajustado] Usar ARCHIVO_REP como Path y formato
# dominicano DD/MM/AAAA.

# NUEVO
def generar_reporte():
    """Escribe reporte.txt con resumen de inventario, fiao y
    ventas."""
    lineas = []
    sep    = "=" * 50

    ahora = datetime.now().strftime("%d/%m/%Y  %H:%M:%S")
    lineas.append(sep)
    lineas.append("   REPORTE — Colmado Don Fello")
    lineas.append(f"   Generado: {ahora}")
    lineas.append(sep)

    # ── Inventario ──────────────────────────────
    lineas.append("\nINVENTARIO")
    lineas.append("-" * 40)
    valor_total_inv = 0.0
    for nombre, d in inventario.items():
        valor = d["precio"] * d["stock"]
        valor_total_inv += valor
        lineas.append(
            f"  {nombre:18} {d['stock']:>4} {d['unidad']}"
            f"  x {d['precio']:>7.2f} = {valor:>9.2f} pesos"
        )
    lineas.append("-" * 40)
    lineas.append(
        f"  {'Valor total inventario:':35} "
        f"{valor_total_inv:>9.2f} pesos"
    )

    # ── Libreta de fiao ──────────────────────────────
    lineas.append("\nLIBRETA DE FIAO")
    lineas.append("-" * 40)
    if libreta_fiao:
        for cliente, deuda in libreta_fiao.items():
            lineas.append(
                f"  {cliente:30} {deuda:>9.2f} pesos"
            )
        total_fiao = sum(libreta_fiao.values())
        lineas.append("-" * 40)
        lineas.append(
            f"  {'Total fiado:':35} {total_fiao:>9.2f} "
            f"pesos"
        )
    else:
        lineas.append("  (Sin deudas pendientes)")

    # ── Producto con mayor importe vendido ────────────
    lineas.append("\nHISTORIAL DE VENTAS")
    lineas.append("-" * 40)
    nombre_mv, pesos_mv, malas = producto_de_mayor_importe(
        ARCHIVO_VENTAS)
    if nombre_mv:
        lineas.append(
            f"  Mayor importe vendido: {nombre_mv} "
            f"({pesos_mv:.2f} pesos)"
        )
        if malas:
            lineas.append("  Resultado parcial: faltan "
                          "las filas dañadas de abajo.")
    elif malas:
        lineas.append("  No se puede saber qué producto tuvo")
        lineas.append("  mayor importe: hay filas dañadas.")
    else:
        lineas.append("  (Sin ventas registradas todavía)")

    if malas:
        n = len(malas)
        lineas.append(f"\nFILAS NO LEÍDAS ({n})")
        lineas.append("-" * 40)
        print(f"\n  Atención: {n} fila(s) dañada(s).")
        print("  Mira el final del reporte.")
        for linea, fila, motivo in malas:
            lineas.append(f"  Línea {linea}: {motivo}.")
            lineas.append(f"    Contenido: {fila}")
        lineas.append("  Cómo repararlas: corrige esas líneas de")
        lineas.append("  ventas.csv, guarda y genera el reporte.")

    lineas.append("\n" + sep)

    # ── Escribir archivo ──────────────────────────────
    with open(ARCHIVO_REP, "w", encoding="utf-8") as f:
        f.write("\n".join(lineas) + "\n")

    print(f"\n  Reporte guardado en: {ARCHIVO_REP}")

# ── Persistencia ──────────────────────────────

def cargar_inventario():
    global inventario
    arch = ARCHIVO_INV.name
    try:
        with open(ARCHIVO_INV, "r", newline="",
                  encoding="utf-8") as f:
            lector = csv.reader(f)
            cabecera = next(lector, None)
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

def registrar_en_diario(nombre_p, cantidad, total):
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

def precio_efectivo(nombre_p):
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

def desglosar(subtotal, tasa=0.18):
    # Se redondea a centavos: se cobra lo que ves
    subtotal = round(subtotal, 2)
    itbis = round(subtotal * tasa, 2)
    return subtotal, itbis, round(subtotal + itbis, 2)

# ── Funciones de presentación ─────────────────────────────

def mostrar_inventario():
    print(
        f"\n  {'Producto':18} {'Precio':>9} {'Stock':>7}  "
        f"{'Oferta':>6}"
    )
    print("  " + "-" * 46)
    for nombre, d in inventario.items():
        precio = precio_efectivo(nombre)
        marca  = " *" if nombre == producto_del_dia else ""
        print(
            f"  {nombre:18} {precio:>8.2f}  "
            f"{d['stock']:>5} {d['unidad']}{marca}"
        )
    print("  " + "-" * 46)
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
    precio   = precio_efectivo(nombre_p)
    sub, itbis, total = desglosar(precio * cantidad)
    if nombre_p == producto_del_dia:
        print(f"\n  * Precio especial del día aplicado.")
    print(f"\n  {cantidad} {d['unidad']} de {nombre_p}")
    print(f"  Subtotal: {sub:.2f} pesos")
    print(f"  ITBIS:    {itbis:.2f} pesos")
    print(f"  TOTAL:    {total:.2f} pesos")
    pago = round(pedir_flotante("  ¿Con cuánto paga? RD$ ",
                                minimo=0.01), 2)
    if pago >= total:
        inventario[nombre_p]["stock"] -= cantidad
        registrar_en_diario(nombre_p, cantidad, total)
        guardar_inventario()
        guardar_libreta()
        print(
            f"  Vuelto: {pago - total:.2f} pesos. ¡Gracias!"
        )
    else:
        faltante = round(total - pago, 2)
        print(f"  Faltan {faltante:.2f} pesos.")
        resp = input("  ¿Fiar el resto? (s/n): ").lower()
        if resp == "s":
            nombre_c = ""
            while nombre_c == "":
                nombre_c = input(
                    "  Nombre del cliente: "
                ).strip().title()
            if gestionar_fiao(nombre_c, faltante):
                inventario[nombre_p]["stock"] -= cantidad
                registrar_en_diario(nombre_p, cantidad,
                                    total)
                guardar_inventario()
                guardar_libreta()
        else:
            print("  Venta cancelada.")

# ── Gráfico de ventas ──────────────────────────────

# CAMBIÓ
def ver_grafico_ventas():
    if not MATPLOTLIB_DISPONIBLE:
        print("\n  matplotlib no está instalado.")
        print("  Ejecuta: python -m pip install matplotlib")
        return
    if not ARCHIVO_VENTAS.exists():
        print("\n  No hay ventas registradas todavía.")
        return
    from collections import defaultdict
    validas, danadas = leer_ventas(ARCHIVO_VENTAS)
    if danadas:
        print(f"  Aviso: {len(danadas)} fila(s) sin graficar.")
    ventas_por_dia = defaultdict(float)
    for fecha, _, _, total in validas:
        ventas_por_dia[fecha.strftime("%Y-%m-%d")] += total
    if not ventas_por_dia and danadas:
        print("\n  No hay ventas válidas para graficar.")
        return
    if not ventas_por_dia:
        print("\n  Sin ventas registradas todavía.")
        return
    dias      = sorted(ventas_por_dia.keys())
    totales   = [ventas_por_dia[d] for d in dias]
    etiquetas = [
        datetime.strptime(d, "%Y-%m-%d").strftime("%d/%m/%y")
        for d in dias
    ]
    ancho = max(6, len(dias) * 1.2)
    fig, ax = plt.subplots(figsize=(ancho, 5))
    barras = ax.bar(etiquetas, totales, color="#002D62",
                    edgecolor="white")
    for barra, valor in zip(barras, totales):
        ax.text(barra.get_x() + barra.get_width() / 2,
                valor + max(totales) * 0.01,
                f"{valor:,.0f}", ha="center", va="bottom",
                fontsize=8)
    ax.set_title("Ventas por día — Colmado Don Fello",
                 fontsize=13, fontweight="bold")
    ax.set_xlabel("Fecha")
    ax.set_ylabel("Total (pesos RD$)")
    plt.tight_layout()
    ruta_png = DIRECTORIO / "ventas_grafico.png"
    plt.savefig(ruta_png, dpi=150)
    print(f"\n  Gráfico guardado en: {ruta_png}")
    plt.show()

# ── Menú principal ──────────────────────────────

def main():
    print(f"\n{SEP}")
    print("       Colmado Don Fello — arrancando")
    print(SEP)
    cargar_inventario()
    cargar_libreta()
    elegir_producto_del_dia()

    while True:
        print(f"\n{SEP}")
        print("           Colmado Don Fello")
        ahora = datetime.now().strftime("%d/%m/%Y  %H:%M")
        print(f"  {ahora}")
        print(SEP)
        print("  1. Ver inventario")
        print("  2. Registrar venta")
        print("  3. Ver libreta de fiao")
        print("  4. Ver gráfico de ventas")
        # CAMBIÓ
        print("  5. Generar reporte")
        print("  6. Salir")
        print(SEP)

        try:
            opcion = input("  Elige una opción: ").strip()
            if   opcion == "1": mostrar_inventario()
            elif opcion == "2": registrar_venta()
            elif opcion == "3": mostrar_libreta()
            elif opcion == "4": ver_grafico_ventas()
            # CAMBIÓ
            elif opcion == "5": generar_reporte()
            elif opcion == "6":
                guardar_inventario()
                guardar_libreta()
                print("\n¡Hasta mañana, Don Fello!")
                break
            else:
                # CAMBIÓ
                print(
                    "  Opción no válida. Elige del 1 al 6."
                )
        except Exception as e:
            print(f"  Ocurrió un error inesperado: {e}")
            print("  El programa continúa.")

if __name__ == "__main__":
    main()
