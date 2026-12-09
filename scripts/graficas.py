"""Genera las 4 graficas del reporte general.

Se corre desde la carpeta principal del repo, al final de todo:
    python -m pip install matplotlib numpy
    python scripts/graficas.py

Lee (los que existan):
    med_base1w_r*.json, med_2w_r*.json, med_4w_r*.json   resultados de la medicion
    queue.json                                           copia de la cola del coordinador
    data/processed/recortes.npy y recortes_labels.npy    para los ejemplos de recortes
Escribe en la carpeta reporte/:
    1_tiempos.png, 2_lineal_vs_mlp.png, 3_matriz_confusion.png, 4_ejemplos_recortes.png
"""
import argparse
import json
import statistics
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

CLASES_AGRUPADAS = ["vehículo", "peatón", "otros"]
CONFIGS = (("Base\n(sin distribuir)", "base"), ("1 nodo", "w1"), ("2 nodos", "w2"), ("4 nodos", "w4"))


def leer(ruta):
    ruta = Path(ruta)
    return json.loads(ruta.read_text(encoding="utf-8")) if ruta.is_file() else None


# Semillas de la medicion (Fase 2 del plan) y a que configuracion pertenecen.
SEMILLAS = {101: "w1", 102: "w1", 103: "w1", 211: "w2", 212: "w2", 213: "w2", 411: "w4", 412: "w4", 413: "w4"}
TOTAL_REFERENCIA = 34


def numero(valor):
    return None if valor in (None, "") else int(valor)


def semilla(job):
    return numero(job.get("seed", job.get("config", {}).get("seed")))


def tiempos_de_cola(trabajos):
    """Tiempo de cada corrida distribuida medido con la cola: del primer envio al ultimo trabajo terminado.
    Solo cuenta corridas con sus 34 trabajos terminados; devuelve tambien las que van en curso."""
    grupos = {}
    for job in trabajos:
        s = semilla(job)
        if s in SEMILLAS:
            grupos.setdefault(s, []).append(job)
    listos, en_curso = {}, {}
    for s, jobs in sorted(grupos.items()):
        hechos = [j for j in jobs if j.get("state") in ("COMPLETED", "FAILED") and numero(j.get("total_duration_ms"))]
        if len(hechos) >= TOTAL_REFERENCIA:
            inicio = min(numero(j["submitted_unix_ms"]) for j in hechos)
            fin = max(numero(j["submitted_unix_ms"]) + numero(j["total_duration_ms"]) for j in hechos)
            listos.setdefault(SEMILLAS[s], []).append((fin - inicio) / 1000)
        else:
            en_curso[s] = (len(hechos), TOTAL_REFERENCIA)
    return listos, en_curso


def tiempos(carpeta, trabajos=()):
    """Segundos de cada repeticion por configuracion: {'base': [...], 'w1': [...], ...}.
    Usa los med_*.json si existen; si no, calcula los distribuidos con la cola del coordinador."""
    datos = {clave: [] for _, clave in CONFIGS}
    for r in range(1, 10):
        a = leer(carpeta / f"med_base1w_r{r}.json")
        if a:
            if a.get("baseline"):
                datos["base"].append(a["baseline"]["seconds"])
            if a.get("distributed"):
                datos["w1"].append(a["distributed"]["seconds"])
        for clave, nombre in (("w2", f"med_2w_r{r}.json"), ("w4", f"med_4w_r{r}.json")):
            b = leer(carpeta / nombre)
            if b and b.get("distributed"):
                datos[clave].append(b["distributed"]["seconds"])
    desde_cola, _ = tiempos_de_cola(trabajos)
    for clave, valores in desde_cola.items():
        if not datos[clave]:
            datos[clave] = valores
    return datos


def resumen_tiempos(datos):
    filas = []
    base = statistics.mean(datos["base"]) if datos["base"] else None
    for etiqueta, clave in CONFIGS:
        v = datos[clave]
        if not v:
            continue
        m = statistics.mean(v)
        filas.append({"config": etiqueta.replace("\n", " "), "clave": clave, "reps": v, "promedio": m,
                      "desv": statistics.stdev(v) if len(v) > 1 else 0.0,
                      "reduccion": None if base is None or clave == "base" else (base - m) / base * 100})
    return filas


