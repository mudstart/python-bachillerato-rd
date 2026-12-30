# ==============================
# plantilla_proyecto.py — esqueleto para el proyecto final
# Capítulo 15: Proyecto final
#
# INSTRUCCIONES:
# 1. Guarda este archivo con el nombre de tu app.
# 2. Reemplaza los comentarios TODO con tu código.
# 3. Agrega las funciones que necesite tu lógica de negocio.
# ==============================

import csv
import math
from datetime import datetime
from pathlib import Path

# ── Constantes ──────────────────────────────
# TODO: define aquí las constantes de tu app
# Ejemplo:
#   LIMITE = 100
#   TASA   = 0.18
SEP        = "=" * 42
DIRECTORIO = Path(__file__).parent

# ── Archivos de datos ──────────────────────────────
# TODO: define las rutas de tus archivos CSV
ARCHIVO_DATOS = DIRECTORIO / "datos.csv"


# ── Estructura de datos principal ─────────────────────────
# Mantén datos como diccionario (requisito 5). Varias notas
# por estudiante: usa su matrícula como clave y una lista de
# notas como valor; adapta la carga, el guardado y el gráfico
# (por ejemplo, muestra el promedio).
datos = {}


# ── Persistencia: cargar ──────────────────────────────

def cargar_datos():
    """Carga datos.csv al arrancar. Si no existe, inicia
    vacío."""
    global datos
    try:
        with open(ARCHIVO_DATOS, "r", newline="",
                  encoding="utf-8") as f:
            lector = csv.reader(f)
            # TODO: cambia la cabecera por tus campos
            cabecera = next(lector, None)
            if cabecera not in (None, ["nombre", "nota"]):
                print(f"  {ARCHIVO_DATOS.name} debe empezar "
                      f"con: nombre,nota. Corrígelo.")
                raise SystemExit   # no se guarda nada
            for n, fila in enumerate(lector, start=2):
                try:
                    # TODO: tus campos
                    clave, texto = fila
                    valor = float(texto)
                    if not 0 <= valor <= 100:   # rango
                        raise ValueError
                    valor = round(valor, 2)   # 2 decimales
                except ValueError:
                    print(f"  Fila {n} dañada en "
                          f"{ARCHIVO_DATOS.name}: {fila}")
                    print("  Corrígela y abre la app.")
                    raise SystemExit   # no se guarda nada
                if clave in datos:     # la clave es única
                    print(f"  Fila {n}: '{clave}' está "
                          f"repetido. Déjalo una sola vez.")
                    raise SystemExit
                datos[clave] = valor
        print(f"  Datos cargados ({len(datos)} registros).")
    except FileNotFoundError:
        datos = {}
        print("  Iniciando con datos vacíos.")


# ── Persistencia: guardar ──────────────────────────────

def guardar_datos():
    """Guarda datos.csv al salir."""
    with open(ARCHIVO_DATOS, "w", newline="",
              encoding="utf-8") as f:
        escritor = csv.writer(f)
        # TODO: cambia la cabecera por tus campos
        escritor.writerow(["nombre", "nota"])
        for clave, valor in datos.items():
            escritor.writerow([clave, f"{valor:g}"])
    print("  Datos guardados.")


# ── Funciones de entrada robusta ──────────────────────────

def pedir_entero(mensaje, minimo=None, maximo=None):
    """Pide un entero hasta recibir uno válido."""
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
    """Pide un float hasta recibir uno válido."""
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


# ── Funciones de tu app ──────────────────────────────
# TODO: agrega aquí las funciones de tu lógica de negocio
# Cada acción del menú debe tener su propia función.

def opcion_1():
    """TODO: implementa la primera opción del menú."""
    print("\n  (Opción 1 — pendiente de implementar)")


def opcion_2():
    """TODO: implementa la segunda opción del menú."""
    print("\n  (Opción 2 — pendiente de implementar)")


def opcion_3():
    """TODO: implementa la tercera opción del menú."""
    print("\n  (Opción 3 — pendiente de implementar)")


def opcion_4():
    """TODO: implementa la cuarta opción del menú."""
    print("\n  (Opción 4 — pendiente de implementar)")


# ── Gráfico ──────────────────────────────
# TODO: implementa un gráfico relevante para tu app

def ver_grafico():
    """Genera y muestra el gráfico principal de la app."""
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("\n  matplotlib no está instalado.")
        print("  Ejecuta: python -m pip install matplotlib")
        return

    if not datos:
        print("\n  No hay datos para graficar todavía.")
        return

    # TODO: reemplaza con tu propia visualización
    etiquetas = list(datos.keys())
    valores   = list(datos.values())

    plt.figure(figsize=(8, 4))
    plt.bar(etiquetas, valores, color="#002D62")
    plt.title("TODO: título de tu gráfico")
    plt.xlabel("TODO: eje X")
    plt.ylabel("TODO: eje Y")
    plt.tight_layout()
    plt.savefig(DIRECTORIO / "grafico.png", dpi=150)
    plt.show()


# ── Menú principal ──────────────────────────────

def main():
    """Ciclo principal del menú."""
    print(f"\n{SEP}")
    print("   TODO: nombre de tu app")
    print(
        f"   {datetime.now().strftime('%d/%m/%Y  %H:%M')}"
    )
    print(SEP)
    cargar_datos()

    while True:
        print(f"\n{SEP}")
        print("   TODO: nombre de tu app")
        print(SEP)
        # TODO: reemplaza las opciones con las de tu app
        print("  1. TODO: primera opción")
        print("  2. TODO: segunda opción")
        print("  3. TODO: tercera opción")
        print("  4. TODO: cuarta opción")
        print("  5. Ver gráfico")
        print("  6. Salir")
        print(SEP)

        try:
            opcion = input("  Elige una opción: ").strip()
            if   opcion == "1": opcion_1()
            elif opcion == "2": opcion_2()
            elif opcion == "3": opcion_3()
            elif opcion == "4": opcion_4()
            elif opcion == "5": ver_grafico()
            elif opcion == "6":
                guardar_datos()
                print("\n  ¡Hasta luego!")
                break
            else:
                print("  Opción no válida.")
        except Exception as e:
            print(f"  Error inesperado: {e}")
            print("  El programa continúa.")


if __name__ == "__main__":
    main()
