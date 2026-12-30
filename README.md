# Capítulo 1 — ¿Qué es programar?

Aquí está el código del capítulo 1 y todo lo que necesitas instalar para empezar.

## Punto de partida de este capítulo

Esta rama es el punto de partida del capítulo 1. Trae lo que ya hiciste antes y los archivos nuevos del capítulo, vacíos, para que los escribas.

| Archivo | Estado |
|---|---|
| `colmado.py` | vacío: aquí escribes la app de Don Fello (versión 0.1) |
| `hola_mundo.py` | vacío: lo escribes en este capítulo. Tu primer programa: imprime `¡Hola, mundo!`. |

**Lo que vas a construir:** en `colmado.py`, la versión 0.1: la app se presenta con un saludo.

## 1. Instalar Python

Python es el **intérprete**: el programa que lee tu código y le ordena a la computadora lo que debe hacer.

**Windows**
1. Entra a <https://www.python.org/downloads> y descarga el **Python install manager** (el botón principal de la página). También lo puedes instalar desde la Microsoft Store buscando «Python install manager».
2. Haz doble clic en el archivo descargado y elige **Install**.
3. Abre el **Símbolo del sistema** (busca `cmd` en el menú Inicio), escribe `python` y presiona Enter. Si todavía no hay Python en tu computadora, el install manager lo descarga e instala; acepta si te pide confirmación.
4. Cuando veas el símbolo `>>>`, Python está funcionando. Escribe `exit()` y Enter para salir.

**Mac y Linux:** instala Python 3 desde <https://www.python.org/downloads> o con el gestor de paquetes de tu sistema. En estos sistemas el comando suele ser `python3` en lugar de `python`.

**Comprueba la instalación.** En la terminal escribe:

```
python --version
```

Debe salir algo como `Python 3.x.x`. Si Windows dice que `python` no se reconoce como comando, cierra la terminal, ábrela de nuevo y repite. Si sigue igual, prueba con `py --version`; si solo funciona `py`, úsalo en lugar de `python` en todo el libro.

## 2. Instalar Visual Studio Code

Un **editor de código** es como un Bloc de notas con ayudas: colorea las palabras, avisa de errores y trae una terminal integrada. Usaremos Visual Studio Code (VS Code), que es gratuito.

1. Entra a <https://code.visualstudio.com> y descarga el instalador de tu sistema.
2. Instálalo con los valores predeterminados.
3. Abre VS Code y entra a **Extensiones** (el ícono de cuatro cuadros, o `Ctrl+Shift+X`).
4. Busca **Python** e instala la extensión de **Microsoft**. Esta extensión es la que conecta VS Code con el intérprete que instalaste en el paso 1; por eso Python se instala **antes** que el editor.

## 3. Ejecutar tu primer programa

1. Descarga esta rama con **Code → Download ZIP** y **descomprímela** (no ejecutes los archivos desde dentro del ZIP).
2. En VS Code: **File → Open Folder** y elige la carpeta descomprimida.
3. Abre `hola_mundo.py` (está vacío), escribe `print("¡Hola, mundo!")` y guárdalo con `Ctrl+S`. Abre la terminal integrada (**Terminal → New Terminal**) y escribe:

```
python hola_mundo.py
```

Debes ver `¡Hola, mundo!`. La app de Don Fello va en `colmado.py`, que también está vacío: el libro te dice qué escribir en él.

## Cosas técnicas que conviene saber

- **Editor e intérprete no son lo mismo.** En el editor escribes el programa; el intérprete lo ejecuta. Es como el cuaderno donde escribes una receta y el cocinero que la prepara.
- **Las tildes y la `ñ`** funcionan porque Python 3 lee los archivos en UTF-8, que es también lo que usa VS Code por defecto.
- **Un error no daña nada.** Si Python muestra un mensaje en rojo, léelo de abajo hacia arriba: la última línea dice qué pasó.
