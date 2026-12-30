# Capítulo 14 — IA para programar: úsala bien o te usa a ti

Este capítulo trata de usar la inteligencia artificial como ayudante **sin dejar de verificar lo que escribe**. No hay nada nuevo que instalar.

## Punto de partida de este capítulo

Esta rama es el punto de partida del capítulo 14. Trae lo que ya hiciste antes y los archivos nuevos del capítulo, vacíos, para que los escribas.

| Archivo | Estado |
|---|---|
| `colmado.py` | versión 0.13 de la app de Don Fello (lo que dejaste al terminar el capítulo 13); en este capítulo la conviertes en la 0.14 |
| `hola_mundo.py` | completo (capítulo 1). Tu primer programa: imprime `¡Hola, mundo!`. |
| `demo_turtle.py` | completo (capítulo 12). Dibuja una bandera dominicana simplificada con `turtle`. |
| `pib_rd.py` | completo (capítulo 13). Gráfico de líneas del crecimiento del PIB dominicano. |
| `turismo_rd.py` | completo (capítulo 13). Gráfico de barras de llegadas de turistas; en rojo, los años de menos de 4 millones. |
| `poblacion_regiones.py` | completo (capítulo 13). Gráfico de población por región (X Censo Nacional, ONE 2022). |

**Lo que vas a construir:** en `colmado.py`, la versión 0.14: nueva opción **5. Generar reporte**, que escribe `reporte.txt`. La salida pasa a ser la opción 6.

## Cómo ejecutarlo

```
python colmado.py
```

Vende algo y elige la opción 5. El programa imprime la ruta donde guardó `reporte.txt`: ábrelo con cualquier editor.

## Qué contiene el reporte

Fecha y hora, el inventario con el valor de cada producto, la libreta de fiao con el total fiado y el **producto de mayor importe vendido** del historial (`ventas.csv`), sumando pesos y no unidades, porque libras y litros no se comparan.

## Cosas técnicas que conviene saber

- **Los comentarios `[IA]` y `[ajustado]`.** En el código, las funciones escritas con ayuda de IA están marcadas: `# [IA]` dice con qué prompt se generó y `# [ajustado]` dice qué corregiste tú tras verificarlo. Es la costumbre que enseña el capítulo: el código de una IA se **revisa, se prueba y se anota**.
- **`Counter` para contar.** `producto_de_mayor_importe()` usa `Counter` del módulo `collections` (incluido con Python): acumula los pesos de cada producto y `.most_common(1)` da el primero. Se carga con `from collections import Counter`.
- **Una fila dañada no tumba el reporte.** Si una fila de `ventas.csv` no tiene fecha existente, nombre de producto, cantidad entera mayor que cero e importe numérico, el reporte la lista con su línea y su motivo, marca el resultado como parcial y explica cómo repararla. El gráfico diario usa la misma validación.
- **Cómo comprobar que una función existe**, antes de confiar en lo que dice una IA: `hasattr(dict, "flatten")` devuelve `False` si no existe; `dir(dict)` lista todo lo que sí tiene; y la documentación oficial (<https://docs.python.org>) es la prueba final. Una IA puede inventar funciones que suenan reales.
- **No pegues datos personales** de otras personas en un prompt.
