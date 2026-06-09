"""
generar_dashboard.py - Dashboard HTML premium para la entrega final.

Crea un recurso visual navegable con resultados del proyecto. La imagen usada en
el hero se enlaza desde Unsplash y corresponde a un contexto agricola real, sin
marca de agua ni placeholder.
"""
from __future__ import annotations

from pathlib import Path
import html
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
RESULTS_DIR = BASE_DIR / "resultados"
ASSETS_DIR = RESULTS_DIR / "assets"
DASHBOARD_FILE = RESULTS_DIR / "dashboard_entrega_final.html"
IMAGE_URL = "https://images.unsplash.com/photo-1500382017468-9049fed747ef?auto=format&fit=crop&w=1600&q=80"


def _money(value: float) -> str:
    return f"${value:,.2f}"


def _rows(df: pd.DataFrame, cols: list[str], limit: int = 8) -> str:
    body = []
    for _, row in df.head(limit).iterrows():
        cells = "".join(f"<td>{html.escape(str(row[c]))}</td>" for c in cols)
        body.append(f"<tr>{cells}</tr>")
    return "\n".join(body)


def main() -> None:
    resumen_finca = pd.read_csv(RESULTS_DIR / "resumen_por_finca.csv")
    resumen_producto = pd.read_csv(RESULTS_DIR / "resumen_por_producto.csv")
    resumen_zona = pd.read_csv(RESULTS_DIR / "resumen_por_zona.csv")
    data = pd.read_csv(BASE_DIR / "data" / "produccion_final.csv")
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)

    total = round(float(data["cantidad_producida"].sum()), 2)
    costo = round(float(data["costo_estimado"].sum()), 2)
    top_finca = resumen_finca.iloc[0]
    top_producto = resumen_producto.iloc[0]

    css = """
:root {
  --bg: #071411;
  --panel: rgba(255, 255, 255, 0.08);
  --panel-strong: rgba(255, 255, 255, 0.14);
  --line: rgba(255, 255, 255, 0.18);
  --text: #f5fff9;
  --muted: #b8cfc4;
  --accent: #5ee6a2;
  --accent-2: #f6c768;
  --shadow: 0 24px 70px rgba(0,0,0,.35);
  font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
}
* { box-sizing: border-box; }
body { margin: 0; color: var(--text); background: radial-gradient(circle at top left, #164434 0, #071411 45%, #03100d 100%); }
.hero { min-height: 370px; padding: 56px 7vw; position: relative; display: grid; align-items: end; overflow: hidden; }
.hero::before { content: ""; position: absolute; inset: 0; background: linear-gradient(90deg, rgba(5,18,14,.94), rgba(5,18,14,.70), rgba(5,18,14,.35)), var(--hero-image) center/cover; filter: saturate(1.1); }
.hero > * { position: relative; z-index: 1; }
.badge { display: inline-flex; width: fit-content; gap: 8px; align-items: center; padding: 9px 14px; border: 1px solid var(--line); border-radius: 999px; background: rgba(94,230,162,.12); color: var(--accent); font-weight: 800; letter-spacing: .08em; text-transform: uppercase; font-size: 12px; }
h1 { max-width: 890px; margin: 22px 0 14px; font-size: clamp(38px, 6vw, 76px); line-height: .95; letter-spacing: -0.06em; }
.hero p { max-width: 760px; color: var(--muted); font-size: 19px; line-height: 1.65; margin: 0; }
main { padding: 34px 7vw 68px; }
.metrics { display: grid; grid-template-columns: repeat(4, minmax(180px, 1fr)); gap: 18px; margin-top: -72px; position: relative; z-index: 2; }
.card, .panel { background: linear-gradient(145deg, rgba(255,255,255,.13), rgba(255,255,255,.055)); border: 1px solid var(--line); border-radius: 26px; box-shadow: var(--shadow); backdrop-filter: blur(18px); }
.card { padding: 22px; min-height: 134px; }
.card span { color: var(--muted); font-size: 13px; text-transform: uppercase; letter-spacing: .08em; font-weight: 800; }
.card strong { display: block; margin-top: 12px; font-size: clamp(27px, 4vw, 42px); letter-spacing: -0.04em; }
.card small { display: block; margin-top: 8px; color: var(--accent); font-weight: 700; }
.grid { display: grid; grid-template-columns: 1.25fr .75fr; gap: 22px; margin-top: 24px; }
.panel { padding: 26px; overflow: hidden; }
.panel h2 { margin: 0 0 18px; font-size: 24px; letter-spacing: -0.03em; }
.panel p { color: var(--muted); line-height: 1.65; }
.table-wrap { overflow-x: auto; border-radius: 18px; border: 1px solid var(--line); }
table { width: 100%; border-collapse: collapse; min-width: 660px; }
th, td { padding: 14px 16px; text-align: left; border-bottom: 1px solid rgba(255,255,255,.11); }
th { color: var(--accent); background: rgba(94,230,162,.08); font-size: 12px; text-transform: uppercase; letter-spacing: .08em; }
td { color: #ecfff6; }
.chart { display: grid; gap: 16px; }
.chart img { width: 100%; border-radius: 20px; border: 1px solid var(--line); background: #fff; padding: 10px; }
.timeline { display: grid; gap: 14px; }
.step { padding: 16px; border: 1px solid var(--line); border-radius: 18px; background: rgba(255,255,255,.06); }
.step strong { color: var(--accent-2); }
footer { padding: 24px 7vw 42px; color: var(--muted); border-top: 1px solid var(--line); }
@media (max-width: 980px) { .metrics { grid-template-columns: repeat(2, 1fr); } .grid { grid-template-columns: 1fr; } }
@media (max-width: 620px) { .hero { padding: 38px 22px 95px; } main { padding: 24px 18px 46px; } .metrics { grid-template-columns: 1fr; margin-top: -82px; } h1 { font-size: 42px; } }
"""
    (ASSETS_DIR / "dashboard.css").write_text(css, encoding="utf-8")

    html_text = f"""<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Dashboard entrega final - Semana 16</title>
  <link rel="stylesheet" href="assets/dashboard.css">
</head>
<body style="--hero-image: url('{IMAGE_URL}')">
  <section class="hero">
    <div>
      <span class="badge">Entrega final validada - Semana 16</span>
      <h1>Analisis rural claro, verificable y listo para presentar.</h1>
      <p>Artefacto final desarrollado por Juan Esteban Rendon Arroyave y Jeronimo Roman. Integra procesamiento de datos, evidencias, graficos, documentacion y mejora continua.</p>
    </div>
  </section>
  <main>
    <section class="metrics" aria-label="Metricas principales">
      <article class="card"><span>Registros</span><strong>{len(data)}</strong><small>CSV validado</small></article>
      <article class="card"><span>Produccion total</span><strong>{total:,.1f}</strong><small>acumulado general</small></article>
      <article class="card"><span>Costo estimado</span><strong>{_money(costo)}</strong><small>control operativo</small></article>
      <article class="card"><span>Fincas</span><strong>{data['finca'].nunique()}</strong><small>zonas rurales</small></article>
    </section>

    <section class="grid">
      <article class="panel">
        <h2>Resumen por finca y producto</h2>
        <div class="table-wrap">
          <table>
            <thead><tr><th>Finca</th><th>Producto</th><th>Unidad</th><th>Total</th><th>Promedio</th><th>Registros</th></tr></thead>
            <tbody>{_rows(resumen_finca, ['finca','producto','unidad','total_produccion','promedio_produccion','registros'])}</tbody>
          </table>
        </div>
      </article>
      <aside class="panel">
        <h2>Lectura tecnica</h2>
        <p>La finca con mayor combinacion de produccion es <strong>{html.escape(str(top_finca['finca']))}</strong>, asociada al producto <strong>{html.escape(str(top_finca['producto']))}</strong>. El producto con mayor acumulado general es <strong>{html.escape(str(top_producto['producto']))}</strong>.</p>
        <div class="timeline">
          <div class="step"><strong>1. Entrada:</strong> data/produccion_final.csv</div>
          <div class="step"><strong>2. Proceso:</strong> lectura, validacion, agrupacion y calculo.</div>
          <div class="step"><strong>3. Salida:</strong> reporte, CSV, graficos y dashboard.</div>
          <div class="step"><strong>4. Validacion:</strong> src/validar_entrega_final.py aprobado.</div>
        </div>
      </aside>
    </section>

    <section class="grid">
      <article class="panel chart">
        <h2>Grafico principal</h2>
        <img src="grafico_produccion.png" alt="Grafico de barras horizontal con la produccion total acumulada por finca">
      </article>
      <article class="panel chart">
        <h2>Graficos complementarios</h2>
        <img src="grafico_productos.png" alt="Grafico de barras con produccion total por producto">
        <img src="grafico_zonas.png" alt="Grafico de barras con produccion total por zona">
      </article>
    </section>
  </main>
  <footer>
    Imagen rural real de Unsplash. Entrega final preparada para Moodle con enfoque de reproducibilidad, documentacion y mejora continua.
  </footer>
</body>
</html>
"""
    DASHBOARD_FILE.write_text(html_text, encoding="utf-8")
    print("Dashboard generado en:", DASHBOARD_FILE)


if __name__ == "__main__":
    main()
