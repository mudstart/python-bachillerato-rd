# Capítulo 5 — Condicionales: if, else y elif

Ahora la app toma decisiones: valida el pago y maneja la libreta de fiao.

## Punto de partida de este capítulo

Esta rama es el punto de partida del capítulo 5. Trae lo que ya hiciste antes y los archivos nuevos del capítulo, vacíos, para que los escribas.

| Archivo | Estado |
|---|---|
| `colmado.py` | versión 0.4 de la app de Don Fello (lo que dejaste al terminar el capítulo 4); en este capítulo la conviertes en la 0.5 |
| `hola_mundo.py` | completo (capítulo 1). Tu primer programa: imprime `¡Hola, mundo!`. |

**Lo que vas a construir:** en `colmado.py`, la versión 0.5: si el pago alcanza muestra el vuelto; si no, pregunta si el cliente quiere fiar y revisa que su deuda no pase del límite.

## Cómo ejecutarlo

```
python colmado.py
```

Prueba los tres caminos: paga de más, paga justo y paga de menos (para ver el fiao).

## Cosas técnicas que conviene saber

- **La indentación es sintaxis.** En Python, las líneas que van dentro de un `if` se escriben con **4 espacios** más a la derecha. No es decoración: si la indentación está mal, el programa falla con `IndentationError` o, peor, hace otra cosa. No mezcles tabuladores y espacios.
- **`=` guarda, `==` compara.** `x = 5` asigna; `x == 5` pregunta si son iguales.
- **`if` / `elif` / `else`** se revisan en orden y **solo entra una rama**: la primera cuya condición sea cierta. Por eso el orden importa. En el reto de clasificar, 30 km por galón cae en «normal» porque la condición usa `<=`.
- **Operadores lógicos:** `and` (las dos condiciones), `or` (al menos una) y `not` (invierte).
- **Texto que escribe el usuario:** `.strip()` quita espacios sobrantes y `.lower()` pasa a minúsculas. Con eso `" S "` y `"s"` valen lo mismo.
- **Decimales y comparaciones.** Un consumo de 19.99 se imprime como `20.0` con un decimal, pero se clasifica por debajo de 20. Lo que ves impreso no es siempre el número exacto.
