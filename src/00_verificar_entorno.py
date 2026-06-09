"""
00_verificar_entorno.py
Verifica que Python pueda ejecutar scripts dentro del proyecto.
"""
from pathlib import Path
import sys

BASE_DIR = Path(__file__).resolve().parent.parent
print("Verificacion del entorno")
print("------------------------")
print("Version de Python:", sys.version.split()[0])
print("Carpeta base del proyecto:", BASE_DIR)
print("Existe carpeta data:", (BASE_DIR / "data").exists())
print("Existe carpeta resultados:", (BASE_DIR / "resultados").exists())
print("Resultado: entorno base verificado.")
