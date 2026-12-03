"""Prepare and verify a local nuScenes-mini dataset for the worker deployment."""

import argparse
import hashlib
import json
import subprocess
import sys
from importlib.metadata import distributions
from pathlib import Path
from tempfile import TemporaryDirectory

from filelock import FileLock

from prepare_data import CLASSES, partition


PREPARER = Path(__file__).with_name("prepare_data.py")
MANIFEST = "manifest.json"
OUTPUTS = ("objetos.csv", "recortes.npy", "recortes_labels.npy")


def sha256(path):
    with path.open("rb") as source:
        return hashlib.file_digest(source, "sha256").hexdigest()


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def fingerprint(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True).encode("utf-8")).hexdigest()


def describe_inputs(root, all_classes):
    metadata = root / "v1.0-mini"
    camera_files = {
        record["filename"] for record in read_json(metadata / "sample_data.json")
        if record["is_key_frame"] and record["filename"].startswith("samples/CAM_")
    }
    files = {path.relative_to(root).as_posix() for path in metadata.glob("*.json")}
    sources = {name: sha256(root / name) for name in sorted(files | camera_files)}
    scenes = sorted(scene["token"] for scene in read_json(metadata / "scene.json"))
    if len(scenes) != 10:
        raise ValueError("Expected 10 nuScenes-mini scenes")
    classes = (
        [item["name"] for item in read_json(metadata / "category.json")]
        if all_classes else list(CLASSES)
    )
    return {
        "dataset": "v1.0-mini",
        "schema": 1,
        "preparer_sha256": sha256(PREPARER),
        "python_version": sys.version.split()[0],
        "dependencies": {dist.metadata["Name"]: dist.version for dist in distributions()},
        "sources_sha256": fingerprint(sources),
        "mode": "all-classes" if all_classes else "grouped",
        "classes": classes,
        "scene_splits": {token: partition(index) for index, token in enumerate(scenes)},
    }


def describe_outputs(root, inputs, names):
    return {"inputs": inputs, "outputs": {name: sha256(root / name) for name in names}}


def verify_version(manifest, expected):
    version = f"nuscenes-mini-{fingerprint(manifest)}"
    if expected and version != expected:
        raise ValueError(f"Expected {expected}, prepared data has {version}")
    return version


def prepare(root, output, all_classes, expected, check_only):
    inputs = describe_inputs(root, all_classes)
    names = (*OUTPUTS, "classes.json") if all_classes else OUTPUTS
    manifest_path = output / MANIFEST
    output.mkdir(parents=True, exist_ok=True)
    with FileLock(output / ".prepare.lock"):
        try:
            saved = read_json(manifest_path)
            current = describe_outputs(output, inputs, names)
        except (OSError, ValueError):
            saved, current = None, None
        class_path = output / "classes.json"
        if saved is not None and saved == current and class_path.is_file() == all_classes:
            version = verify_version(current, expected)
            print(f"Reusing verified data. DATA_VERSION={version}", flush=True)
            return
        if check_only:
            raise ValueError("Processed data needs regeneration. Stop local workers and try again.")

        print("Preparing nuScenes-mini locally.", flush=True)
        with TemporaryDirectory(prefix=".prepare-", dir=output) as temporary:
            staged = Path(temporary)
            command = [sys.executable, str(PREPARER), "--nuscenes-dir", str(root),
                       "--output", str(staged)]
            if all_classes:
                command.append("--all-classes")
            subprocess.run(command, check=True)
            if all_classes and read_json(staged / "classes.json") != inputs["classes"]:
                raise ValueError("Prepared class order does not match category.json")
            manifest = describe_outputs(staged, inputs, names)
            version = verify_version(manifest, expected)
            staged_manifest = staged / MANIFEST
            staged_manifest.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n",
                                       encoding="utf-8")
            manifest_path.unlink(missing_ok=True)
            for name in names:
                (staged / name).replace(output / name)
            if not all_classes:
                class_path.unlink(missing_ok=True)
            staged_manifest.replace(manifest_path)
            print(f"Prepared verified data. DATA_VERSION={version}", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--nuscenes-dir", type=Path, default=Path("/dataset"))
    parser.add_argument("--output", type=Path, default=Path("/shared/data"))
    parser.add_argument("--all-classes", action="store_true")
    parser.add_argument("--expected-version")
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    try:
        prepare(args.nuscenes_dir, args.output, args.all_classes, args.expected_version,
                args.check_only)
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        parser.exit(1, f"Preparation failed: {error}\n")


if __name__ == "__main__":
    main()
