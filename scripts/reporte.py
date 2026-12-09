"""Arma el reporte general del proyecto: REPORTE_GENERAL.md y REPORTE_GENERAL.html.

Se corre desde la carpeta principal del repo, al final de todo:
    python scripts/reporte.py

Usa (los que existan):
    med_*.json          resultados de la medicion (tiempos y conjunto de referencia)
    queue.json          copia de la cola del coordinador, con TODOS los trabajos e intentos
    nodos.json          opcional: {"58ccf6eb93f4": "David - Snapdragon X Elite", ...}
    data/processed      para la grafica de ejemplos de recortes
Genera las graficas con scripts/graficas.py.

Modo en vivo (mientras se hacen las pruebas), en la laptop del coordinador:
    python scripts/reporte.py --vivo 30
Cada 30 s copia la cola del coordinador (docker compose cp) y vuelve a generar todo.
El .html se recarga solo en el navegador. Ctrl + C para detenerlo.
"""
import argparse
import base64
import html
import json
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import graficas as g  # noqa: E402

NOMBRES_MODELO = {"linear_regression": "Regresión lineal", "mlp": "MLP", "cnn": "CNN"}


def numero(valor):
    return None if valor in (None, "") else int(valor)


def hora(ms):
    return datetime.fromtimestamp(ms / 1000).strftime("%d/%m %H:%M:%S") if ms else "—"


def corto(texto, n=12):
    return (texto or "—")[:n]


def params(job):
    h = g.hiper(job)
    return ", ".join(f"{k}={json.dumps(v)}" for k, v in h.items()) or "por defecto"


def resumen_metricas(job, parte="val"):
    m = g.metricas(job)
    if not m or parte not in m:
        return "—"
    m = m[parte]
    if "accuracy" in m:
        return f"exactitud {m['accuracy']:.3f}"
    return f"RMSE {m['rmse']:.2f}, R² {m['r2']:.3f}"


def todos_los_trabajos(carpeta, cola):
    trabajos = g.trabajos_cola(cola)
    if trabajos:
        return trabajos, "queue.json (todos los trabajos del coordinador)"
    vistos = {}
    for archivo in sorted(Path(carpeta).glob("med_*.json")):
        datos = g.leer(archivo)
        for job in (datos.get("distributed") or {}).get("jobs", []):
            vistos[job["job_id"]] = job
    return list(vistos.values()), "archivos med_*.json (solo la medición; para todo, copiar queue.json)"


def intentos(job):
    """Una fila por intento, con hora de inicio y fin cuando se puede saber."""
    lista = job.get("execution_attempts") or []
    enviado = numero(job.get("submitted_unix_ms"))
    total = numero(job.get("total_duration_ms"))
    fin = enviado + total if enviado is not None and total is not None else None
    filas = []
    for i, a in enumerate(lista):
        duracion = numero(a.get("duration_ms"))
        ultimo = i == len(lista) - 1 and a.get("state") in ("COMPLETED", "FAILED")
        inicio = fin - duracion if ultimo and fin is not None and duracion is not None else None
        filas.append({"numero": numero(a.get("number")) or i + 1, "worker": a.get("worker_id", ""),
                      "estado": a.get("state", "—"), "inicio": inicio, "fin": fin if ultimo else None,
                      "duracion": duracion})
    if not filas:
        filas.append({"numero": numero(job.get("attempt")) or 0, "worker": job.get("worker_id", ""),
                      "estado": job.get("state", "—"), "inicio": None, "fin": None, "duracion": None})
    return filas


def nodos(trabajos, nombres):
    tabla = {}
    for job in trabajos:
        for a in intentos(job):
            if not a["worker"]:
                continue
            clave = a["worker"][:12]
            fila = tabla.setdefault(clave, {"intentos": 0, "completados": 0, "reasignados": 0, "ms": 0})
            fila["intentos"] += 1
            fila["completados"] += a["estado"] == "COMPLETED"
            fila["reasignados"] += a["estado"] == "REASSIGNED"
            fila["ms"] += a["duracion"] or 0
    return [[clave, nombres.get(clave, "—"), f["intentos"], f["completados"], f["reasignados"],
             f"{f['ms'] / 1000:.1f}"] for clave, f in sorted(tabla.items(), key=lambda x: -x[1]["completados"])]


