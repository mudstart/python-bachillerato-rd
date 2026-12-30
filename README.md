# Capítulo 7 — Listas y tuplas: colecciones de valores

El inventario y la libreta de fiao dejan de ser variables sueltas y pasan a ser listas.

## Punto de partida de este capítulo

Esta rama es el punto de partida del capítulo 7. Trae lo que ya hiciste antes y los archivos nuevos del capítulo, vacíos, para que los escribas.

| Archivo | Estado |
|---|---|
| `colmado.py` | versión 0.6 de la app de Don Fello (lo que dejaste al terminar el capítulo 6); en este capítulo la conviertes en la 0.7 |
| `hola_mundo.py` | completo (capítulo 1). Tu primer programa: imprime `¡Hola, mundo!`. |

**Lo que vas a construir:** en `colmado.py`, la versión 0.7: menú de cuatro opciones (ver inventario, registrar venta, ver libreta, salir) con listas.

## Cómo ejecutarlo

```
python colmado.py
```

## Cosas técnicas que conviene saber

- **El primer elemento es el 0.** En `[10, 20, 30]`, `lista[0]` es 10 y `lista[-1]` es el último. Pedir una posición que no existe da `IndexError`.
- **Las listas se pueden cambiar; las tuplas no.** `append`, `remove` y `lista[0] = 5` modifican una lista. Una tupla `(1, 2)` es fija. Una tupla de **un solo elemento** necesita la coma: `(5,)`; `(5)` es solo el número 5 entre paréntesis.
- **Copiar una lista no es `lista2 = lista1`.** Eso crea **dos nombres para la misma lista**: si cambias una, cambia la otra. Para una copia independiente usa `lista1.copy()`.
- **`enumerate()`** da la posición y el valor a la vez en un `for`; la app lo usa para numerar los productos.
- **Listas paralelas.** Esta versión guarda nombres y precios en dos listas separadas y las une por la posición. Funciona, pero es frágil: si borras un precio y no su producto, quedan desalineadas. Fíjate en esa dificultad.
