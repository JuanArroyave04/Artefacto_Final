"""
main.py - Entrega final corregida Semana 16

Lee el archivo CSV de produccion rural, valida los datos principales y genera
resultados reproducibles para la entrega final:
- resultados/reporte_final.txt
- resultados/resumen_por_finca.csv
- resultados/resumen_por_producto.csv
- resultados/resumen_por_zona.csv
- resultados/registros_para_revision.csv
"""
from __future__ import annotations

from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "produccion_final.csv"
OUTPUT_DIR = BASE_DIR / "resultados"
REQUIRED_COLUMNS = {
    "fecha",
    "finca",
    "zona",
    "producto",
    "cantidad_producida",
    "unidad",
    "costo_estimado",
    "observacion",
    "responsable",
}


def cargar_datos() -> pd.DataFrame:
    """Carga y valida el archivo CSV principal."""
    if not DATA_FILE.exists():
        raise FileNotFoundError(f"No se encontro el archivo de datos: {DATA_FILE}")

    df = pd.read_csv(DATA_FILE)
    missing = REQUIRED_COLUMNS.difference(df.columns)
    if missing:
        raise ValueError(
            "El CSV no contiene las columnas obligatorias: " + ", ".join(sorted(missing))
        )

    df = df.copy()
    df["fecha"] = pd.to_datetime(df["fecha"], errors="coerce")
    df["cantidad_producida"] = pd.to_numeric(df["cantidad_producida"], errors="coerce")
    df["costo_estimado"] = pd.to_numeric(df["costo_estimado"], errors="coerce")
    return df


def detectar_registros_para_revision(df: pd.DataFrame) -> pd.DataFrame:
    """Identifica filas que requieren revision por datos incompletos o no validos."""
    invalid = df[
        df["fecha"].isna()
        | df["finca"].isna()
        | df["producto"].isna()
        | df["cantidad_producida"].isna()
        | (df["cantidad_producida"] <= 0)
        | df["costo_estimado"].isna()
        | (df["costo_estimado"] < 0)
    ].copy()
    return invalid


def generar_resumen_por_finca(df: pd.DataFrame) -> pd.DataFrame:
    """Genera resumen tecnico agrupado por finca y producto."""
    resumen = (
        df.groupby(["finca", "producto", "unidad"], dropna=False)["cantidad_producida"]
        .agg(total_produccion="sum", promedio_produccion="mean", registros="count")
        .reset_index()
        .sort_values(["total_produccion", "finca"], ascending=[False, True])
    )
    resumen["total_produccion"] = resumen["total_produccion"].round(2)
    resumen["promedio_produccion"] = resumen["promedio_produccion"].round(2)
    return resumen


def generar_resumen_por_producto(df: pd.DataFrame) -> pd.DataFrame:
    """Resume la produccion por producto para interpretar el desempeno general."""
    resumen = (
        df.groupby(["producto", "unidad"], dropna=False)
        .agg(
            total_produccion=("cantidad_producida", "sum"),
            promedio_produccion=("cantidad_producida", "mean"),
            costo_total_estimado=("costo_estimado", "sum"),
            registros=("producto", "count"),
        )
        .reset_index()
        .sort_values("total_produccion", ascending=False)
    )
    for col in ["total_produccion", "promedio_produccion", "costo_total_estimado"]:
        resumen[col] = resumen[col].round(2)
    return resumen


def generar_resumen_por_zona(df: pd.DataFrame) -> pd.DataFrame:
    """Resume produccion y costos por zona."""
    resumen = (
        df.groupby("zona", dropna=False)
        .agg(
            total_produccion=("cantidad_producida", "sum"),
            costo_total_estimado=("costo_estimado", "sum"),
            registros=("zona", "count"),
        )
        .reset_index()
        .sort_values("total_produccion", ascending=False)
    )
    resumen["total_produccion"] = resumen["total_produccion"].round(2)
    resumen["costo_total_estimado"] = resumen["costo_total_estimado"].round(2)
    return resumen