def trabajos_referencia(carpeta, trabajos=()):
    """Trabajos del conjunto de referencia (R0): de los med_*.json, o de la cola con la semilla 101."""
    for nombre in ["med_base1w_r1.json", "med_2w_r1.json", "med_4w_r1.json"]:
        a = leer(carpeta / nombre)
        if a and a.get("distributed"):
            return a["distributed"]["jobs"]
    for s in SEMILLAS:
        jobs = [j for j in trabajos if semilla(j) == s]
        if jobs:
            return jobs
    return []


def trabajos_cola(ruta_cola):
    cola = leer(ruta_cola)
    return cola["jobs"] if cola else []


def metricas(job):
    m = job.get("metrics")
    if m is None and job.get("metrics_json"):
        m = json.loads(job["metrics_json"])
    return m


def tipo(job):
    return job.get("model_type") or job.get("config", {}).get("model_type")


def hiper(job):
    if "hyperparameters" in job:
        return job["hyperparameters"]
    crudo = job.get("config", {}).get("hyperparameters", {})
    return {k: json.loads(v) if isinstance(v, str) else v for k, v in crudo.items()}


def completados(jobs):
    return [j for j in jobs if j.get("state") == "COMPLETED" and metricas(j)]


def mejores(jobs):
    """Mejor trabajo de cada tipo: menor RMSE de validacion o mayor exactitud."""
    salida = {}
    hechos = completados(jobs)
    for modelo in ("linear_regression", "mlp"):
        candidatos = [j for j in hechos if tipo(j) == modelo]
        if candidatos:
            salida[modelo] = min(candidatos, key=lambda j: metricas(j)["val"]["rmse"])
    cnns = [j for j in hechos if tipo(j) == "cnn"]
    if cnns:
        salida["cnn"] = max(cnns, key=lambda j: metricas(j)["val"]["accuracy"])
    return salida


def nombres_clases(metricas_cnn, data_dir, n):
    if metricas_cnn.get("classes"):
        return list(metricas_cnn["classes"])
    archivo = leer(Path(data_dir) / "classes.json")
    if archivo and len(archivo) == n:
        return archivo
    return CLASES_AGRUPADAS if n == 3 else [f"clase {i}" for i in range(n)]


def grafica_tiempos(datos, destino):
    filas = resumen_tiempos(datos)
    if not filas:
        print("  (sin archivos med_*.json: no se hizo la grafica de tiempos)")
        return False
    etiquetas = [e for e, c in CONFIGS if datos[c]]
    promedios = [f["promedio"] for f in filas]
    desv = [f["desv"] for f in filas]
    fig, ax = plt.subplots(figsize=(7.5, 4.4))
    colores = ["#8c8c8c" if f["clave"] == "base" else "#3b6ea8" for f in filas]
    barras = ax.bar(etiquetas, promedios, yerr=desv, capsize=6, color=colores, edgecolor="black", linewidth=0.6)
    alto = max(p + d for p, d in zip(promedios, desv))
    for barra, f in zip(barras, filas):
        texto = f"{f['promedio']:.1f} s"
        if f["reduccion"] is not None:
            texto += f"\n{abs(f['reduccion']):.0f} % {'menos' if f['reduccion'] >= 0 else 'más'}"
        ax.text(barra.get_x() + barra.get_width() / 2, f["promedio"] + f["desv"] + alto * 0.02, texto,
                ha="center", va="bottom", fontsize=9)
    reps = max(len(f["reps"]) for f in filas)
    ax.set_ylabel("Tiempo total de los 34 trabajos (s)")
    if not datos["base"]:
        ax.text(0.01, 0.97, "La base aparece cuando Eli comparta sus med_base1w_r*.json", transform=ax.transAxes,
                fontsize=8, va="top", color="#555")
    ax.set_title("Reducción de tiempo al repartir el trabajo entre nodos"
                 + (f"\nPromedio de {reps} repeticiones; la línea negra es la desviación estándar" if reps > 1 else ""),
                 fontsize=10)
    ax.set_ylim(0, alto * 1.25)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(destino, dpi=200)
    plt.close(fig)
    return True


