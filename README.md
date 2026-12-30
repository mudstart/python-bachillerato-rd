# Capítulo 10 — Leer errores y depurar

La app aprende a no apagarse cuando el usuario escribe algo inesperado.

## Punto de partida de este capítulo

Esta rama es el punto de partida del capítulo 10. Trae lo que ya hiciste antes y los archivos nuevos del capítulo, vacíos, para que los escribas.

| Archivo | Estado |
|---|---|
| `colmado.py` | versión 0.9 de la app de Don Fello (lo que dejaste al terminar el capítulo 9); en este capítulo la conviertes en la 0.10 |
| `hola_mundo.py` | completo (capítulo 1). Tu primer programa: imprime `¡Hola, mundo!`. |

**Lo que vas a construir:** en `colmado.py`, la versión 0.10: `pedir_entero()` y `pedir_flotante()` repiten la pregunta hasta recibir un número válido, y un `try/except` en el menú atrapa cualquier error inesperado.

## Cómo ejecutarlo

```
python colmado.py
```

Pruébalo a propósito: escribe letras donde pide un número, deja respuestas vacías, pide cantidades negativas.

## Cosas técnicas que conviene saber

- **Un traceback se lee de abajo hacia arriba.** La última línea dice el **tipo** de error y la causa (`ValueError: invalid literal for int()...`). Las líneas de arriba muestran el camino de llamadas hasta el fallo, con el número de línea.
- **Los errores más comunes:** `SyntaxError` (escribiste mal la sintaxis), `NameError` (usas un nombre que no existe), `TypeError` (mezclas tipos), `ValueError` (el tipo es correcto pero el valor no), `IndexError`, `KeyError` y `ZeroDivisionError`.
- **`try` / `except`.** El código del `try` se ejecuta normalmente; si ocurre el error nombrado en `except`, Python salta ahí en lugar de detenerse. Siempre nombra el tipo de error (`except ValueError:`): un `except` sin tipo esconde errores que sí querías ver.
- **`else` y `finally`.** `else` corre si no hubo error; `finally` corre siempre, haya error o no.
- **El patrón de reintento:** `while True: try: ... return valor; except ValueError: print("Escribe un número")`. Es lo que hacen las funciones `pedir_*`.
- **Depurar** es imprimir lo que vale cada variable (`print`), leer el traceback y aislar el problema en el trozo más pequeño de código.