def construir_reporte(
    df: pd.DataFrame,
    resumen_finca: pd.DataFrame,
    resumen_producto: pd.DataFrame,
    resumen_zona: pd.DataFrame,
    registros_revision: pd.DataFrame,
) -> str:
    """Construye un reporte final claro y verificable."""
    total_general = round(float(df["cantidad_producida"].sum()), 2)
    costo_total = round(float(df["costo_estimado"].sum()), 2)
    finca_top = resumen_finca.iloc[0]
    producto_top = resumen_producto.iloc[0]
    zona_top = resumen_zona.iloc[0]
    fecha_min = df["fecha"].min().date().isoformat()
    fecha_max = df["fecha"].max().date().isoformat()

    lineas = [
        "REPORTE FINAL DE PRODUCCION RURAL - SEMANA 16",
        "================================================",
        "Estudiantes: Juan Esteban Rendon Arroyave y Jeronimo Roman",
        "Grupo: Manana",
        "Fecha de entrega: 2026-06-09",
        "",
        "1. Contexto",
        "Este artefacto final organiza y analiza registros de produccion rural para comunicar resultados tecnicos de forma clara.",
        "El proyecto lee un CSV, valida columnas, genera resumenes, crea evidencia de resultados y deja una version reproducible.",
        "",
        "2. Datos analizados",
        f"Registros analizados: {len(df)}",
        f"Periodo de datos: {fecha_min} a {fecha_max}",
        f"Fincas registradas: {df['finca'].nunique()}",
        f"Zonas registradas: {df['zona'].nunique()}",
        f"Productos registrados: {', '.join(sorted(df['producto'].dropna().unique()))}",
        "",
        "3. Resultado general",
        f"Produccion total acumulada: {total_general}",
        f"Costo total estimado: ${costo_total:,.2f}",
        f"Registros enviados a revision: {len(registros_revision)}",
        "",
        "4. Mayor resultado por finca y producto",
        f"Finca destacada: {finca_top['finca']}",
        f"Producto destacado: {finca_top['producto']}",
        f"Unidad: {finca_top['unidad']}",
        f"Total producido: {finca_top['total_produccion']}",
        f"Promedio por registro: {finca_top['promedio_produccion']}",
        "",
        "5. Producto con mayor acumulado",
        f"Producto: {producto_top['producto']}",
        f"Unidad: {producto_top['unidad']}",
        f"Total producido: {producto_top['total_produccion']}",
        "",
        "6. Zona con mayor produccion acumulada",
        f"Zona: {zona_top['zona']}",
        f"Total producido: {zona_top['total_produccion']}",
        "",
        "7. Archivos generados",
        "- resultados/reporte_final.txt",
        "- resultados/resumen_por_finca.csv",
        "- resultados/resumen_por_producto.csv",
        "- resultados/resumen_por_zona.csv",
        "- resultados/registros_para_revision.csv",
        "- resultados/grafico_produccion.png",
        "- resultados/dashboard_entrega_final.html",
        "",
        "8. Conclusion tecnica",
        "La entrega final queda organizada, documentada y validada. Los resultados permiten comparar fincas, productos y zonas,",
        "ademas de demostrar mejora continua mediante evidencias, bitacora, retroalimentacion y validacion final.",
    ]
    return "\n".join(lineas)


def guardar_resultados(
    resumen_finca: pd.DataFrame,
    resumen_producto: pd.DataFrame,
    resumen_zona: pd.DataFrame,
    registros_revision: pd.DataFrame,
    reporte: str,
) -> None:
    """Guarda todos los archivos finales en la carpeta resultados."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    resumen_finca.to_csv(OUTPUT_DIR / "resumen_por_finca.csv", index=False)
    resumen_producto.to_csv(OUTPUT_DIR / "resumen_por_producto.csv", index=False)
    resumen_zona.to_csv(OUTPUT_DIR / "resumen_por_zona.csv", index=False)
    registros_revision.to_csv(OUTPUT_DIR / "registros_para_revision.csv", index=False)
    (OUTPUT_DIR / "reporte_final.txt").write_text(reporte, encoding="utf-8")


def main() -> None:
    df = cargar_datos()
    registros_revision = detectar_registros_para_revision(df)
    resumen_finca = generar_resumen_por_finca(df)
    resumen_producto = generar_resumen_por_producto(df)
    resumen_zona = generar_resumen_por_zona(df)
    reporte = construir_reporte(df, resumen_finca, resumen_producto, resumen_zona, registros_revision)
    guardar_resultados(resumen_finca, resumen_producto, resumen_zona, registros_revision, reporte)
    print(reporte)
    print("\nEntrega final generada correctamente en la carpeta resultados/.")


if __name__ == "__main__":
    main()
