# ==============================
# colmado.py — versión 0.4
# App del Colmado Don Fello
# Capítulo 4: Entrada y salida — cuenta con vuelto
# ==============================

# --- Precios fijos (pesos dominicanos) ---
precio_arroz  = 42.0    # por libra
precio_leche  = 85.0    # por litro
precio_aceite = 120.0   # por litro

# --- Encabezado ---
separador = "=" * 36
print(separador)
print("        Colmado Don Fello")
print("        El colmado del barrio")
print(separador)

# --- Pedir cantidades al cliente ---
print("\n¿Qué va a llevar hoy?\n")
libras_arroz  = int(input("  Arroz (libras): "))
litros_leche  = int(input("  Leche (litros): "))
litros_aceite = int(input("  Aceite (litros): "))

# --- Cálculo de subtotales ---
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

# --- Vuelto ---
pago   = float(input(f"\n¿Con cuánto paga? RD$ "))
vuelto = pago - total

print(separador)
print(f"  Pago recibido:     {pago:.2f} pesos")
print(f"  Vuelto:            {vuelto:.2f} pesos")
print(separador)
print("\n¡Gracias por su compra! Que le vaya bien.")
