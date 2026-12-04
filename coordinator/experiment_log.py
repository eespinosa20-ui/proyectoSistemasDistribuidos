"""Background export of the coordinator's durable experiment registry."""

import hashlib
import json
import logging
import math

from experiments import TERMINAL, aggregate, job_record, markdown, read, write


NAMES = {
    "single": "Entrenamiento individual",
    "grid": "Grid search",
    "reference": "Conjunto de referencia (benchmark)",
    "historical": "Trabajo histórico (agrupación original desconocida)",
}


def comparison(jobs):
    if len(jobs) < 2:
        return None
    if len({(job["model_type"], job["data_version"], job["seed"]) for job in jobs}) != 1:
        return None
    params = [job["hyperparameters"] for job in jobs]
    if any(set(values) != set(params[0]) for values in params[1:]):
        return None
    varying = [key for key in sorted(params[0])
               if len({json.dumps(values[key], sort_keys=True) for values in params}) > 1]
    return varying[0] if len(varying) == 1 else None


def preliminary(record, parameter):
    if aggregate(record) in {"PENDING", "RUNNING"}:
        return "Pendiente."
    if not parameter or aggregate(record) != "COMPLETED":
        return "No concluyente. Falta una comparación controlada con resultados completos."
    jobs = list(record["jobs"].values())
    metric = "accuracy" if jobs[0]["model_type"] == "cnn" else "rmse"
    findings = []
    winners = []
    for split in ("val", "test"):
        values = [(job["metrics"] or {}).get(split, {}).get(metric) for job in jobs]
        if any(type(value) not in (int, float) or not math.isfinite(value) for value in values):
            return "No concluyente. Faltan métricas comparables de validación o prueba."
        best = max(values) if metric == "accuracy" else min(values)
        labels = {json.dumps(job["hyperparameters"][parameter], ensure_ascii=False)
                  for job, value in zip(jobs, values) if value == best}
        winners.append(labels)
        if len(set(values)) == 1:
            findings.append(f"En `{split}`, todas las configuraciones obtuvieron {metric} = {best:.6g}.")
        else:
            findings.append(f"En `{split}`, el mejor {metric} observado fue {best:.6g} "
                            f"con `{parameter}` = {', '.join(sorted(labels))}.")
    if not winners[0] & winners[1]:
        findings.append("No concluyente sobre una configuración ganadora: validación y prueba difieren.")
    return " ".join(findings) + " La comparación se limita a la semilla y los datos registrados."


def report_record(experiment_id, entry, jobs, manifest):
    kind = entry["kind"]
    records = {}
    for job_id, association in entry["jobs"].items():
        records[job_id] = {**job_record(jobs[job_id]), **association}
    data_version = next(iter(records.values()))["data_version"]
    parameter = comparison(list(records.values()))
    hypothesis = "Sin hipótesis previa registrada."
    if parameter:
        retrospective = any(job["attempt"] or job["state"] in TERMINAL for job in records.values())
        label = "Interpretación retrospectiva" if retrospective else "Propuesta automática antes de observar resultados"
        hypothesis += f" **{label}.** El desempeño puede variar al cambiar `{parameter}`."
    if kind == "reference":
        objective = f"Evaluar el conjunto de referencia. {len(records)} de 34 configuraciones registradas."
    elif parameter:
        objective = f"Comparar el desempeño al variar `{parameter}`, con el mismo modelo, datos y semilla."
    else:
        objective = "Registrar la ejecución y sus resultados."
    record = {
        "plan": {"name": NAMES[kind], "experiment_id": experiment_id,
                 "hypothesis": hypothesis, "objective": objective, "data_version": data_version},
        "specifications": [], "submitted": 0, "jobs": records, "manifest": manifest,
        "submission_pending": kind == "reference" and len(records) < 34,
    }
    record["preliminary"] = preliminary(record, parameter)
    return record


def export(docs, registry, jobs):
    manifest_path = docs / "nuscenes-manifest.json"
    manifests = {}
    try:
        manifest = read(manifest_path)
        digest = hashlib.sha256(json.dumps(manifest, sort_keys=True).encode()).hexdigest()
        manifests[f"nuscenes-mini-{digest}"] = manifest
    except FileNotFoundError:
        pass
    except (OSError, ValueError):
        logging.warning("Could not read optional dataset manifest %s", manifest_path)

    entries = registry.copy()
    associated = {job_id for entry in entries.values() for job_id in entry["jobs"]}
    for job_id in sorted(jobs.keys() - associated):
        entries[f"historico-{job_id}"] = {"kind": "historical", "jobs": {job_id: {"reused": None}}}
    sections = ["# Bitácora de experimentos",
                "Registro automático. Las ejecuciones fuera del benchmark no se clasifican como "
                "experimentos propios académicos."]
    for experiment_id, entry in entries.items():
        first = jobs[next(iter(entry["jobs"]))]
        record = report_record(experiment_id, entry, jobs, manifests.get(first.config.data_version))
        sections.append(markdown(None, record))
    docs.mkdir(parents=True, exist_ok=True)
    write(docs / "bitacora-experimentos.md", "\n\n".join(sections) + "\n")


def publish_reports(coordinator, docs, stop):
    published = None
    while not stop.is_set():
        try:
            with coordinator.lock:
                revision, registry, jobs = coordinator.report_revision, coordinator.experiments, coordinator.jobs
            if revision != published or not (docs / "bitacora-experimentos.md").is_file():
                export(docs, registry, jobs)
                published = revision
        except Exception:
            logging.exception("Could not export experiment log; will retry")
            if stop.wait(5):
                return
        stop.wait(1)