class Documento:
    def __init__(self):
        self.md, self.html = [], []

    def titulo(self, texto, nivel=2):
        self.md.append(f"{'#' * nivel} {texto}\n")
        self.html.append(f"<h{nivel}>{html.escape(texto)}</h{nivel}>")

    def parrafo(self, texto):
        self.md.append(texto + "\n")
        self.html.append(f"<p>{html.escape(texto)}</p>")

    def tabla(self, encabezado, filas):
        if not filas:
            self.parrafo("(sin datos)")
            return
        celda = lambda x: str(x).replace("|", "/").replace("\n", " ")
        self.md.append("| " + " | ".join(encabezado) + " |")
        self.md.append("| " + " | ".join("---" for _ in encabezado) + " |")
        self.md.extend("| " + " | ".join(celda(c) for c in f) + " |" for f in filas)
        self.md.append("")
        cuerpo = "".join("<tr>" + "".join(f"<td>{html.escape(str(c))}</td>" for c in f) + "</tr>" for f in filas)
        self.html.append("<table><thead><tr>" + "".join(f"<th>{html.escape(h)}</th>" for h in encabezado)
                         + f"</tr></thead><tbody>{cuerpo}</tbody></table>")

    def imagen(self, ruta, pie):
        self.md.append(f"![{pie}]({ruta.as_posix()})\n\n*{pie}*\n")
        datos = base64.b64encode(ruta.read_bytes()).decode()
        self.html.append(f'<figure><img src="data:image/png;base64,{datos}" alt="{html.escape(pie)}">'
                         f"<figcaption>{html.escape(pie)}</figcaption></figure>")


ESTILO = """body{font-family:Calibri,Arial,sans-serif;max-width:1100px;margin:24px auto;padding:0 16px;color:#222}
table{border-collapse:collapse;margin:8px 0 18px;font-size:13px}th,td{border:1px solid #999;padding:4px 7px;text-align:left}
th{background:#eee}figure{margin:12px 0 24px}img{max-width:100%;border:1px solid #ddd}figcaption{font-style:italic;font-size:13px}
h1{font-size:24px}h2{font-size:19px;margin-top:30px}"""


def copiar_cola(destino):
    resultado = subprocess.run(["docker", "compose", "cp", "coordinator:/state/queue.json", str(destino)],
                               capture_output=True, text=True)
    if resultado.returncode != 0:
        print("  no pude copiar la cola del coordinador:", (resultado.stderr or resultado.stdout).strip()[:200])


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--carpeta", default=".")
    p.add_argument("--cola", default="queue.json")
    p.add_argument("--nodos", default="nodos.json")
    p.add_argument("--datos", default="data/processed")
    p.add_argument("--salida", default="reporte")
    p.add_argument("--vivo", type=int, metavar="SEGUNDOS",
                   help="regenerar cada tantos segundos copiando la cola del coordinador")
    a = p.parse_args()
    if not a.vivo:
        generar_reporte(a)
        return
    print(f"Modo en vivo: se actualiza cada {a.vivo} s. Abre REPORTE_GENERAL.html en el navegador. Ctrl + C para salir.")
    try:
        while True:
            copiar_cola(a.cola)
            generar_reporte(a)
            print(f"  actualizado {datetime.now():%H:%M:%S}")
            time.sleep(a.vivo)
    except KeyboardInterrupt:
        print("Detenido. El ultimo reporte quedo guardado.")


