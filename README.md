# Capítulo 6 — Ciclos: repite sin cansarte

La app ahora atiende a todos los clientes del día sin reiniciarse.

## Punto de partida de este capítulo

Esta rama es el punto de partida del capítulo 6. Trae lo que ya hiciste antes y los archivos nuevos del capítulo, vacíos, para que los escribas.

| Archivo | Estado |
|---|---|
| `colmado.py` | versión 0.5 de la app de Don Fello (lo que dejaste al terminar el capítulo 5); en este capítulo la conviertes en la 0.6 |
| `hola_mundo.py` | completo (capítulo 1). Tu primer programa: imprime `¡Hola, mundo!`. |

**Lo que vas a construir:** en `colmado.py`, la versión 0.6: un `while True` atiende clientes uno tras otro y, al cerrar el día, muestra un resumen de ventas.

## Cómo ejecutarlo

```
python colmado.py
```

## Cosas técnicas que conviene saber

- **`while` repite mientras la condición sea cierta.** Si la condición nunca deja de ser cierta, el programa no termina. Para detener un ciclo infinito en la terminal presiona **`Ctrl+C`**.
- **`break` sale del ciclo; `continue` salta a la siguiente vuelta.** `while True` con un `break` adentro es la forma normal de «repetir hasta que el usuario diga basta».
- **Contador y acumulador.** Un contador suma 1 en cada vuelta (`intentos += 1`); un acumulador suma un valor (`total += precio`). Se crean **antes** del ciclo, en cero.
- **`for` cuando sabes cuántas veces.** `for i in range(5)` da 0, 1, 2, 3, 4: el final **no** se incluye.
- **Una librería en el reto de adivinar.** El programa empieza con `import random`. `random` viene incluido con Python, pero no se carga solo: hay que pedirlo con `import`. `random.randint(1, 100)` elige un entero entre 1 y 100, **ambos incluidos**. Para probar tu programa sin azar, escribe `secreto = 62` en lugar de esa línea.