def grafica_lineal_vs_mlp(jobs, destino):
    hechos = [j for j in completados(jobs) if tipo(j) in ("linear_regression", "mlp")]
    if not hechos:
        print("  (sin trabajos de regresion lineal o MLP: no se hizo la comparacion)")
        return False
    hechos.sort(key=lambda j: metricas(j)["val"]["rmse"])

    def etiqueta(j):
        h = hiper(j)
        if tipo(j) == "linear_regression":
            return f"Lineal {h.get('variant', 'ridge')} α={h.get('alpha', 1)}"
        capas = "-".join(str(c) for c in h.get("hidden_layers", [32, 16]))
        return f"MLP [{capas}] lr={h.get('learning_rate', 0.001)} ép={h.get('epochs', 5)}"

    rmse = [metricas(j)["val"]["rmse"] for j in hechos]
    colores = ["#d17a22" if tipo(j) == "linear_regression" else "#3b6ea8" for j in hechos]
    fig, ax = plt.subplots(figsize=(8, max(3.5, 0.28 * len(hechos) + 1.2)))
    y = range(len(hechos))
    ax.barh(list(y), rmse, color=colores, edgecolor="black", linewidth=0.4)
    ax.set_yticks(list(y), [etiqueta(j) for j in hechos], fontsize=7.5)
    ax.invert_yaxis()
    for i, (valor, j) in enumerate(zip(rmse, hechos)):
        ax.text(valor, i, f" {valor:.1f}  (R² {metricas(j)['val']['r2']:.2f})", va="center", fontsize=7)
    ax.set_xlim(0, max(rmse) * 1.3)
    ax.set_xlabel("RMSE en validación (puntos de LiDAR, menor es mejor)")
    ax.set_title("Regresión lineal contra MLP en el conjunto de referencia", fontsize=10)
    from matplotlib.patches import Patch
    ax.legend(handles=[Patch(color="#d17a22", label="Regresión lineal"), Patch(color="#3b6ea8", label="MLP")],
              loc="upper right", fontsize=8)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(destino, dpi=200)
    plt.close(fig)
    return True


