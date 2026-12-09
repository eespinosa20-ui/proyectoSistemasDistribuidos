"""Genera la grafica de tiempos y la matriz de confusion para el reporte.

Uso (en la carpeta del repo, donde estan los archivos med_*.json):
    python -m pip install matplotlib
    python graficas.py
Crea grafica_tiempos.png y matriz_confusion.png.
"""
import json
import statistics
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

CLASES = ["Vehículo", "Peatón", "Otros"]


def leer(nombre):
    ruta = Path(nombre)
    return json.loads(ruta.read_text(encoding="utf-8")) if ruta.exists() else None


def tiempos():
    datos = {"Base\n(sin distribuir)": [], "1 worker": [], "2 workers": [], "4 workers": []}
    for r in (1, 2, 3):
        a = leer(f"med_base1w_r{r}.json")
        if a:
            datos["Base\n(sin distribuir)"].append(a["baseline"]["seconds"])
            datos["1 worker"].append(a["distributed"]["seconds"])
        for clave, archivo in (("2 workers", f"med_2w_r{r}.json"), ("4 workers", f"med_4w_r{r}.json")):
            b = leer(archivo)
            if b:
                datos[clave].append(b["distributed"]["seconds"])
    datos = {k: v for k, v in datos.items() if v}
    nombres = list(datos)
    promedios = [statistics.mean(v) for v in datos.values()]
    desviaciones = [statistics.stdev(v) if len(v) > 1 else 0 for v in datos.values()]
    base = promedios[0]
    reps = max(len(v) for v in datos.values())

    fig, ax = plt.subplots(figsize=(7, 4.2))
    barras = ax.bar(nombres, promedios, yerr=desviaciones, capsize=6,
                    color=["#9e9e9e"] + ["#4a6fa5"] * (len(nombres) - 1), edgecolor="black", linewidth=0.6)
    for i, (barra, valor) in enumerate(zip(barras, promedios)):
        red = (base - valor) / base * 100
        texto = f"{valor:.1f} s" if i == 0 else f"{valor:.1f} s\n({abs(red):.0f} % {'menos' if red >= 0 else 'más'})"
        ax.text(barra.get_x() + barra.get_width() / 2, valor + desviaciones[i] + base * 0.02, texto,
                ha="center", va="bottom", fontsize=9)
    ax.set_ylabel("Tiempo total de los 34 trabajos (s)")
    titulo = "Tiempo del conjunto de referencia según el número de workers"
    ax.set_title(titulo + (f"\nPromedio de {reps} repeticiones; la línea es la desviación estándar" if reps > 1 else ""),
                 fontsize=10)
    ax.set_ylim(0, max(p + d for p, d in zip(promedios, desviaciones)) * 1.22)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig("grafica_tiempos.png", dpi=200)
    print("Listo: grafica_tiempos.png")
    for n, p, d in zip(nombres, promedios, desviaciones):
        print(f"  {n.replace(chr(10), ' '):22s} promedio {p:7.1f} s   desv {d:5.1f} s")


def matriz():
    a = leer("med_base1w_r1.json")
    if not a:
        print("No encontre med_base1w_r1.json, no se hizo la matriz")
        return
    cnns = [j for j in a["distributed"]["jobs"] if j["model_type"] == "cnn" and j.get("metrics")]
    mejor = max(cnns, key=lambda j: j["metrics"]["val"]["accuracy"])
    m = mejor["metrics"]["test"]["confusion_matrix"]
    fig, ax = plt.subplots(figsize=(5.2, 4.4))
    porcentajes = [[v / sum(fila) if sum(fila) else 0 for v in fila] for fila in m]
    ax.imshow(porcentajes, cmap="Greys", vmin=0, vmax=1)
    for i, fila in enumerate(m):
        total = sum(fila)
        for k, valor in enumerate(fila):
            color = "white" if porcentajes[i][k] > 0.55 else "black"
            ax.text(k, i, f"{valor}\n({valor / total * 100:.0f} %)", ha="center", va="center", color=color, fontsize=10)
    ax.set_xticks(range(3), CLASES)
    ax.set_yticks(range(3), CLASES)
    ax.set_xlabel("Clase predicha")
    ax.set_ylabel("Clase real")
    p = mejor["hyperparameters"]
    config = ", ".join(f"{k} {v}" for k, v in p.items())
    ax.set_title(f"Matriz de confusión de la CNN (conjunto de prueba)\n{config} · exactitud "
                 f"{mejor['metrics']['test']['accuracy']:.3f}", fontsize=9.5)
    fig.tight_layout()
    fig.savefig("matriz_confusion.png", dpi=200)
    print(f"Listo: matriz_confusion.png  (CNN {mejor['job_id'][:12]}..., {config})")
    print("  El porcentaje (y el tono de gris) de cada celda es sobre su fila: de los objetos de esa clase real, cuantos cayeron ahi.")


if __name__ == "__main__":
    tiempos()
    matriz()
