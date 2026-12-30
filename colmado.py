# ==============================
# colmado.py — versión 0.6
# App del Colmado Don Fello
# Capítulo 6: Ciclos — clientes todo el día
# ==============================

LIMITE_FIAO  = 500.0

precio_arroz  = 42.0
precio_leche  = 85.0
precio_aceite = 120.0

separador = "=" * 36

# Acumuladores del día
ventas_totales    = 0.0
clientes_atendidos = 0

print(separador)
print("        Colmado Don Fello")
print("    Sistema de ventas — Día abierto")
print(separador)

# ── Ciclo principal: un cliente por vuelta ───────────
while True:
    print(
        f"\n--- Cliente #{clientes_atendidos + 1} ---"
    )

    # Pedir cantidades
    libras_arroz  = int(input("  Arroz (libras):  "))
    litros_leche  = int(input("  Leche (litros):  "))
    litros_aceite = int(input("  Aceite (litros): "))

    # Calcular
    subtotal_arroz  = precio_arroz  * libras_arroz
    subtotal_leche  = precio_leche  * litros_leche
    subtotal_aceite = precio_aceite * litros_aceite
    subtotal = (subtotal_arroz + subtotal_leche
                + subtotal_aceite)
    itbis    = subtotal * 0.18
    total    = subtotal + itbis

    # Ticket
    print(f"\n{separador}")
    print(
        f"  Arroz    {libras_arroz} lb  x "
        f"{precio_arroz:.2f} = {subtotal_arroz:.2f}"
    )
    print(
        f"  Leche    {litros_leche} L   x "
        f"{precio_leche:.2f} = {subtotal_leche:.2f}"
    )
    print(
        f"  Aceite   {litros_aceite} L   x "
        f"{precio_aceite:.2f} = {subtotal_aceite:.2f}"
    )
    print("-" * 36)
    print(f"  Subtotal:   {subtotal:.2f} pesos")
    print(f"  ITBIS 18%:  {itbis:.2f} pesos")
    print(f"  TOTAL:      {total:.2f} pesos")
    print(separador)

    # Validar pago
    pago = float(input(f"\n¿Con cuánto paga? RD$ "))

    if pago >= total:
        vuelto = pago - total
        print(f"  Vuelto: {vuelto:.2f} pesos")
        ventas_totales += total
        clientes_atendidos += 1
        print("¡Gracias! Que le vaya bien.")
    else:
        faltante = total - pago
        print(
            f"\nPago insuficiente. Faltan "
            f"{faltante:.2f} pesos."
        )
        resp = input(
            "¿Quiere fiar el resto? (s/n): "
        ).lower()

        if resp == "s":
            nombre   = input("¿Nombre del cliente? ")
            deuda    = float(input(
                f"¿Deuda actual de {nombre}? RD$ "
            ))
            if deuda + faltante <= LIMITE_FIAO:
                print(
                    f"  OK. Se anotan {faltante:.2f} "
                    f"pesos a {nombre}."
                )
                ventas_totales += total
                clientes_atendidos += 1
            else:
                print(
                    "  No se puede fiar. Deuda "
                    f"superaría {LIMITE_FIAO:.2f} "
                    "pesos."
                )
        else:
            print("  Venta cancelada.")

    # ¿Otro cliente?
    continuar = input(
        "\n¿Hay otro cliente? (s/n): "
    ).lower()
    if continuar != "s":
        break

# ── Resumen del día ──────────────────────────────
print(f"\n{separador}")
print("        RESUMEN DEL DÍA")
print(separador)
print(f"  Clientes atendidos: {clientes_atendidos}")
print(
    f"  Total en ventas:    RD$ {ventas_totales:.2f}"
)

if clientes_atendidos > 0:
    promedio = ventas_totales / clientes_atendidos
    print(
        f"  Promedio por cliente: RD$ {promedio:.2f}"
    )

print(separador)
print("¡Hasta mañana, Don Fello!")
