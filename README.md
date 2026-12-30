# Capítulo 9 — Funciones: bloques con nombre

Cada operación de la app pasa a vivir en su propia función. El menú principal queda como un ciclo corto que solo llama funciones.

## Punto de partida de este capítulo

Esta rama es el punto de partida del capítulo 9. Trae lo que ya hiciste antes y los archivos nuevos del capítulo, vacíos, para que los escribas.

| Archivo | Estado |
|---|---|
| `colmado.py` | versión 0.8 de la app de Don Fello (lo que dejaste al terminar el capítulo 8); en este capítulo la conviertes en la 0.9 |
| `hola_mundo.py` | completo (capítulo 1). Tu primer programa: imprime `¡Hola, mundo!`. |

**Lo que vas a construir:** en `colmado.py`, la versión 0.9: seis funciones (`desglosar`, `mostrar_inventario`, `mostrar_libreta`, `gestionar_fiao`, `registrar_venta` y `main`); el menú principal solo las llama.

## Cómo ejecutarlo

```
python colmado.py
```

## Cosas técnicas que conviene saber

- **`def` define; no ejecuta.** El código de la función corre cuando la **llamas** con su nombre y paréntesis: `mostrar_inventario()`.
- **Parámetros y argumentos.** El parámetro es el nombre que usa la función por dentro (`def saludar(nombre)`); el argumento es el valor que le pasas al llamarla (`saludar("Yeyo")`).
- **`return` devuelve; `print` muestra.** Una función que solo imprime no puede usarse en un cálculo. Con `return` el resultado queda disponible: `total = desglosar(subtotal)`. Por eso `es_primo(n)` devuelve `True`/`False` en vez de imprimir.
- **Varios valores:** `return a, b, c` los devuelve como una tupla y se reciben con `x, y, z = funcion()`. `desglosar()` lo hace con tres.
- **Alcance.** Las variables creadas dentro de una función viven solo ahí. Una variable de afuera se puede leer, pero para modificarla desde dentro hay que declararla con `global`.
- **Docstring.** El texto entre triples comillas al inicio de la función explica qué hace; `help(nombre_de_la_funcion)` lo muestra.
