# Explicacion bloque a bloque

## BASE_DIR

`BASE_DIR` representa la carpeta principal del proyecto. Usar `Path(__file__).resolve().parent.parent` evita depender de la carpeta desde donde se ejecuta la terminal.

## DATA_FILE

Debe apuntar al archivo CSV real. Si la carpeta se llama `data`, no debe escribirse `datos`. Un error comun es tener rutas que parecen correctas pero no coinciden con la estructura real.

## cargar_datos()

Esta funcion debe leer el CSV con `pd.read_csv`. Si falla, primero revisa la ruta. Luego revisa si el archivo tiene separador correcto y columnas esperadas.

## generar_resumen(df)

Agrupa los datos por finca y producto. Debe usar la columna `cantidad_producida`, porque esa es la columna real del CSV.

## construir_reporte(df, resumen)

Convierte los resultados numericos en texto comprensible. Un buen reporte no solo muestra numeros: tambien explica cantidad de registros, total general y finca destacada.

## guardar_resultados(resumen, reporte)

Debe crear la carpeta `resultados` si no existe. Tambien debe guardar archivos con los nombres esperados por la actividad:

- `reporte_final.txt`
- `resumen_por_finca.csv`

## generar_grafico.py

Lee el resumen final y crea una imagen PNG. El grafico debe ayudar a comunicar resultados, no solo decorar la entrega.

## validar_entrega_final.py

No soluciona errores. Sirve para verificar si la entrega cumple criterios minimos.
