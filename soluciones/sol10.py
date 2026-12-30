# Reto cap. 10: pedir_si_no con while True
def pedir_si_no(mensaje):
    """Repite hasta que escriba s o n."""
    while True:
        r = input(mensaje).strip().lower()
        if r == "s" or r == "n":
            return r == "s"     # True si escribió s
        print("  Escribe s o n.")


if pedir_si_no("¿Fiar el resto? (s/n): "):
    print("Se anotó en la libreta.")
else:
    print("No se fía.")
