# ==============================
# colmado.py — versión 0.3
# App del Colmado Don Fello
# Capítulo 3: Variables y tipos — calcular una cuenta
# ==============================

# --- Productos y precios (pesos dominicanos) ---
precio_arroz  = 42      # por libra
precio_leche  = 85      # por litro
precio_aceite = 120     # por litro

# --- Cantidades pedidas por el cliente ---
libras_arroz   = 5
litros_leche   = 2
litros_aceite  = 1
# --- Cálculo de subtotales ---
subtotal_arroz  = precio_arroz  * libras_arroz
subtotal_leche  = precio_leche  * litros_leche
subtotal_aceite = precio_aceite * litros_aceite
subtotal = (
    subtotal_arroz + subtotal_leche + subtotal_aceite)
itbis    = subtotal * 0.18
total    = subtotal + itbis
# --- Impresión del ticket ---
separador = "=" * 36

print(separador)
print("        Colmado Don Fello")
print("        El colmado del barrio")
print(separador)
print(
    f"Arroz    {libras_arroz} lb  x {precio_arroz} "
    f"pesos = {subtotal_arroz} pesos"
)
print(
    f"Leche    {litros_leche} L   x {precio_leche} "
    f"pesos = {subtotal_leche} pesos"
)
print(
    f"Aceite   {litros_aceite} L   x {precio_aceite} "
    f"pesos = {subtotal_aceite} pesos"
)
print("-" * 36)
print(f"Subtotal:              {subtotal} pesos")
print(f"ITBIS (18%):           {itbis} pesos")
print(f"TOTAL:                 {total} pesos")
print(separador)
