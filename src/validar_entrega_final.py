"""
validar_entrega_final.py
Valida si el artefacto final cumple requisitos minimos.
No corrige el proyecto. Solo informa que falta.
"""
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
checks = []

def ok(cond, msg_ok, msg_fail):
    if cond:
        checks.append((True, msg_ok))
    else:
        checks.append((False, msg_fail))

readme = BASE_DIR / "README.md"
reporte = BASE_DIR / "resultados" / "reporte_final.txt"
resumen = BASE_DIR / "resultados" / "resumen_por_finca.csv"
grafico = BASE_DIR / "resultados" / "grafico_produccion.png"
dashboard = BASE_DIR / "resultados" / "dashboard_entrega_final.html"
dashboard_css = BASE_DIR / "resultados" / "assets" / "dashboard.css"
mapa = BASE_DIR / "evidencias" / "mapa_conceptual_semana16.png"
capturas_dir = BASE_DIR / "evidencias" / "capturas"
pruebas = BASE_DIR / "evidencias" / "pruebas.md"
bitacora = BASE_DIR / "evidencias" / "bitacora_mejoras.md"
reflexion = BASE_DIR / "evidencias" / "reflexion_transferencia.md"
retro = BASE_DIR / "evidencias" / "retroalimentacion_recibida.md"

ok(readme.exists(), "README encontrado.", "Falta README.md.")
if readme.exists():
    text = readme.read_text(encoding="utf-8", errors="ignore")
    ok("TODO" not in text, "README no contiene TODO pendientes.", "README todavia contiene TODO pendientes.")
    ok("python src/main.py" in text, "README explica ejecucion de main.py.", "README no explica el comando python src/main.py.")

ok(reporte.exists() and reporte.stat().st_size > 50, "Reporte final generado.", "Falta resultados/reporte_final.txt o esta vacio.")
ok(resumen.exists() and resumen.stat().st_size > 50, "Resumen CSV generado.", "Falta resultados/resumen_por_finca.csv o esta vacio.")
ok(grafico.exists() and grafico.stat().st_size > 1000, "Grafico final generado.", "Falta resultados/grafico_produccion.png o esta vacio.")
ok(dashboard.exists() and dashboard.stat().st_size > 1000, "Dashboard visual generado.", "Falta resultados/dashboard_entrega_final.html o esta vacio.")
ok(dashboard_css.exists() and dashboard_css.stat().st_size > 1000, "CSS premium del dashboard generado.", "Falta resultados/assets/dashboard.css o esta vacio.")
ok(mapa.exists() and mapa.stat().st_size > 1000, "Mapa conceptual generado.", "Falta evidencias/mapa_conceptual_semana16.png.")
ok(capturas_dir.exists() and len(list(capturas_dir.glob("*.png"))) >= 6, "Capturas de pantalla agregadas.", "Faltan capturas de pantalla en evidencias/capturas/.")

for f, label in [(pruebas,"pruebas"),(bitacora,"bitacora de mejoras"),(reflexion,"reflexion y transferencia"),(retro,"retroalimentacion recibida")]:
    ok(f.exists() and f.stat().st_size > 100, f"Archivo de {label} completado.", f"Falta completar evidencias/{f.name}.")

if resumen.exists():
    try:
        df = pd.read_csv(resumen)
        needed = {"finca", "producto", "total_produccion", "promedio_produccion", "registros"}
        ok(needed.issubset(set(df.columns)), "Resumen tiene columnas tecnicas esperadas.", "Resumen no tiene las columnas esperadas.")
        ok(len(df) >= 6, "Resumen contiene suficientes filas.", "Resumen parece incompleto.")
    except Exception as e:
        ok(False, "Resumen legible.", f"No se pudo leer resumen_por_finca.csv: {e}")

print("VALIDACION DE ENTREGA FINAL")
print("---------------------------")
for passed, message in checks:
    print(("OK  " if passed else "FALTA"), "-", message)

passed_count = sum(1 for passed, _ in checks if passed)
print("\nResultado:", passed_count, "de", len(checks), "criterios cumplidos.")
if passed_count == len(checks):
    print("Entrega lista para revision.")
else:
    print("Aun hay elementos por corregir antes de entregar.")
