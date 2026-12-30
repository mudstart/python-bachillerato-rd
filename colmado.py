# ==============================
# colmado.py — versión 0.9
# App del Colmado Don Fello
# Capítulo 9: Funciones — una función por operación
# ==============================

LIMITE_FIAO = 500.0
SEP         = "=" * 42

inventario = {
    "Arroz": {"precio": 42.0, "stock": 50,
              "unidad": "lb"},
    "Leche": {"precio": 85.0, "stock": 30,
              "unidad": "L"},
    "Aceite": {"precio": 120.0, "stock": 20,
               "unidad": "L"},
    "Azúcar": {"precio": 55.0, "stock": 40,
               "unidad": "lb"},
    "Café": {"precio": 90.0, "stock": 15,
             "unidad": "lb"},
}

libreta_fiao = {
    "Juan Pérez": 150.0,
    "Rosa Marte": 80.0,
}


# ── Funciones de cálculo ─────────────────────────────

def desglosar(subtotal, tasa=0.18):
    """Calcula ITBIS y total. Devuelve (subtotal,
    itbis, total)."""
    itbis = subtotal * tasa
    return subtotal, itbis, subtotal + itbis


# ── Funciones de presentación ────────────────────────

def mostrar_inventario():
    """Imprime la tabla del inventario."""
    print(
        f"\n  {'Producto':18} {'Precio':>9} "
        f"{'Stock':>7}"
    )
    print("  " + "-" * 38)
    for nombre, d in inventario.items():
        print(
            f"  {nombre:18} {d['precio']:>8.2f}  "
            f"{d['stock']:>5} {d['unidad']}"
        )
    print("  " + "-" * 38)


def mostrar_libreta():
    """Imprime la tabla de la libreta de fiao."""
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


# ── Función de lógica de fiao ────────────────────────

def gestionar_fiao(nombre, faltante):
    """Registra o actualiza la deuda de un cliente.
    Devuelve True si se aprobó."""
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
        f"  Deuda de {nombre}: {nueva_deuda:.2f} "
        f"pesos. ¡Gracias!"
    )
    return True


# ── Función principal de venta ───────────────────────

def registrar_venta():
    """Conduce el flujo completo de una venta:
    selección, pago y fiao."""
    mostrar_inventario()
    nombre_p = input(
        "\n  ¿Qué producto? "
    ).strip().capitalize()

    if nombre_p not in inventario:
        print(
            f"  '{nombre_p}' no está en el inventario."
        )
        return

    d        = inventario[nombre_p]
    cantidad = int(input(
        f"  Cantidad ({d['unidad']}): "
    ))

    if cantidad > d["stock"]:
        print(
            f"  Stock insuficiente (hay {d['stock']} "
            f"{d['unidad']})."
        )
        return

    sub, itbis, total = desglosar(
        d["precio"] * cantidad)

    print(
        f"\n  {cantidad} {d['unidad']} de {nombre_p}"
    )
    print(f"  Subtotal: {sub:.2f} pesos")
    print(f"  ITBIS:    {itbis:.2f} pesos")
    print(f"  TOTAL:    {total:.2f} pesos")

    pago = float(input("  ¿Con cuánto paga? RD$ "))

    if pago >= total:
        inventario[nombre_p]["stock"] -= cantidad
        print(
            f"  Vuelto: {pago - total:.2f} pesos. "
            f"¡Gracias!"
        )
    else:
        faltante = total - pago
        print(f"  Faltan {faltante:.2f} pesos.")
        resp = input(
            "  ¿Fiar el resto? (s/n): "
        ).lower()
        if resp == "s":
            nombre_c = input(
                "  Nombre del cliente: "
            ).strip().title()
            if gestionar_fiao(nombre_c, faltante):
                inventario[nombre_p]["stock"] -= cantidad
        else:
            print("  Venta cancelada.")


# ── Función principal ──────────────────────────────

def main():
    """Ciclo principal del menú."""
    while True:
        print(f"\n{SEP}")
        print("           Colmado Don Fello")
        print(SEP)
        print("  1. Ver inventario")
        print("  2. Registrar venta")
        print("  3. Ver libreta de fiao")
        print("  4. Salir")
        print(SEP)
        opcion = input("  Elige una opción: ").strip()

        if   opcion == "1": mostrar_inventario()
        elif opcion == "2": registrar_venta()
        elif opcion == "3": mostrar_libreta()
        elif opcion == "4":
            print("\n¡Hasta mañana, Don Fello!")
            break
        else:
            print(
                "  Opción no válida. Elige 1, 2, 3 o "
                "4."
            )


# ── Punto de entrada ──────────────────────────────
if __name__ == "__main__":
    main()
