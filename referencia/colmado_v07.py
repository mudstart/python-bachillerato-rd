# ==============================
# colmado.py — versión 0.7
# App del Colmado Don Fello
# Capítulo 7: Listas — inventario y libreta de fiao
# ==============================

LIMITE_FIAO = 500.0

# --- Inventario: listas paralelas ---
productos = ["Arroz", "Leche", "Aceite", "Azúcar",
             "Café"]
precios   = [42.0, 85.0, 120.0, 55.0, 90.0]
# (en el capítulo 8 será un diccionario)

# --- Libreta de fiao: listas paralelas ---
clientes_fiados = ["Juan Pérez",   "Rosa Marte"]
deudas_fiao     = [150.0,          80.0]

separador = "=" * 40

# ── Menú principal ──────────────────────────────
while True:
    print(f"\n{separador}")
    print("         Colmado Don Fello")
    print(separador)
    print("  1. Ver inventario")
    print("  2. Registrar venta")
    print("  3. Ver libreta de fiao")
    print("  4. Salir")
    print(separador)
    opcion = input("  Elige una opción: ")

    # ── Opción 1: Inventario ─────────────────────────
    if opcion == "1":
        print(f"\n{'Producto':20} {'Precio':>10}")
        print("-" * 32)
        for i, producto in enumerate(productos):
            print(
                f"  {i+1}. {producto:17} "
                f"{precios[i]:>8.2f} pesos"
            )
        print("-" * 32)

    # ── Opción 2: Registrar venta ────────────────────
    elif opcion == "2":
        print("\nProductos disponibles:")
        for i, p in enumerate(productos):
            print(f"  {i+1}. {p}")

        idx = int(input(
            "\n¿Cuál producto? (número): "
        )) - 1

        if idx < 0 or idx >= len(productos):
            print("  Número inválido.")
        else:
            nombre_p  = productos[idx]
            precio_p  = precios[idx]
            cantidad  = int(input(
                f"  Cantidad de {nombre_p}: "
            ))
            subtotal  = precio_p * cantidad
            itbis     = subtotal * 0.18
            total     = subtotal + itbis

            print(
                f"\n  {cantidad} {nombre_p} = "
                f"{subtotal:.2f} pesos"
            )
            print(f"  ITBIS (18%): {itbis:.2f} pesos")
            print(f"  TOTAL: {total:.2f} pesos")

            pago = float(input(
                "  ¿Con cuánto paga? RD$ "
            ))
            if pago >= total:
                print(
                    f"  Vuelto: {pago - total:.2f} "
                    f"pesos. ¡Gracias!"
                )
            else:
                faltante = total - pago
                print(
                    f"  Faltan {faltante:.2f} pesos."
                )
                resp = input(
                    "  ¿Fiar el resto? (s/n): "
                ).lower()
                if resp == "s":
                    nombre_c = input(
                        "  Nombre del cliente: "
                    )
                    if nombre_c in clientes_fiados:
                        idx_c = clientes_fiados.index(
                            nombre_c)
                        nueva_deuda = deudas_fiao[idx_c]
                        nueva_deuda += faltante
                        if nueva_deuda <= LIMITE_FIAO:
                            deudas_fiao[idx_c] = (
                                nueva_deuda)
                            print(
                                "  Deuda actualizada: "
                                f"{nueva_deuda:.2f} "
                                "pesos."
                            )
                        else:
                            print(
                                "  Límite superado. No "
                                "se puede fiar."
                            )
                    else:
                        nueva_deuda = faltante
                        if nueva_deuda <= LIMITE_FIAO:
                            clientes_fiados.append(
                                nombre_c)
                            deudas_fiao.append(
                                nueva_deuda)
                            print(
                                f"  {nombre_c} agregado "
                                "a la libreta: "
                                f"{nueva_deuda:.2f} "
                                "pesos."
                            )
                        else:
                            print(
                                "  No se puede fiar "
                                "ese monto."
                            )

    # ── Opción 3: Libreta de fiao ────────────────────
    elif opcion == "3":
        if len(clientes_fiados) == 0:
            print(
                "\n  La libreta está vacía. ¡Qué bien!"
            )
        else:
            print(f"\n{'Cliente':25} {'Deuda':>10}")
            print("-" * 37)
            for i, cliente in enumerate(
                clientes_fiados):
                print(
                    f"  {cliente:23} "
                    f" {deudas_fiao[i]:>8.2f} pesos"
                )
            print("-" * 37)
            print(
                f"  Total fiado: {sum(deudas_fiao):.2f} "
                "pesos"
            )

    # ── Opción 4: Salir ──────────────────────────────
    elif opcion == "4":
        print("\n¡Hasta mañana, Don Fello!")
        break

    else:
        print("  Opción no válida. Elige 1, 2, 3 o 4.")
