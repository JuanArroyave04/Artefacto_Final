# Guia del estudiante - Semana 16: Artefacto final del entorno

## 1. Sentido de la actividad

En esta actividad prepararas la entrega final de un proyecto tecnico. La meta no es solamente que el codigo funcione. La meta es que otra persona pueda abrir el proyecto, entenderlo, ejecutarlo, revisar evidencias, leer la reflexion y reconocer las mejoras aplicadas.

La entrega final debe mostrar cuatro capacidades: funcionamiento, organizacion, documentacion y mejora continua. Estas capacidades se relacionan con la Unidad 2, porque alli se trabaja la validacion de resultados, la presentacion de soluciones, la documentacion de hallazgos, el ajuste de procedimientos y la transferencia del aprendizaje a nuevos contextos.

## 2. Caso contextual

Una institucion rural necesita cerrar un proyecto de analisis de produccion. Los datos de varias fincas estan guardados en un archivo CSV. Tu tarea es corregir la mini solucion, generar el reporte final, crear una grafica, documentar pruebas y explicar que aprendiste.

## 3. Producto esperado

Al final debes entregar un ZIP con esta estructura completa:

```text
artefacto_final_semana16/
|-- README.md
|-- requirements.txt
|-- data/
|   |-- produccion_final.csv
|-- src/
|   |-- 00_verificar_entorno.py
|   |-- 01_explorar_datos.py
|   |-- main.py
|   |-- generar_grafico.py
|   |-- validar_entrega_final.py
|-- resultados/
|   |-- reporte_final.txt
|   |-- resumen_por_finca.csv
|   |-- grafico_produccion.png
|-- evidencias/
|   |-- pruebas.md
|   |-- bitacora_mejoras.md
|   |-- reflexion_transferencia.md
|   |-- retroalimentacion_recibida.md
|-- presentacion/
|   |-- guion_entrega_final.md
```

## 4. Ruta de trabajo

### Paso 1. Abre el proyecto en VS Code

No abras solo un archivo. Abre la carpeta completa del proyecto. Revisa el explorador de archivos, la terminal integrada y la carpeta `src`.

### Paso 2. Verifica el entorno

Ejecuta:

```bash
python src/00_verificar_entorno.py
```

Si Python no aparece, revisa la instalacion o pregunta al docente.

### Paso 3. Instala dependencias

Ejecuta:

```bash
pip install -r requirements.txt
```

### Paso 4. Explora los datos

Ejecuta:

```bash
python src/01_explorar_datos.py
```

Anota las columnas reales. Esto es clave para corregir el archivo `main.py`.

### Paso 5. Ejecuta el programa principal

Ejecuta:

```bash
python src/main.py
```

La primera ejecucion debe fallar o generar resultados incorrectos. Eso es intencional. Debes leer el error, buscar la causa y corregir el codigo.

### Paso 6. Corrige errores

Revisa principalmente:

- ruta del CSV;
- nombre de columnas;
- carpeta de salida;
- nombre de archivos generados;
- creacion de la carpeta `resultados`;
- coherencia del reporte final.

### Paso 7. Genera el grafico

Ejecuta:

```bash
python src/generar_grafico.py
```

Tambien tiene errores intencionales. Corrigelos hasta que se cree `resultados/grafico_produccion.png`.

### Paso 8. Valida la entrega

Ejecuta:

```bash
python src/validar_entrega_final.py
```

El objetivo es cumplir todos los criterios.

### Paso 9. Documenta evidencias

Completa los archivos de la carpeta `evidencias`. No dejes TODO. Registra comandos, errores, soluciones y resultados.

### Paso 10. Mejora el README

El README debe explicar que hace el proyecto, como instalar dependencias, como ejecutarlo y que archivos genera.

## 5. Errores que debes reconocer

Este proyecto incluye errores intencionales. No se trata de adivinar. Se trata de diagnosticar.

| Error posible | Como reconocerlo | Que revisar |
|---|---|---|
| FileNotFoundError | El programa no encuentra el CSV | Ruta y nombre de carpeta |
| KeyError | Una columna no existe | Columnas reales del CSV |
| OSError | No puede guardar archivo | Carpeta de salida inexistente |
| Archivo con nombre incorrecto | El validador no lo encuentra | Nombre esperado en la guia |
| Grafico no generado | No aparece el PNG | Ruta, columnas y archivo de resumen |

## 6. Criterio de calidad

Una entrega final de calidad debe ser reproducible. Eso significa que otra persona puede ejecutar los comandos del README y obtener los mismos resultados.

## 7. Entrega en Moodle

Sube un archivo ZIP con tu version corregida. El nombre sugerido es:

```text
apellido_nombre_artefacto_final_semana16.zip
```
