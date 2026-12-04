"""Persistent experiment plans and Markdown export for the training CLI."""

import hashlib
import json
import math
import os
import re
from contextlib import contextmanager
from pathlib import Path
from tempfile import NamedTemporaryFile

import grpc
import training_pb2 as pb


TERMINAL = {"COMPLETED", "FAILED"}
FEATURES = (
    "Ancho, largo, alto, distancia, visibilidad, número de puntos de radar y velocidad. "
    "Objetivo: número de puntos LiDAR."
)
VARIABLES = {
    "linear_regression": FEATURES,
    "mlp": FEATURES,
    "cnn": "Recortes RGB redimensionados al tamaño del modelo. Objetivo: categoría del objeto.",
}


def job_record(job):
    return {"job_id": job.job_id, "model_type": job.config.model_type,
            "data_version": job.config.data_version, "seed": job.config.seed,
            "hyperparameters": {key: json.loads(value)
                                for key, value in job.config.hyperparameters.items()},
            "state": pb.State.Name(job.state), "epoch": job.epoch, "progress": job.progress,
            "worker_id": job.worker_id, "attempt": job.attempt,
            "metrics": json.loads(job.metrics_json) if job.metrics_json else None,
            "model_path": job.model_path, "error": job.error,
            "reused": job.reused if job.HasField("reused") else None,
            "total_duration_ms": (job.total_duration_ms
                                  if job.HasField("total_duration_ms") else None),
            "execution_attempts": [
                {"number": attempt.number, "worker_id": attempt.worker_id,
                 "state": pb.State.Name(attempt.state),
                 "duration_ms": attempt.duration_ms if attempt.HasField("duration_ms") else None}
                for attempt in job.execution_attempts
            ]}


def add_commands(commands):
    experiment = commands.add_parser("experiment")
    actions = experiment.add_subparsers(dest="action", required=True)
    create = actions.add_parser("create")
    create.add_argument("plan", type=Path)
    create.add_argument("--manifest", type=Path)
    for name in ("submit", "status", "sync"):
        actions.add_parser(name).add_argument("experiment_id")
    actions.add_parser("export")


def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def write(path, content):
    with NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent, delete=False) as file:
        temporary = Path(file.name)
        try:
            file.write(content)
            file.close()
            temporary.replace(path)
        finally:
            temporary.unlink(missing_ok=True)


@contextmanager
def locked(folder):
    with (folder / ".lock").open("a+b") as file:
        if os.name == "nt":
            import msvcrt

            file.seek(0)
            msvcrt.locking(file.fileno(), msvcrt.LK_LOCK, 1)
        else:
            import fcntl

            fcntl.flock(file.fileno(), fcntl.LOCK_EX)
        yield


def directory(docs, experiment_id):
    if not isinstance(experiment_id, str) or not re.fullmatch(r"[a-z0-9][a-z0-9_-]{0,63}", experiment_id):
        raise ValueError("Invalid experiment_id; use 1–64 lowercase letters, digits, hyphens or underscores.")
    return docs / "experimentos" / experiment_id


def save(path, record):
    write(path, json.dumps(record, ensure_ascii=False, indent=2, allow_nan=False) + "\n")


