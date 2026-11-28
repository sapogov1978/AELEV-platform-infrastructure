"""Start the complete canonical local runtime without acceptance scenarios."""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import time
from collections import Counter
from collections.abc import Callable
from pathlib import Path
from typing import Any
from uuid import uuid4

from tools import full_local

FIXTURE_VARIABLE = "AELEV_INFRASTRUCTURE_FULL_LOCAL_PROVIDER_FIXTURE"


def _private(path: Path, raw: bytes, *, replace: bool = False) -> None:
    pending = path.with_name(".pending-" + uuid4().hex)
    try:
        with os.fdopen(
            os.open(pending, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), "wb"
        ) as output:
            output.write(raw)
            output.flush()
            os.fsync(output.fileno())
        if replace:
            os.replace(pending, path)
        else:
            os.link(pending, path)
        if os.name != "nt":
            directory = os.open(path.parent, os.O_RDONLY | os.O_DIRECTORY)
            try:
                os.fsync(directory)
            finally:
                os.close(directory)
    finally:
        pending.unlink(missing_ok=True)


def _save(path: Path, value: dict[str, Any], *, replace: bool = False) -> None:
    _private(
        path,
        (json.dumps(value, sort_keys=True, indent=2) + "\n").encode(),
        replace=replace,
    )


def record_command_failure(
    root: Path,
    stdout: str | bytes | None,
    stderr: str | bytes | None,
    *,
    unknown: bool,
) -> None:
    """Keep sensitive native diagnostics private, without changing the outcome."""
    directory = root / "runtime"
    try:
        if directory.is_symlink():
            return
        directory.mkdir(mode=0o700, exist_ok=True)
        output = Path(tempfile.mkdtemp(prefix="full-runtime-failure-", dir=directory))
        for name, value in (("stdout", stdout), ("stderr", stderr)):
            _private(
                output / name,
                value.encode() if isinstance(value, str) else value or b"",
            )
        _save(output / "result.json", {"status": "UNKNOWN" if unknown else "FAILED"})
    except OSError:
        # Diagnostic-storage failure must not erase an uncertain operation result.
        pass


def command(arguments: list[str], root: Path) -> str:
    try:
        result = subprocess.run(
            arguments, cwd=root, capture_output=True, text=True, timeout=1200
        )
    except subprocess.TimeoutExpired as error:
        record_command_failure(root, error.stdout, error.stderr, unknown=True)
        raise full_local.FullLocalError(
            "FULL_RUNTIME_COMMAND_RESULT_UNKNOWN"
        ) from error
    if result.returncode:
        record_command_failure(
            root,
            result.stdout,
            result.stderr,
            unknown=False,
        )
        raise full_local.FullLocalError("FULL_RUNTIME_COMMAND_FAILED")
    return result.stdout


def contract(root: Path) -> dict[str, Any]:
    manifest, errors = full_local.validate_contract(root)
    if errors:
        raise full_local.FullLocalError("FULL_RUNTIME_CONTRACT_INVALID")
    return manifest


def plan(root: Path) -> dict[str, Any]:
    manifest = contract(root)
    return {
        "schema_version": 1,
        "profile": "full-runtime",
        "release": manifest["release"],
        "owners": manifest["owners"],
        "services": manifest["root_compose"]["required_services"],
        "compose_profiles": manifest["root_compose"]["profiles"],
        "provider_fixture_selected": False,
        "inference_requested": False,
        "process_control_changed": False,
        "workload_identity_delivery": "owner-pki",
    }


def containers(project: str, root: Path) -> list[dict[str, Any]]:
    identifiers = command(
        [
            "docker",
            "ps",
            "-a",
            "--filter",
            f"label=com.docker.compose.project={project}",
            "--format",
            "{{.ID}}",
        ],
        root,
    ).splitlines()
    if not identifiers:
        return []
    return json.loads(command(["docker", "inspect", *identifiers], root))


