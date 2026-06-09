"""
01_explorar_datos.py
Permite revisar el archivo CSV antes de construir la entrega final.
Este archivo no deberia necesitar correccion.
"""
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "produccion_final.csv"

df = pd.read_csv(DATA_FILE)

print("Exploracion inicial de datos")
print("----------------------------")
print("Archivo:", DATA_FILE)
print("Filas y columnas:", df.shape)
print("Columnas disponibles:")
for col in df.columns:
    print("-", col)
print("\nPrimeras 5 filas:")
print(df.head())
print("\nResumen por producto:")
print(df.groupby("producto")["cantidad_producida"].agg(["count", "sum", "mean"]).round(2))
