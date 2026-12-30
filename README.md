# Capítulo 8 — Diccionarios: busca por nombre, no por número

El inventario y la libreta de fiao pasan a ser diccionarios: cada producto lleva su precio y su stock adentro.

## Punto de partida de este capítulo

Esta rama es el punto de partida del capítulo 8. Trae lo que ya hiciste antes y los archivos nuevos del capítulo, vacíos, para que los escribas.

| Archivo | Estado |
|---|---|
| `colmado.py` | versión 0.7 de la app de Don Fello (lo que dejaste al terminar el capítulo 7); en este capítulo la conviertes en la 0.8 |
| `hola_mundo.py` | completo (capítulo 1). Tu primer programa: imprime `¡Hola, mundo!`. |

**Lo que vas a construir:** en `colmado.py`, la versión 0.8: inventario y libreta como diccionarios. Aparecen `def` y `return`.

## Cómo ejecutarlo

```
python colmado.py
```

## Cosas técnicas que conviene saber

- **Un diccionario relaciona claves con valores:** `{"Arroz": 42.0}`. Se busca por la clave, no por una posición: `precios["Arroz"]`.
- **Las claves no se repiten.** Si asignas dos veces la misma clave, queda el último valor.
- **Pedir una clave que no existe da `KeyError`.** La alternativa segura es `.get("Pan", 0)`, que devuelve el valor por defecto en lugar de fallar. También puedes preguntar antes con `"Pan" in precios`.
- **Recorrer un diccionario:** `.keys()` da las claves, `.values()` los valores y `.items()` los dos a la vez: `for producto, precio in precios.items():`.
- **Diccionarios dentro de diccionarios.** Cada producto es un diccionario con `precio`, `stock` y `unidad`: `inventario["Arroz"]["stock"]`.
- **Contar con un diccionario** (reto de las vocales): la clave es lo que cuentas y el valor es cuántas veces va. `conteo[letra] += 1` suma una aparición.