def generar_reporte(a):
    salida = Path(a.salida)
    graficas = g.generar(a.carpeta, a.cola, a.datos, salida)
    trabajos, fuente = todos_los_trabajos(a.carpeta, a.cola)
    nombres = {k[:12]: v for k, v in (g.leer(a.nodos) or {}).items()}
    d = Documento()
    d.titulo("Reporte general – Pipelines de ML y DL distribuidos", 1)
    d.parrafo(f"Generado el {datetime.now():%d/%m/%Y %H:%M}. Trabajos tomados de: {fuente}. "
              f"Total de trabajos: {len(trabajos)}.")

    d.titulo("1. Nodos que participaron")
    d.parrafo("Cada worker se identifica por los primeros 12 caracteres de su contenedor. "
              "Un mismo equipo puede aparecer más de una vez si su contenedor se recreó.")
    d.tabla(["Nodo", "Quién", "Intentos", "Completados", "Reasignados", "Tiempo entrenando (s)"],
            nodos(trabajos, nombres))

    d.titulo("2. Mejor modelo de cada tipo")
    d.parrafo("Regresión lineal y MLP: menor RMSE en validación. CNN: mayor exactitud en validación.")
    filas = []
    for modelo, job in g.mejores(trabajos).items():
        ultimo = intentos(job)[-1]
        filas.append([NOMBRES_MODELO[modelo], corto(job["job_id"]), params(job), resumen_metricas(job, "val"),
                      resumen_metricas(job, "test"), nombres.get(ultimo["worker"][:12], corto(ultimo["worker"]))])
    d.tabla(["Modelo", "job_id", "Hiperparámetros", "Validación", "Prueba", "Worker"], filas)

    d.titulo("3. Tiempos del conjunto de referencia (34 trabajos)")
    resumen = g.resumen_tiempos(g.tiempos(Path(a.carpeta), trabajos))
    _, en_curso = g.tiempos_de_cola(trabajos)
    if en_curso:
        d.parrafo("Corridas en curso: " + ", ".join(f"semilla {s} ({h}/{t} trabajos)" for s, (h, t) in en_curso.items())
                  + ".")
    reps = max((len(f["reps"]) for f in resumen), default=0)
    d.tabla(["Configuración"] + [f"Rep. {i + 1} (s)" for i in range(reps)]
            + ["Promedio (s)", "Desv. est. (s)", "Reducción"],
            [[f["config"]] + [f"{x:.1f}" for x in f["reps"]] + ["—"] * (reps - len(f["reps"]))
             + [f"{f['promedio']:.1f}", f"{f['desv']:.1f}",
                "—" if f["reduccion"] is None else f"{f['reduccion']:.1f} %"] for f in resumen])
    d.parrafo("Reducción = (tiempo base − tiempo distribuido) / tiempo base × 100.")

    d.titulo("4. Gráficas")
    pies = {"tiempos": "Figura 1. Reducción de tiempo con 1, 2 y 4 nodos",
            "lineal_vs_mlp": "Figura 2. Regresión lineal contra MLP (RMSE en validación)",
            "matriz": "Figura 3. Matriz de confusión de la mejor CNN",
            "recortes": "Figura 4. Ejemplos de recortes de cada categoría"}
    for clave, pie in pies.items():
        if clave in graficas:
            d.imagen(salida / graficas[clave], pie)

    d.titulo("5. Detalle de todos los trabajos")
    d.parrafo("Una fila por intento. Inicio y fin solo se conocen para el intento que terminó (se calculan con la "
              "hora de envío, la duración total y la duración del intento); los intentos reasignados no tienen "
              "hora porque el worker no alcanzó a reportar.")
    detalle = []
    for job in sorted(trabajos, key=lambda j: numero(j.get("submitted_unix_ms")) or 0):
        config = job.get("config", {})
        semilla = job.get("seed", config.get("seed", 0))
        for i in intentos(job):
            detalle.append([corto(job["job_id"]), NOMBRES_MODELO.get(g.tipo(job), g.tipo(job)), params(job), semilla,
                            job.get("state", "—"), i["numero"],
                            nombres.get(i["worker"][:12], corto(i["worker"])), hora(i["inicio"]), hora(i["fin"]),
                            "—" if i["duracion"] is None else f"{i['duracion'] / 1000:.1f}",
                            resumen_metricas(job, "val") if i["estado"] == "COMPLETED" else "—"])
    d.tabla(["job_id", "Modelo", "Hiperparámetros", "Semilla", "Estado final", "Intento", "Worker", "Inicio",
             "Fin", "Duración (s)", "Métricas (val)"], detalle)

    Path("REPORTE_GENERAL.md").write_text("\n".join(d.md), encoding="utf-8")
    refresco = f"<meta http-equiv='refresh' content='{a.vivo}'>" if a.vivo else ""
    Path("REPORTE_GENERAL.html").write_text(
        f"<!DOCTYPE html><html lang='es'><head><meta charset='utf-8'><title>Reporte general</title>{refresco}"
        f"<style>{ESTILO}</style></head><body>{''.join(d.html)}</body></html>", encoding="utf-8")
    print("Listo: REPORTE_GENERAL.md y REPORTE_GENERAL.html")


if __name__ == "__main__":
    main()
