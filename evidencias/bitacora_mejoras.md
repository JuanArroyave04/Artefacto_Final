# Bitacora de mejora continua

| No. | Error, debilidad o mejora detectada | Evidencia | Ajuste aplicado | Resultado despues del ajuste |
|---:|---|---|---|---|
| 1 | El archivo `main.py` buscaba el CSV en una carpeta inexistente llamada `datos`. | Al ejecutar el programa, la ruta no coincidia con la estructura real del proyecto. | Se cambio la ruta a `data/produccion_final.csv`. | El CSV se cargo correctamente desde la carpeta real. |
| 2 | El codigo usaba la columna `cantidad`, pero el CSV contiene `cantidad_producida`. | La exploracion de datos mostro las columnas reales del archivo. | Se ajustaron agrupaciones, totales y calculos para usar `cantidad_producida`. | Los resumenes numericos se generaron sin `KeyError`. |
| 3 | La carpeta de salida estaba escrita como `resultado` y no se creaba automaticamente. | El taller exige la carpeta `resultados/`. | Se configuro `OUTPUT_DIR = BASE_DIR / "resultados"` y se agrego `mkdir(parents=True, exist_ok=True)`. | Los archivos finales se guardan en la carpeta correcta. |
| 4 | Los nombres de salida no coincidian con la guia. | El validador esperaba `reporte_final.txt`, `resumen_por_finca.csv` y `grafico_produccion.png`. | Se corrigieron los nombres exactos en `main.py` y `generar_grafico.py`. | El validador reconocio los archivos solicitados. |
| 5 | El grafico inicial leia un archivo incorrecto y una columna inexistente llamada `total`. | El script fallaba al generar el PNG. | Se cambio la lectura a `resumen_por_finca.csv` y se uso `total_produccion`. | Se genero un grafico claro por finca. |
| 6 | La entrega visual podia mejorar para presentar resultados de forma mas profesional. | El taller exige comunicacion clara y evidencias visuales. | Se agrego `src/generar_dashboard.py`, `dashboard_entrega_final.html` y `dashboard.css`. | La entrega incluye un recurso visual premium con metricas, tablas y graficos. |

## Version final

La primera version del proyecto contenia errores intencionales de ruta, columnas, carpeta de salida y nombres de archivos. La version final corrige esos puntos, agrega controles de calidad, genera archivos verificables, mejora la comunicacion visual mediante graficos y dashboard, completa la documentacion y deja evidencias para comprobar el proceso. El resultado final es reproducible: otra persona puede ejecutar los comandos indicados en el README y obtener los mismos archivos de salida.
