# Capítulo 4 — Entrada y salida: habla con el usuario

En este capítulo el programa deja de tener los datos escritos dentro y se los pregunta al usuario.

## Punto de partida de este capítulo

Esta rama es el punto de partida del capítulo 4. Trae lo que ya hiciste antes y los archivos nuevos del capítulo, vacíos, para que los escribas.

| Archivo | Estado |
|---|---|
| `colmado.py` | versión 0.3 de la app de Don Fello (lo que dejaste al terminar el capítulo 3); en este capítulo la conviertes en la 0.4 |
| `hola_mundo.py` | completo (capítulo 1). Tu primer programa: imprime `¡Hola, mundo!`. |

**Lo que vas a construir:** en `colmado.py`, la versión 0.4: pide las cantidades de cada producto y con cuánto paga el cliente, y calcula el vuelto.

## Cómo ejecutarlo

Ejecuta el programa desde la terminal y **escribe las respuestas cuando te las pida**:

```
python colmado.py
```

## Cosas técnicas que conviene saber

- **`input()` siempre devuelve texto.** Aunque escribas `5`, lo que recibe el programa es la cadena `"5"`. Si intentas sumarla a un número, Python da `TypeError`.
- **Hay que convertir.** `int(input("Cantidad: "))` para enteros y `float(input("Precio: "))` para decimales. Es el patrón que verás una y otra vez.
- **Si el usuario escribe letras donde se espera un número**, `int()` y `float()` fallan con `ValueError` y el programa se detiene. Con los programas de este capítulo, escribe solo números.
- **`round()` y `:.2f` no son lo mismo.** `round(3.14159, 2)` cambia el número; `f"{3.14159:.2f}"` solo cambia cómo se **muestra**, el número sigue igual.
- **`print()` tiene opciones.** `sep` cambia el separador entre los valores y `end` cambia lo que se imprime al final (por defecto, un salto de línea).
- **Dividir entre cero** da `ZeroDivisionError`. Pruébalo con el reto `consumo.py`: si escribes 0 galones, el programa falla.