def create(docs, args, reference):
    plan = read(args.plan)
    if not isinstance(plan, dict):
        raise ValueError("The plan must be a JSON object.")
    for key in ("experiment_id", "name", "hypothesis", "data_version"):
        if not isinstance(plan.get(key), str) or not plan[key].strip():
            raise ValueError(f"Missing or invalid plan field: {key}")
    if plan.get("reference") is True:
        if "jobs" in plan:
            raise ValueError("Choose reference or jobs in the plan.")
        jobs = [{"model": model, "grid": axes} for model, axes in reference.items()]
    else:
        jobs = plan.get("jobs")
    if not isinstance(jobs, list) or not jobs:
        raise ValueError("Provide a nonempty jobs list or set reference to true.")

    specifications = []
    for job in jobs:
        if not isinstance(job, dict) or job.get("model") not in tuple(VARIABLES):
            raise ValueError("Every job must specify a supported model.")
        seed = job.get("seed", plan.get("seed", 42))
        params, grid = job.get("params", {}), job.get("grid")
        if type(seed) is not int or not 0 <= seed < 2**32:
            raise ValueError("Seed must be an unsigned 32-bit integer.")
        if not isinstance(params, dict) or (grid is not None and
                (not isinstance(grid, dict) or not grid or
                 any(not isinstance(axis, list) or not axis for axis in grid.values()))):
            raise ValueError("Use an object for params and nonempty arrays for grid axes.")
        specifications.append(dict(model=job["model"], params=params, grid=grid, seed=seed,
                                   data_version=plan["data_version"]))
    rule = plan.get("comparison")
    if rule is not None:
        if (not isinstance(rule, dict) or rule.get("metric") not in ("rmse", "r2", "accuracy")
                or rule.get("split") not in ("val", "test")
                or rule.get("direction") not in ("higher", "lower")
                or any(not isinstance(rule.get(key), dict) for key in ("baseline", "candidate"))):
            raise ValueError("Comparison requires metric, split, direction, baseline and candidate.")

    manifest = read(args.manifest) if args.manifest else None
    if manifest is not None:
        digest = hashlib.sha256(json.dumps(manifest, sort_keys=True).encode("utf-8")).hexdigest()
        if plan["data_version"] != f"nuscenes-mini-{digest}":
            raise ValueError("The manifest does not match the plan data_version.")
        inputs = manifest.get("inputs") if isinstance(manifest, dict) else None
        if (not isinstance(inputs, dict) or inputs.get("dataset") != "v1.0-mini"
                or not isinstance(inputs.get("classes"), list)
                or not isinstance(inputs.get("scene_splits"), dict)):
            raise ValueError("The manifest lacks nuScenes-mini dataset metadata.")
    if plan["data_version"].startswith("nuscenes-mini-") and manifest is None:
        raise ValueError("Provide --manifest for a nuScenes-mini data version.")
    record = {"plan": plan, "specifications": specifications, "manifest": manifest,
              "submitted": 0, "jobs": {}}
    # Check serializability before reserving the experiment ID.
    json.dumps(record, allow_nan=False)
    folder = directory(docs, plan["experiment_id"])
    folder.mkdir(parents=True)
    save(folder / "experiment.json", record)
    print(plan["experiment_id"])


def duration(value):
    return "No registrada" if value is None else f"{value / 1000:.3f} s"


def aggregate(record):
    states = {job["state"] for job in record["jobs"].values()}
    if "RUNNING" in states:
        return "RUNNING"
    if (record.get("submission_pending") or record["submitted"] < len(record["specifications"])
            or not states or states - TERMINAL):
        return "PENDING"
    return "FAILED" if "FAILED" in states else "COMPLETED"


def draft(record):
    rule = record["plan"].get("comparison")
    if not rule:
        return "Falta definir un criterio verificable para contrastar la hipótesis."
    if aggregate(record) != "COMPLETED":
        return "Faltan resultados de los trabajos previstos para contrastar la hipótesis."

    def select(params):
        return [job for job in record["jobs"].values()
                if all(key in job["hyperparameters"] and job["hyperparameters"][key] == value
                       for key, value in params.items())]

    baseline, candidate = select(rule["baseline"]), select(rule["candidate"])
    if len(baseline) != 1 or len(candidate) != 1:
        return "La comparación necesita identificar exactamente un trabajo por configuración."
    base, test = baseline[0], candidate[0]
    if (base["job_id"] == test["job_id"] or base["model_type"] != test["model_type"]
            or base["seed"] != test["seed"] or base["data_version"] != test["data_version"]):
        return "Faltan dos configuraciones distintas del mismo modelo, semilla y versión de datos."
    metric, split = rule["metric"], rule["split"]
    values = [(job["metrics"] or {}).get(split, {}).get(metric) for job in (base, test)]
    if any(type(value) not in (int, float) or not math.isfinite(value) for value in values):
        return "Faltan métricas numéricas comparables para aplicar el criterio."
    delta = values[1] - values[0]
    met = delta > 0 if rule["direction"] == "higher" else delta < 0
    outcome = "Los resultados respaldan el criterio" if met else "Los resultados no respaldan el criterio"
    return (f"{outcome} en `{split}`: `{metric}` pasó de {values[0]:.6g} a {values[1]:.6g} "
            f"(cambio {delta:+.6g}). La evidencia corresponde a estas configuraciones, "
            "partición y semilla. Para extender la conclusión hacen falta más comparaciones.")


def cell(value):
    return str(value).replace("|", "&#124;").replace("\r", "").replace("\n", "<br>")


def json_cell(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True) if value is not None else "—"


