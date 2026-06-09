# Artefacto final Semana 16 - Analisis rural reproducible

## Estudiantes

- Juan Esteban Rendon Arroyave
- Jeronimo Roman

**Grupo:** Manana  
**Fecha:** 09 de junio de 2026

## Nombre del proyecto

Artefacto final de produccion rural con reporte, graficos, dashboard y evidencias.

## Problema contextual

Una institucion rural necesita cerrar un proyecto de analisis de produccion usando registros de varias fincas. El problema principal es que los datos estan en un archivo CSV y, si no se procesan de forma ordenada, es dificil identificar la produccion total, comparar fincas, revisar productos, documentar pruebas y demostrar que el trabajo final es reproducible.

## Solucion propuesta

El proyecto lee `data/produccion_final.csv`, valida columnas obligatorias, calcula resumenes por finca, producto y zona, genera un reporte final, crea graficos profesionales, construye un dashboard HTML y valida que la entrega cumpla los archivos solicitados por el taller.

## Entorno utilizado

- Visual Studio Code
- Python 3
- Terminal integrada
- pandas
- matplotlib

## Instalacion

Desde la carpeta principal del proyecto, ejecuta:

```bash
pip install -r requirements.txt
```

## Ejecucion

Ejecuta los comandos en este orden:

```bash
python src/00_verificar_entorno.py
python src/01_explorar_datos.py
python src/main.py
python src/generar_grafico.py
python src/generar_dashboard.py
python src/validar_entrega_final.py
```

## Resultados generados

El proyecto genera estos archivos finales:

- `resultados/reporte_final.txt`
- `resultados/resumen_por_finca.csv`
- `resultados/resumen_por_producto.csv`
- `resultados/resumen_por_zona.csv`
- `resultados/registros_para_revision.csv`
- `resultados/grafico_produccion.png`
- `resultados/grafico_productos.png`
- `resultados/grafico_zonas.png`
- `resultados/dashboard_entrega_final.html`
- `resultados/assets/dashboard.css`

## Evidencias

La carpeta `evidencias/` contiene:

- `pruebas.md`: comandos ejecutados y resultados obtenidos.
- `bitacora_mejoras.md`: errores identificados, ajustes aplicados y resultado final.
- `reflexion_transferencia.md`: reflexion tecnica y transferencia del aprendizaje.
- `retroalimentacion_recibida.md`: comentario tecnico recibido y mejoras aplicadas.
- `capturas/`: evidencias visuales de ejecucion, resultados y dashboard.

## Mejoras aplicadas

1. Correccion de ruta del CSV: `datos/` se reemplazo por `data/`.
2. Correccion de carpeta de salida: `resultado/` se reemplazo por `resultados/`.
3. Correccion de columna de calculo: `cantidad` se reemplazo por `cantidad_producida`.
4. Creacion automatica de carpeta `resultados/`.
5. Correccion de nombres finales esperados por el validador.
6. Generacion de resumenes complementarios por producto y zona.
7. Generacion de graficos profesionales.
8. Creacion de dashboard visual premium con CSS responsive e imagen real de contexto rural.
9. Documentacion final completa y sin pendientes.
10. Validacion final automatizada con `src/validar_entrega_final.py`.

## Nota sobre el dashboard

El dashboard usa una imagen real externa de contexto rural desde Unsplash. Si no hay internet, la estructura, metricas, tablas y graficos locales siguen cargando correctamente; la imagen solo funciona como apoyo visual del encabezado.
