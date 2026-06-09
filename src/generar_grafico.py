"""
generar_grafico.py - Entrega final corregida Semana 16

Crea graficos profesionales para comunicar la produccion total por finca,
producto y zona. El archivo obligatorio para el taller es:
- resultados/grafico_produccion.png
"""
from __future__ import annotations

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent.parent
RESULTS_DIR = BASE_DIR / "resultados"
RESUMEN_FILE = RESULTS_DIR / "resumen_por_finca.csv"
GRAFICO_FILE = RESULTS_DIR / "grafico_produccion.png"
PRODUCTO_FILE = RESULTS_DIR / "grafico_productos.png"
ZONA_FILE = RESULTS_DIR / "grafico_zonas.png"


def validar_entrada() -> None:
    if not RESUMEN_FILE.exists():
        raise FileNotFoundError(
            "No existe resultados/resumen_por_finca.csv. Ejecuta primero: python src/main.py"
        )


def crear_grafico_por_finca(df: pd.DataFrame) -> None:
    por_finca = (
        df.groupby("finca")["total_produccion"]
        .sum()
        .sort_values(ascending=True)
    )

    plt.figure(figsize=(12, 7))
    ax = por_finca.plot(kind="barh")
    ax.set_title("Produccion total acumulada por finca", fontsize=16, fontweight="bold", pad=16)
    ax.set_xlabel("Produccion total")
    ax.set_ylabel("Finca")
    ax.bar_label(ax.containers[0], fmt="%.1f", padding=4, fontsize=9)
    ax.grid(axis="x", alpha=0.25)
    plt.tight_layout()
    plt.savefig(GRAFICO_FILE, dpi=180, bbox_inches="tight")
    plt.close()


def crear_grafico_por_producto() -> None:
    archivo = RESULTS_DIR / "resumen_por_producto.csv"
    if not archivo.exists():
        return
    df = pd.read_csv(archivo)
    serie = df.set_index("producto")["total_produccion"].sort_values(ascending=False)

    plt.figure(figsize=(10, 6))
    ax = serie.plot(kind="bar")
    ax.set_title("Produccion total por producto", fontsize=15, fontweight="bold", pad=14)
    ax.set_xlabel("Producto")
    ax.set_ylabel("Produccion total")
    ax.bar_label(ax.containers[0], fmt="%.1f", padding=3, fontsize=9)
    ax.grid(axis="y", alpha=0.25)
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig(PRODUCTO_FILE, dpi=180, bbox_inches="tight")
    plt.close()


def crear_grafico_por_zona() -> None:
    archivo = RESULTS_DIR / "resumen_por_zona.csv"
    if not archivo.exists():
        return
    df = pd.read_csv(archivo)
    serie = df.set_index("zona")["total_produccion"].sort_values(ascending=False)

    plt.figure(figsize=(10, 6))
    ax = serie.plot(kind="bar")
    ax.set_title("Produccion total por zona", fontsize=15, fontweight="bold", pad=14)
    ax.set_xlabel("Zona")
    ax.set_ylabel("Produccion total")
    ax.bar_label(ax.containers[0], fmt="%.1f", padding=3, fontsize=9)
    ax.grid(axis="y", alpha=0.25)
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig(ZONA_FILE, dpi=180, bbox_inches="tight")
    plt.close()


def main() -> None:
    validar_entrada()
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(RESUMEN_FILE)
    crear_grafico_por_finca(df)
    crear_grafico_por_producto()
    crear_grafico_por_zona()
    print("Grafico principal generado en:", GRAFICO_FILE)
    print("Graficos complementarios generados en la carpeta resultados/.")


if __name__ == "__main__":
    main()
