# Evidencias de pruebas

## Datos generales

- Estudiantes: Juan Esteban Rendon Arroyave y Jeronimo Roman
- Grupo: Manana
- Fecha: 09 de junio de 2026
- Proyecto: Artefacto final Semana 16 - analisis rural reproducible

## Prueba 1: Verificacion de entorno

Comando ejecutado:

```bash
python src/00_verificar_entorno.py
```

Resultado obtenido:

- Python ejecuto correctamente el script de verificacion.
- Se confirmo la carpeta base del proyecto.
- Se confirmo la existencia de la carpeta `data`.
- La carpeta `resultados` quedo disponible para los archivos de salida.

Evidencia visual: `evidencias/capturas/01_verificacion_entorno.png`.

## Prueba 2: Exploracion de datos

Comando ejecutado:

```bash
python src/01_explorar_datos.py
```

Resultado obtenido:

- El archivo `data/produccion_final.csv` fue leido correctamente.
- Se encontraron 1680 registros y 9 columnas.
- Las columnas reales son: `fecha`, `finca`, `zona`, `producto`, `cantidad_producida`, `unidad`, `costo_estimado`, `observacion` y `responsable`.
- Esta prueba permitio corregir el error intencional de columna en `main.py`.

Evidencia visual: `evidencias/capturas/02_exploracion_datos.png`.

## Prueba 3: Ejecucion del proyecto final

Comando ejecutado:

```bash
python src/main.py
```

Resultado obtenido:

- Se genero `resultados/reporte_final.txt`.
- Se genero `resultados/resumen_por_finca.csv`.
- Se generaron resumenes complementarios por producto y zona.
- Se genero `resultados/registros_para_revision.csv` para evidenciar control de calidad de datos.

Evidencia visual: `evidencias/capturas/03_ejecucion_main.png`.

## Prueba 4: Generacion de graficos

Comando ejecutado:

```bash
python src/generar_grafico.py
```

Resultado obtenido:

- Se genero `resultados/grafico_produccion.png`.
- Se generaron graficos complementarios `grafico_productos.png` y `grafico_zonas.png`.
- Los graficos incluyen titulo, etiquetas, valores y formato legible para comunicar resultados.

Evidencia visual: `evidencias/capturas/04_graficos_generados.png`.

## Prueba 5: Dashboard visual

Comando ejecutado:

```bash
python src/generar_dashboard.py
```

Resultado obtenido:

- Se genero `resultados/dashboard_entrega_final.html`.
- Se genero `resultados/assets/dashboard.css`.
- El dashboard integra metricas, tablas, graficos y una imagen real de contexto rural para apoyar la presentacion visual.

Evidencia visual: `evidencias/capturas/05_dashboard_visual.png`.

## Prueba 6: Validacion final

Comando ejecutado:

```bash
python src/validar_entrega_final.py
```

Resultado obtenido:

- El validador encontro README, reporte, resumen CSV, grafico y evidencias.
- El resumen contiene las columnas tecnicas esperadas.
- La entrega quedo lista para revision.

Evidencia visual: `evidencias/capturas/06_validacion_final.png`.
