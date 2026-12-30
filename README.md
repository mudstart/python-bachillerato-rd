# Capítulo 11 — Archivos: guardar datos para siempre

Hasta aquí, todo lo que hacía la app desaparecía al cerrarla. Ahora el inventario y la libreta de fiao se guardan en archivos y se cargan al abrir.

## Punto de partida de este capítulo

Esta rama es el punto de partida del capítulo 11. Trae lo que ya hiciste antes y los archivos nuevos del capítulo, vacíos, para que los escribas.

| Archivo | Estado |
|---|---|
| `colmado.py` | versión 0.10 de la app de Don Fello (lo que dejaste al terminar el capítulo 10); en este capítulo la conviertes en la 0.11 |
| `hola_mundo.py` | completo (capítulo 1). Tu primer programa: imprime `¡Hola, mundo!`. |

**Lo que vas a construir:** en `colmado.py`, la versión 0.11: al salir guarda `inventario.csv` y `libreta_fiao.csv`; al arrancar los lee. Si no existen, usa el inventario por defecto.

## Cómo ejecutarlo

```
python colmado.py
```

- **Primera vez**, sin archivos: dice `Inventario nuevo iniciado con valores por defecto.`
- Vende algo y sal con la opción 4. Aparecen `inventario.csv` y `libreta_fiao.csv` **junto al programa**.
- **Segunda vez** dice `Inventario cargado (5 productos).` y los datos siguen ahí.

**Consejo:** para repetir pruebas sin perder tus datos, copia el programa a una **carpeta vacía** y ejecútalo allí. Para empezar de cero, borra los `.csv` de esa carpeta de ensayo.

## Cosas técnicas que conviene saber

- **Por qué `with open(...)`.** `with` cierra el archivo solo, aunque ocurra un error. Sin él, un archivo abierto puede quedar a medio escribir.
- **Modos:** `"r"` lee, `"w"` escribe y **borra** lo que había, `"a"` agrega al final sin borrar.
- **`newline=""` y `encoding="utf-8"`.** Con `csv`, `newline=""` evita líneas en blanco de más en Windows. `utf-8` asegura que las tildes y la `ñ` se guarden bien.
- **El módulo `csv`.** `csv.reader` y `csv.writer` se encargan de separar por comas y de poner comillas cuando un texto lleva una coma. Se importa con `import csv`; viene incluido con Python.
- **Dónde se guarda.** La app construye la ruta con `Path(__file__).parent`: la carpeta del propio programa. Así los archivos siempre quedan al lado, sin importar desde qué carpeta ejecutes el comando. `from pathlib import Path` carga esa herramienta de rutas.
- **Excel y las tildes.** Si Excel muestra `Ã³` en vez de `ó`, el archivo se debe guardar con `encoding="utf-8-sig"`.
- **Límite de esta versión.** Los datos se guardan al **salir** del programa. Si lo cierras a la fuerza antes, se pierden los cambios de esa sesión.
