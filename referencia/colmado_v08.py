# ==============================
# colmado.py — versión 0.8
# App del Colmado Don Fello
# Capítulo 8: Diccionarios — inventario y fiao
# ==============================

LIMITE_FIAO = 500.0

# --- Inventario: diccionario anidado ---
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

# --- Libreta de fiao: {nombre: deuda} ---
libreta_fiao = {
    "Juan Pérez": 150.0,
    "Rosa Marte": 80.0,
}

separador = "=" * 42

def mostrar_inventario():
    print(
        f"\n  {'Producto':18} {'Precio':>9} "
        f"{'Stock':>7}"
    )
    print("  " + "-" * 38)
    for nombre, datos in inventario.items():
        print(
            f"  {nombre:18} "
            f"{datos['precio']:>8.2f}  "
            f"{datos['stock']:>5} {datos['unidad']}"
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

# ── Menú principal ──────────────────────────────
while True:
    print(f"\n{separador}")
    print("           Colmado Don Fello")
    print(separador)
    print("  1. Ver inventario")
    print("  2. Registrar venta")
    print("  3. Ver libreta de fiao")
    print("  4. Salir")
    print(separador)
    opcion = input("  Elige una opción: ").strip()

    # ── Opción 1: Inventario ─────────────────────────
    if opcion == "1":
        mostrar_inventario()

    # ── Opción 2: Registrar venta ────────────────────
    elif opcion == "2":
        mostrar_inventario()
        nombre_p = input(
            "\n  ¿Qué producto? "
        ).strip().capitalize()

        if nombre_p not in inventario:
            print(
                f"  '{nombre_p}' no está en el "
                f"inventario."
            )
        else:
            datos_p  = inventario[nombre_p]
            cantidad = int(input(
                f"  Cantidad ({datos_p['unidad']}): "
            ))

            if cantidad > datos_p["stock"]:
                print(
                    "  Stock insuficiente (hay "
                    f"{datos_p['stock']} "
                    f"{datos_p['unidad']})."
                )
            else:
                subtotal = datos_p["precio"] * cantidad
                itbis    = subtotal * 0.18
                total    = subtotal + itbis

                print(
                    f"\n  {cantidad} "
                    f"{datos_p['unidad']} de {nombre_p}"
                )
                print(
                    f"  Subtotal: {subtotal:.2f} pesos"
                )
                print(f"  ITBIS:    {itbis:.2f} pesos")
                print(f"  TOTAL:    {total:.2f} pesos")

                pago = float(input(
                    "  ¿Con cuánto paga? RD$ "
                ))

                if pago >= total:
                    datos_p["stock"] -= cantidad
                    print(
                        f"  Vuelto: {pago - total:.2f} "
                        "pesos. ¡Gracias!"
                    )
                else:
                    faltante = total - pago
                    print(
                        f"  Faltan {faltante:.2f} "
                        "pesos."
                    )
                    resp = input(
                        "  ¿Fiar el resto? (s/n): "
                    ).lower()

                    if resp == "s":
                        nombre_c   = input(
                            "  Nombre del cliente: "
                        ).strip().title()
                        deuda_prev = libreta_fiao.get(
                            nombre_c, 0.0)
                        nueva_deuda = (
                            deuda_prev + faltante)

                        if nueva_deuda <= LIMITE_FIAO:
                            libreta_fiao[nombre_c] = (
                                nueva_deuda)
                            datos_p["stock"] -= cantidad
                            print(
                                "  Deuda de "
                                f"{nombre_c}: "
                                f"{nueva_deuda:.2f} "
                                "pesos. ¡Gracias!"
                            )
                        else:
                            print(
                                "  No se puede fiar. "
                                "Deuda llegaría a "
                                f"{nueva_deuda:.2f} "
                                "pesos."
                            )
                    else:
                        print("  Venta cancelada.")

    # ── Opción 3: Libreta de fiao ────────────────────
    elif opcion == "3":
        mostrar_libreta()

    # ── Opción 4: Salir ──────────────────────────────
    elif opcion == "4":
        print("\n¡Hasta mañana, Don Fello!")
        break

    else:
        print("  Opción no válida. Elige 1, 2, 3 o 4.")
