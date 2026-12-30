# Capítulo 3 — Variables: gavetas con etiqueta

Aquí la app de Don Fello calcula una cuenta real con ITBIS, usando variables de varios tipos.

## Punto de partida de este capítulo

Esta rama es el punto de partida del capítulo 3. Trae lo que ya hiciste antes y los archivos nuevos del capítulo, vacíos, para que los escribas.

| Archivo | Estado |
|---|---|
| `colmado.py` | versión 0.2 de la app de Don Fello (lo que dejaste al terminar el capítulo 2); en este capítulo la conviertes en la 0.3 |
| `hola_mundo.py` | completo (capítulo 1). Tu primer programa: imprime `¡Hola, mundo!`. |

**Lo que vas a construir:** en `colmado.py`, la versión 0.3: calcula subtotal, ITBIS (18 %) y total de unas compras y las imprime como un ticket.

## Cómo ejecutarlo

```
python colmado.py
```

## Cosas técnicas que conviene saber

- **Una variable es una etiqueta, no una caja.** `precio = 42` no guarda el número «dentro» del nombre: pone el nombre `precio` apuntando al valor 42. Por eso puedes reasignarla (`precio = 45`).
- **Tipos básicos:** `int` (enteros), `float` (decimales), `str` (texto) y `bool` (`True`/`False`). Con `type(x)` ves de qué tipo es `x`.
- **Los decimales son aproximados.** En el REPL prueba `0.1 + 0.2`: da `0.30000000000000004`. No es un error de Python: los `float` se guardan en binario y algunos decimales no caben exactos. Para mostrar dinero, se da formato al imprimir.
- **`/` siempre devuelve `float`**, aunque la división sea exacta: `6 / 2` da `3.0`. Por eso, en el reto del promedio, el resultado es `float`.
- **f-strings.** `f"Total: {total}"` mete el valor de la variable dentro del texto. Las llaves aceptan formato: `{total:.2f}` muestra dos decimales.
- **Conversiones:** `int("5")`, `float("3.5")` y `str(10)` cambian de tipo. Si el texto no se puede convertir, Python da un error.
