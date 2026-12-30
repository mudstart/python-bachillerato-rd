# Capítulo 15 — Proyecto final: de cero a aplicación real

El proyecto final es la versión completa de tu propia app. Esta rama trae la plantilla para empezar.

## Punto de partida de este capítulo

Esta rama es el punto de partida del capítulo 15. Trae lo que ya hiciste antes y los archivos nuevos del capítulo, vacíos, para que los escribas.

| Archivo | Estado |
|---|---|
| `colmado.py` | versión 0.14 de la app de Don Fello: la app completa del libro |
| `hola_mundo.py` | completo (capítulo 1). Tu primer programa: imprime `¡Hola, mundo!`. |
| `demo_turtle.py` | completo (capítulo 12). Dibuja una bandera dominicana simplificada con `turtle`. |
| `pib_rd.py` | completo (capítulo 13). Gráfico de líneas del crecimiento del PIB dominicano. |
| `turismo_rd.py` | completo (capítulo 13). Gráfico de barras de llegadas de turistas; en rojo, los años de menos de 4 millones. |
| `poblacion_regiones.py` | completo (capítulo 13). Gráfico de población por región (X Censo Nacional, ONE 2022). |
| `plantilla_proyecto.py` | plantilla del proyecto: tu punto de partida para la Opción B (cópiala con el nombre de tu app) |
| `referencia/` | todas las versiones completas de los capítulos (`colmado.py` a `colmado.py`) y los programas de cada capítulo, para comparar con el tuyo |
| `soluciones/` | soluciones comentadas de los retos del apéndice A (`sol03.py` a `sol14.py`) |

**Lo que vas a construir:** en `colmado.py`, tu proyecto final, a partir de la plantilla.

## Cómo usarla

1. **Guarda una copia** de `plantilla_proyecto.py` con el nombre de tu app (por ejemplo, `mi_app.py`). No trabajes sobre el original.
2. Busca los comentarios `TODO`: marcan cada lugar que debes completar con tu código.
3. Ejecuta tu app con `python mi_app.py` después de cada cambio pequeño. Es más fácil encontrar un error cuando acabas de escribir pocas líneas.

## Cosas técnicas que conviene saber

- **Las rutas de los archivos** se construyen con `DIRECTORIO = Path(__file__).parent`, la carpeta donde está tu programa. Así tus `.csv` siempre quedan junto a él.
- **Entrada robusta.** La plantilla trae una función para pedir números que repite la pregunta si el usuario escribe algo inválido, y rechaza `nan` e `inf` con `math.isfinite()`.
- **Persistencia en tres pruebas.** Antes de entregar, comprueba que tu app: (1) arranca **sin archivos**, (2) **recupera** una venta o un dato después de cerrarla y volverla a abrir, y (3) **detecta un archivo dañado sin destruirlo**.
- **Prueba en una carpeta de ensayo.** Copia tu app a una carpeta vacía para repetir las pruebas sin tocar tus datos reales.
- **Las condiciones de entrega** (requisitos, rúbrica y checklist) están en el capítulo 15 del libro.