def markdown(folder, record):
    plan = record["plan"]
    lines = [f"## {cell(plan['name'])} ({plan['experiment_id']})",
             "", f"Estado: **{aggregate(record)}**"]
    if "objective" in plan:
        lines += ["", "### Objetivo", "", plan["objective"]]
    lines += ["", "### Hipótesis", "", plan["hypothesis"], "", "### Modelo y datos", "",
             f"- Versión de datos: `{plan['data_version']}`"]
    inputs = (record["manifest"] or {}).get("inputs", {})
    if inputs:
        lines.append(f"- Dataset: {inputs['dataset']}")
        lines.append(f"- Categorías: {', '.join(inputs['classes'])}")
        for split in ("train", "val", "test"):
            tokens = sorted(token for token, label in inputs["scene_splits"].items() if label == split)
            lines.append(f"- {split} ({len(tokens)} escenas): {', '.join(tokens)}")
    else:
        lines.append("- Particiones y categorías: sin manifiesto asociado.")
    for model in dict.fromkeys([job["model"] for job in record["specifications"]]
                               or [job["model_type"] for job in record["jobs"].values()]):
        lines.append(f"- `{model}`: {VARIABLES[model]}")
    if record["specifications"]:
        lines += ["", "### Configuraciones previstas", ""]
    for spec in record["specifications"]:
        lines.append(f"- `{spec['model']}`, semilla {spec['seed']}, "
                     f"parámetros `{json_cell(spec['params'])}`, grid `{json_cell(spec['grid'])}`")
    lines += ["", "### Resultados", "",
              "| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |",
              "|---|---|---|---|---:|---|---|---|---|---|---|"]
    attempts = []
    for job_id, job in record["jobs"].items():
        metrics = (job["metrics"] or {}) if job["state"] == "COMPLETED" else {}
        reused = job["reused"]
        origin = {True: "Reutilizado", False: "Nuevo", None: "No determinado"}[reused]
        if job.get("reuse_count"):
            origin += f" (reutilizaciones registradas: {job['reuse_count']})"
        values = (job_id, job["model_type"], job["state"], origin, job["seed"],
                  json_cell(job["hyperparameters"]), job["worker_id"] or "—",
                  json_cell(metrics.get("val")), json_cell(metrics.get("test")),
                  duration(job["total_duration_ms"]), job["error"] or "—")
        lines.append("| " + " | ".join(map(cell, values)) + " |")
        history = job["execution_attempts"]
        if not history and job["attempt"]:
            history = [{"number": job["attempt"], "worker_id": job["worker_id"],
                        "state": job["state"], "duration_ms": None}]
        for attempt in history:
            values = (job_id, attempt["number"], attempt["worker_id"] or "—",
                      attempt["state"], duration(attempt["duration_ms"]))
            attempts.append("| " + " | ".join(map(cell, values)) + " |")
    if attempts:
        lines += ["", "### Intentos", "",
                  "| Job ID | Intento | Worker | Estado | Duración medida en el worker |",
                  "|---|---:|---|---|---|", *attempts]
    conclusion = folder / "conclusion.md" if folder is not None else None
    reviewed = conclusion.read_text(encoding="utf-8-sig").strip() if conclusion and conclusion.is_file() else ""
    preliminary = record.get("preliminary") or draft(record)
    lines += ["", "### Conclusión", "", reviewed or f"**Borrador automático.** {preliminary}"]
    return "\n".join(lines)


def run(args, stub_class, submit_jobs, fetch_job, reference):
    docs = Path(os.environ.get("EXPERIMENT_DOCS", Path(__file__).resolve().parents[1] / "docs"))
    if args.action == "create":
        return create(docs, args, reference)
    if args.action == "export":
        docs.mkdir(parents=True, exist_ok=True)
        sections = [markdown(path.parent, read(path))
                    for path in sorted((docs / "experimentos").glob("*/experiment.json"))]
        output = docs / "bitacora-experimentos-manual.md"
        write(output, "\n\n".join(["# Bitácora de experimentos", *sections]) + "\n")
        print(output)
        return
    folder = directory(docs, args.experiment_id)
    path = folder / "experiment.json"
    with locked(folder), grpc.insecure_channel(args.address) as channel:
        record = read(path)
        stub = stub_class(channel)
        if args.action == "submit":
            for spec in record["specifications"][record["submitted"]:]:
                result = submit_jobs(stub, spec)
                for job in result if isinstance(result, list) else [result]:
                    record["jobs"].setdefault(job["job_id"], job)
                record["submitted"] += 1
                save(path, record)
        else:
            for job_id, previous in record["jobs"].items():
                job = fetch_job(stub, job_id)
                job["reused"] = previous["reused"]
                record["jobs"][job_id] = job
            if args.action == "sync":
                save(path, record)
                write(folder / "bitacora.md", markdown(folder, record) + "\n")
        print(json.dumps({"experiment_id": args.experiment_id, "state": aggregate(record),
                          "jobs": list(record["jobs"].values())}, indent=2, ensure_ascii=False))
        return 0
