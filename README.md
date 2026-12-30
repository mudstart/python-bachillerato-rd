# Capítulo 13 — Gráficos con datos dominicanos

Este capítulo usa por primera vez una **librería externa**: `matplotlib`. A diferencia de los módulos del capítulo anterior, esta no viene con Python.

## Punto de partida de este capítulo

Esta rama es el punto de partida del capítulo 13. Trae lo que ya hiciste antes y los archivos nuevos del capítulo, vacíos, para que los escribas.

| Archivo | Estado |
|---|---|
| `colmado.py` | versión 0.12 de la app de Don Fello (lo que dejaste al terminar el capítulo 12); en este capítulo la conviertes en la 0.13 |
| `hola_mundo.py` | completo (capítulo 1). Tu primer programa: imprime `¡Hola, mundo!`. |
| `demo_turtle.py` | completo (capítulo 12). Dibuja una bandera dominicana simplificada con `turtle`. |
| `pib_rd.py` | vacío: lo escribes en este capítulo. Gráfico de líneas del crecimiento del PIB dominicano. |
| `turismo_rd.py` | vacío: lo escribes en este capítulo. Gráfico de barras de llegadas de turistas; en rojo, los años de menos de 4 millones. |
| `poblacion_regiones.py` | vacío: lo escribes en este capítulo. Gráfico de población por región (X Censo Nacional, ONE 2022). |

**Lo que vas a construir:** en `colmado.py`, la versión 0.13: nueva opción **4. Ver gráfico de ventas** (barras con el total vendido por día). La salida pasa a ser la opción 5.

## 1. Instalar matplotlib

Abre la terminal (no el REPL de Python) y escribe:

```
python -m pip install matplotlib
```

Solo hace falta **una vez**. Verás `Successfully installed matplotlib-...` al terminar.

**Por qué `python -m pip` y no solo `pip`:** así la librería se instala en el **mismo Python** que usas para ejecutar tus programas. Si tienes varios Pythons en la computadora, un `pip` suelto puede instalarla en otro y después `import matplotlib` falla con `ModuleNotFoundError`.

**De dónde viene:** `pip` descarga las librerías de **PyPI** (<https://pypi.org>), el repositorio oficial de paquetes de Python.

## 2. Ejecutar

```
python turismo_rd.py
python colmado.py
```

## Cosas técnicas que conviene saber

- **`import matplotlib.pyplot as plt`.** `pyplot` es la parte de la librería que dibuja; `as plt` le pone un apodo corto. Después se usa `plt.bar(...)`, `plt.plot(...)`, `plt.pie(...)`.
- **`plt.show()` abre una ventana y detiene el programa** hasta que la cierres.
- **`plt.savefig("nombre.png")` guarda la imagen** y debe llamarse **antes** de `plt.show()`; si no, guarda una imagen en blanco. La app guarda `ventas_grafico.png` junto al programa.
- **`matplotlib` es opcional en la app.** Si no está instalada, la opción 4 avisa con un mensaje y no se cae; el resto funciona igual.
- **Si no hay ventas**, el gráfico avisa que no hay datos. Primero registra alguna venta (opción 2), que se guarda en `ventas.csv`.
- **Las fechas llevan el año** (`29/12/26`) para que dos días con el mismo día y mes de años distintos no se mezclen.
- **Un gráfico engaña si mezcla unidades.** En el reto de la torta se usa el valor en **pesos** (existencias × precio) y no las existencias, porque sumar libras con litros no da una cantidad con sentido.
