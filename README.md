# Capítulo 12 — Módulos útiles: random, datetime y turtle

Un **módulo** es un archivo de Python con herramientas ya hechas que puedes cargar con `import`. Con ellos la app gana un producto del día y un diario de ventas.

## Punto de partida de este capítulo

Esta rama es el punto de partida del capítulo 12. Trae lo que ya hiciste antes y los archivos nuevos del capítulo, vacíos, para que los escribas.

| Archivo | Estado |
|---|---|
| `colmado.py` | versión 0.11 de la app de Don Fello (lo que dejaste al terminar el capítulo 11); en este capítulo la conviertes en la 0.12 |
| `hola_mundo.py` | completo (capítulo 1). Tu primer programa: imprime `¡Hola, mundo!`. |
| `demo_turtle.py` | vacío: lo escribes en este capítulo. Dibuja una bandera dominicana simplificada con `turtle`. |

**Lo que vas a construir:** en `colmado.py`, la versión 0.12: producto del día con 10 % de descuento y diario de ventas en `ventas.csv`.

## Cómo ejecutarlos

```
python colmado.py
python demo_turtle.py
```

## Por qué hay que importar los módulos

Estos tres módulos **vienen incluidos con Python**, pero Python no los carga solo para no gastar memoria en lo que no usas. `import random` los trae a tu programa; después los usas escribiendo el nombre del módulo y un punto: `random.choice(...)`.

- **`random`** — `random.choice(lista)` elige un elemento al azar. La app lo usa para el **producto del día**: por eso cambia en cada ejecución.
- **`datetime`** — `datetime.now()` da la fecha y la hora actuales; `.strftime("%Y-%m-%d %H:%M")` las convierte en texto con el formato que quieras. En `ventas.csv` quedan como `2026-12-29 10:58`.
- **`math`** — la app usa `math.isfinite()` para rechazar `nan` e `inf`, dos textos que `float()` acepta pero que no sirven como pago.
- **`turtle`** — dibuja con una «tortuga» en una ventana. Esa ventana usa **tkinter**, que ya viene con el instalador de python.org. En algunos Linux hay que instalarlo aparte (`sudo apt install python3-tk`); si ves `No module named '_tkinter'`, es eso.

## Cosas técnicas que conviene saber

- **El diario nunca se borra.** `ventas.csv` se abre en modo `"a"` (agregar): cada venta suma una línea. La primera vez, o si el archivo está vacío, se escribe antes la cabecera `fecha_hora,producto,cantidad,total`.
- **Se cobra lo que ves.** `desglosar()` redondea subtotal, ITBIS y total a centavos con `round(..., 2)`, para que el total mostrado sea el que se cobra.
- **El nombre del cliente no puede quedar vacío** al fiar: la app lo vuelve a pedir.
- **Un `.csv` dañado.** Si una fila de `inventario.csv` o `libreta_fiao.csv` no se puede leer, la app dice cuál es y se detiene **sin sobrescribir** el archivo; corrígelo y vuelve a abrir. Si `inventario.csv` está vacío, arranca con los valores por defecto.
- **Cabecera y nombres únicos.** Antes de cargar, la app comprueba que la primera línea sea la cabecera (`producto,precio,stock,unidad` o `cliente,deuda`) y que ningún producto o cliente se repita, que el precio sea mayor que cero y que las existencias sean enteras no negativas. Si algo falla, dice el archivo y la línea y se detiene sin guardar nada: así no se pierde una fila por saltarla ni se sustituye un saldo sin avisar.
- **Guarda tras cada cobro.** Desde esta versión, cada venta cobrada guarda el inventario y la libreta de inmediato.
- **Probar sin perder datos:** copia el programa a una **carpeta vacía** y ejecútalo allí.