def guard_existing(
    root: Path,
    prefix: list[str],
    model: dict[str, Any],
    required: set[str],
) -> None:
    current = containers(str(model["name"]), root)
    if not current:
        return
    hashes = dict(
        line.split()
        for line in command(
            [*prefix, "--profile", "*", "config", "--hash", "*"], root
        ).splitlines()
        if line.strip()
    )
    replicas: Counter[str] = Counter()
    image_ids: dict[str, str] = {}
    for row in current:
        labels = row["Config"].get("Labels") or {}
        if labels.get("com.docker.compose.oneoff", "false").lower() == "true":
            continue
        service = labels.get("com.docker.compose.service")
        if service not in required:
            if row["State"].get("Running") is True:
                raise full_local.FullLocalError("FULL_RUNTIME_UNDECLARED_WRITER")
            continue
        replicas[service] += 1
        if (
            service not in hashes
            or labels.get("com.docker.compose.config-hash") != hashes[service]
        ):
            raise full_local.FullLocalError("FULL_RUNTIME_OWNER_HANDOFF_REQUIRED")
        reference = model["services"][service]["image"]
        if reference not in image_ids:
            image_ids[reference] = command(
                ["docker", "image", "inspect", "--format", "{{.Id}}", reference], root
            ).strip()
        if row["Image"] != image_ids[reference]:
            raise full_local.FullLocalError("FULL_RUNTIME_IMAGE_HANDOFF_REQUIRED")
    for service, count in replicas.items():
        expected = model["services"][service].get("deploy", {}).get("replicas", 1)
        if count != expected:
            raise full_local.FullLocalError("FULL_RUNTIME_REPLICA_HANDOFF_REQUIRED")


def completed_dependencies(model: dict[str, Any]) -> set[str]:
    return {
        name
        for service in model["services"].values()
        for name, requirement in service.get("depends_on", {}).items()
        if requirement.get("condition") == "service_completed_successfully"
    }


def states(
    model: dict[str, Any], required: set[str], root: Path
) -> dict[str, list[dict[str, Any]]]:
    result: dict[str, list[dict[str, Any]]] = {name: [] for name in required}
    for row in containers(str(model["name"]), root):
        labels = row["Config"].get("Labels") or {}
        if labels.get("com.docker.compose.oneoff", "false").lower() == "true":
            continue
        name = labels.get("com.docker.compose.service")
        if name in result:
            result[name].append(row["State"])
    return result


def pending_services(
    model: dict[str, Any], required: set[str], root: Path
) -> list[str]:
    current = states(model, required, root)
    completed = completed_dependencies(model)
    pending = []
    for name in sorted(required):
        description = model["services"][name]
        rows = current[name]
        replicas = description.get("deploy", {}).get("replicas", 1)
        ready = len(rows) == replicas
        for row in rows:
            if name in completed:
                ready = (
                    ready and row.get("Status") == "exited" and row.get("ExitCode") == 0
                )
            elif description.get("healthcheck") or row.get("Health"):
                ready = (
                    ready
                    and row.get("Running") is True
                    and row.get("Health", {}).get("Status") == "healthy"
                )
            else:
                ready = ready and row.get("Running") is True
        if not ready:
            pending.append(name)
    return pending


def wait_ready(
    model: dict[str, Any], required: set[str], root: Path, *, timeout: int = 600
) -> None:
    deadline = time.monotonic() + timeout
    pending = sorted(required)
    while time.monotonic() < deadline:
        pending = pending_services(model, required, root)
        if not pending:
            return
        time.sleep(3)
    raise full_local.FullLocalError(
        "FULL_RUNTIME_READINESS_DEADLINE:" + ",".join(pending[:10])
    )


def start(prefix: list[str], names: list[str], root: Path) -> None:
    if names:
        command(
            [
                *prefix,
                "up",
                "-d",
                "--no-build",
                "--pull",
                "never",
                "--no-recreate",
                *names,
            ],
            root,
        )