def grafica_matriz(jobs, data_dir, destino):
    mejor = mejores(jobs).get("cnn")
    if mejor is None:
        print("  (sin CNN terminadas: no se hizo la matriz)")
        return None
    m_cnn = metricas(mejor)["test"]
    matriz = np.array(m_cnn["confusion_matrix"])
    nombres = nombres_clases(m_cnn, data_dir, len(matriz))
    if len(matriz) > 3:  # modo de todas las clases: quitar clases que no aparecen en prueba
        usar = [i for i in range(len(matriz)) if matriz[i].sum() > 0 or matriz[:, i].sum() > 0]
        matriz = matriz[np.ix_(usar, usar)]
        nombres = [nombres[i] for i in usar]
    n = len(matriz)
    filas = matriz.sum(axis=1, keepdims=True)
    porcentaje = np.divide(matriz, filas, out=np.zeros(matriz.shape, dtype=float), where=filas > 0)
    lado = max(5.2, 0.55 * n + 2)
    fig, ax = plt.subplots(figsize=(lado, lado * 0.9))
    imagen = ax.imshow(porcentaje, cmap="Blues", vmin=0, vmax=1)
    fuente = 10 if n <= 3 else max(5, 9 - n // 4)
    for i in range(n):
        for k in range(n):
            color = "white" if porcentaje[i, k] > 0.55 else "black"
            texto = f"{matriz[i, k]}\n({porcentaje[i, k] * 100:.0f} %)" if n <= 6 else f"{matriz[i, k]}"
            if n <= 6 or matriz[i, k]:
                ax.text(k, i, texto, ha="center", va="center", color=color, fontsize=fuente)
    ax.set_xticks(range(n), nombres, rotation=0 if n <= 3 else 90, fontsize=9 if n <= 3 else 7)
    ax.set_yticks(range(n), nombres, fontsize=9 if n <= 3 else 7)
    ax.set_xlabel("Clase predicha")
    ax.set_ylabel("Clase real")
    fig.colorbar(imagen, ax=ax, fraction=0.046, pad=0.04, label="% de la fila")
    h = hiper(mejor)
    config = ", ".join(f"{k} {v}" for k, v in h.items()) or "valores por defecto"
    ax.set_title(f"Matriz de confusión de la mejor CNN ({n}×{n}, conjunto de prueba)\n{config} · exactitud "
                 f"{m_cnn['accuracy']:.3f}", fontsize=9.5)
    fig.tight_layout()
    fig.savefig(destino, dpi=200)
    plt.close(fig)
    return mejor


def grafica_recortes(data_dir, destino, por_clase=6):
    data_dir = Path(data_dir)
    if Path(destino).is_file():  # los recortes no cambian: se dibuja una sola vez
        return True
    if not (data_dir / "recortes.npy").is_file() or not (data_dir / "recortes_labels.npy").is_file():
        print(f"  (no encontre los recortes en {data_dir}: no se hizo la grafica de ejemplos)")
        return False
    imagenes = np.load(data_dir / "recortes.npy", mmap_mode="r")
    etiquetas = np.load(data_dir / "recortes_labels.npy")["label"]
    clases = sorted(int(c) for c in np.unique(etiquetas))
    nombres = nombres_clases({}, data_dir, max(clases) + 1)
    rng = np.random.default_rng(0)
    fig, ejes = plt.subplots(len(clases), por_clase, figsize=(por_clase * 1.15, len(clases) * 1.25 + 0.4),
                             squeeze=False)
    for fila, clase in enumerate(clases):
        indices = np.flatnonzero(etiquetas == clase)
        elegidos = rng.choice(indices, size=min(por_clase, len(indices)), replace=False)
        for columna in range(por_clase):
            eje = ejes[fila][columna]
            eje.axis("off")
            if columna < len(elegidos):
                eje.imshow(imagenes[elegidos[columna]])
        ejes[fila][0].set_title(f"{nombres[clase]}  ({len(indices)} recortes)", fontsize=8, loc="left")
    fig.suptitle("Ejemplos de recortes de 64×64 por categoría", fontsize=10)
    fig.tight_layout()
    fig.savefig(destino, dpi=150)
    plt.close(fig)
    return True


def generar(carpeta=".", cola="queue.json", data_dir="data/processed", salida="reporte"):
    carpeta, salida = Path(carpeta), Path(salida)
    salida.mkdir(parents=True, exist_ok=True)
    cola_jobs = trabajos_cola(cola)
    referencia = trabajos_referencia(carpeta, cola_jobs)
    todos = cola_jobs or referencia
    hechas = {}
    print("Generando graficas en", salida.resolve())
    if grafica_tiempos(tiempos(carpeta, cola_jobs), salida / "1_tiempos.png"):
        hechas["tiempos"] = "1_tiempos.png"
    if grafica_lineal_vs_mlp(referencia or todos, salida / "2_lineal_vs_mlp.png"):
        hechas["lineal_vs_mlp"] = "2_lineal_vs_mlp.png"
    if grafica_matriz(todos, data_dir, salida / "3_matriz_confusion.png") is not None:
        hechas["matriz"] = "3_matriz_confusion.png"
    if grafica_recortes(data_dir, salida / "4_ejemplos_recortes.png"):
        hechas["recortes"] = "4_ejemplos_recortes.png"
    for nombre in hechas.values():
        print("  listo:", nombre)
    return hechas


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--carpeta", default=".", help="donde estan los med_*.json")
    parser.add_argument("--cola", default="queue.json", help="copia de /state/queue.json del coordinador")
    parser.add_argument("--datos", default="data/processed")
    parser.add_argument("--salida", default="reporte")
    a = parser.parse_args()
    generar(a.carpeta, a.cola, a.datos, a.salida)
