# ==============================
# colmado.py — versión 0.5
# App del Colmado Don Fello
# Capítulo 5: Condicionales — validar pago y fiao
# ==============================

LIMITE_FIAO = 500.0   # deuda máxima permitida en pesos

# --- Precios fijos (pesos dominicanos) ---
precio_arroz  = 42.0
precio_leche  = 85.0
precio_aceite = 120.0

# --- Encabezado ---
separador = "=" * 36
print(separador)
print("        Colmado Don Fello")
print("        El colmado del barrio")
print(separador)

# --- Pedir cantidades ---
print("\n¿Qué va a llevar hoy?\n")
libras_arroz  = int(input("  Arroz (libras): "))
litros_leche  = int(input("  Leche (litros): "))
litros_aceite = int(input("  Aceite (litros): "))

# --- Cálculo ---
subtotal_arroz  = precio_arroz  * libras_arroz
subtotal_leche  = precio_leche  * litros_leche
subtotal_aceite = precio_aceite * litros_aceite

subtotal = (
    subtotal_arroz + subtotal_leche + subtotal_aceite)
itbis    = subtotal * 0.18
total    = subtotal + itbis

# --- Ticket ---
print(f"\n{separador}")
print(
    f"  Arroz    {libras_arroz} lb  x "
    f"{precio_arroz:.2f} = {subtotal_arroz:.2f} pesos"
)
print(
    f"  Leche    {litros_leche} L   x "
    f"{precio_leche:.2f} = {subtotal_leche:.2f} pesos"
)
print(
    f"  Aceite   {litros_aceite} L   x "
    f"{precio_aceite:.2f} = {subtotal_aceite:.2f} "
    f"pesos"
)
print("-" * 36)
print(f"  Subtotal:          {subtotal:.2f} pesos")
print(f"  ITBIS (18%):       {itbis:.2f} pesos")
print(f"  TOTAL:             {total:.2f} pesos")
print(separador)

# --- Validar pago ---
pago = float(input(f"\n¿Con cuánto paga? RD$ "))

if pago >= total:
    # Pago suficiente: calcular vuelto
    vuelto = pago - total
    print(separador)
    print(f"  Pago recibido:     {pago:.2f} pesos")
    print(f"  Vuelto:            {vuelto:.2f} pesos")
    print(separador)
    print(
        "\n¡Gracias por su compra! Que le vaya bien."
    )

else:
    # Pago insuficiente: ofrecer fiar
    faltante = total - pago
    print(
        f"\nPago insuficiente. Faltan {faltante:.2f} "
        f"pesos."
    )

    respuesta = input(
        "¿Quiere fiar el resto? (s/n): "
    ).lower()

    if respuesta == "s":
        nombre_cliente = input("¿Nombre del cliente? ")
        deuda_actual   = float(input(
            f"¿Cuánto debe {nombre_cliente} "
            f"actualmente? RD$ "
        ))
        nueva_deuda    = deuda_actual + faltante

        if nueva_deuda <= LIMITE_FIAO:
            print(separador)
            print(
                f"  OK. Se le anotan {faltante:.2f} "
                f"pesos a {nombre_cliente}."
            )
            print(
                f"  Deuda anterior:  "
                f"{deuda_actual:.2f} pesos"
            )
            print(
                f"  Nueva deuda:     "
                f"{nueva_deuda:.2f} pesos"
            )
            print(separador)
            print(
                f"\n¡Que le aproveche, "
                f"{nombre_cliente}!"
            )
        else:
            print(separador)
            print(f"  Lo sentimos, {nombre_cliente}.")
            print(
                f"  Su deuda llegaría a "
                f"{nueva_deuda:.2f} pesos,"
            )
            print(
                f"  por encima del límite de "
                f"{LIMITE_FIAO:.2f} pesos."
            )
            print(
                "  No se puede procesar la venta a "
                "crédito."
            )
            print(separador)
    else:
        print(
            "\nEntendido. No se puede procesar la "
            "venta."
        )
        print("¡Hasta la próxima!")