def up(
    root: Path,
    manifest: dict[str, Any],
) -> dict[str, Any]:
    prefix = full_local.compose_prefix(manifest, root)
    model = json.loads(
        command([*prefix, "--profile", "*", "config", "--format", "json"], root)
    )
    required = set(manifest["root_compose"]["required_services"])
    if not required <= model["services"].keys():
        raise full_local.FullLocalError("FULL_RUNTIME_SERVICE_MISSING")
    guard_existing(root, prefix, model, required)
    print("[full-runtime] starting Kafka", file=sys.stderr, flush=True)
    start(prefix, ["kafka"], root)
    wait_ready(model, {"kafka"}, root, timeout=300)
    print("[full-runtime] preparing owner configuration", file=sys.stderr, flush=True)
    for name in sorted(model["services"]):
        if (
            name.endswith("-configuration-init")
            and name != "platform-ui-configuration-init"
        ):
            command(
                [*prefix, "--profile", "provision", "run", "--rm", "--no-deps", name],
                root,
            )
    print("[full-runtime] starting operator identity", file=sys.stderr, flush=True)
    start(prefix, ["keycloak"], root)
    wait_ready(model, {"keycloak-database", "keycloak"}, root)
    tasks = [
        "platform-ui-configuration-init",
        "grafana-oidc-provision",
        "blackbox-exporter-operator-provision",
        "prometheus-operator-provision",
        "translator-api-provision",
    ]
    tasks.extend(
        sorted(
            name
            for name in model["services"]
            if name.endswith("-status-provision")
            and name.replace("-status-provision", "-status-publisher") in required
        )
    )
    for name in tasks:
        if name not in model["services"]:
            raise full_local.FullLocalError("FULL_RUNTIME_PROVISION_TASK_MISSING")
        print("[full-runtime] provisioning " + name, file=sys.stderr, flush=True)
        command(
            [*prefix, "--profile", "provision", "run", "--rm", "--no-deps", name], root
        )
    print(
        "[full-runtime] preparing object-store replication", file=sys.stderr, flush=True
    )
    replication = "site-replication-applier"
    dependencies = list(model["services"][replication].get("depends_on", {}))
    start(prefix, dependencies, root)
    wait_ready(model, set(dependencies), root)
    command(
        [*prefix, "--profile", "provision", "run", "--rm", "--no-deps", replication],
        root,
    )
    print("[full-runtime] starting declared core roles", file=sys.stderr, flush=True)
    start(prefix, sorted(required), root)
    print("[full-runtime] checking all owner coordinators", file=sys.stderr, flush=True)
    wait_ready(model, required, root)
    return {
        **plan(root),
        "status": "RUNTIME_HEALTHY",
        "owner_coordinators": {"core": model["name"]},
        "provider_admission_proven": False,
    }


def execute_full(
    operation: str,
    root: Path,
    *,
    no_build: bool,
    verify_scope: Callable[[], None],
    initialize_core: Callable[[], None] | None = None,
) -> None:
    if operation == "plan":
        print(json.dumps(plan(root), indent=2))
        return
    if FIXTURE_VARIABLE in os.environ:
        raise full_local.FullLocalError("FULL_RUNTIME_FIXTURE_ENVIRONMENT_REFUSED")
    if (root / ".env").exists():
        verify_scope()
    manifest = contract(root)
    prefix = full_local.compose_prefix(manifest, root)
    required = set(manifest["root_compose"]["required_services"])
    if operation == "down":
        command([*prefix, "stop", *sorted(required)], root)
        return
    if operation == "status":
        model = json.loads(
            command([*prefix, "--profile", "*", "config", "--format", "json"], root)
        )
        pending = pending_services(model, required, root)
        print(
            json.dumps(
                {
                    **plan(root),
                    "status": "PENDING" if pending else "RUNTIME_HEALTHY",
                    "pending_services": pending,
                    "owner_coordinators": {
                        "core": model["name"],
                    },
                },
                indent=2,
            )
        )
        if pending:
            raise full_local.FullLocalError("FULL_RUNTIME_NOT_READY")
        return
    if operation == "build" or (operation == "up" and not no_build):
        full_local.build_profile(
            root, provider_fixture=False, initialize_core=initialize_core
        )
    else:
        full_local.initialize_profile(
            root, provider_fixture=False, initialize_core=initialize_core
        )
    if operation == "up":
        verify_scope()
        print(
            json.dumps(
                up(root, manifest),
                indent=2,
            )
        )
