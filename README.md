# Capítulo 2 — Tu entorno de trabajo

El capítulo 2 se trata de moverte con soltura en la terminal y en VS Code. El programa del capítulo es el menú de la app de Don Fello.

## Punto de partida de este capítulo

Esta rama es el punto de partida del capítulo 2. Trae lo que ya hiciste antes y los archivos nuevos del capítulo, vacíos, para que los escribas.

| Archivo | Estado |
|---|---|
| `colmado.py` | versión 0.1 de la app de Don Fello (lo que dejaste al terminar el capítulo 1); en este capítulo la conviertes en la 0.2 |
| `hola_mundo.py` | completo (capítulo 1). Tu primer programa: imprime `¡Hola, mundo!`. |

**Lo que vas a construir:** en `colmado.py`, la versión 0.2: el menú con las áreas que vamos a construir (todavía no hace nada, es un mapa del camino).

## Cómo ejecutarlo

1. Abre una terminal **dentro de la carpeta del archivo** (en VS Code: **Terminal → New Terminal** con la carpeta abierta).
2. Escribe:

```
python colmado.py
```

## Cosas técnicas que conviene saber

- **El REPL.** Si escribes solo `python`, entras a la terminal interactiva: cada línea se ejecuta al instante, sin guardar nada. Sirve para probar ideas (`2 + 3`, `17 // 5`, `17 % 5`). Se sale con `exit()`.
- **REPL o archivo.** El REPL es para probar; un archivo `.py` es para guardar y repetir. Lo que escribes en el REPL se pierde al cerrarlo.
- **La carpeta de trabajo importa.** La terminal ejecuta los comandos desde una carpeta (el *directorio actual*). Si `python colmado.py` dice que no encuentra el archivo, es casi siempre porque la terminal está en otra carpeta. `cd nombre_de_la_carpeta` te mueve a la correcta.
- **Los comentarios** empiezan con `#`; Python los ignora. Son notas para los humanos.
