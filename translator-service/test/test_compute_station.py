"""Portable compute station rejects mutable images and remote Docker contexts."""

from __future__ import annotations

import importlib.util
import json
import subprocess
from copy import deepcopy
from pathlib import Path
from types import ModuleType
from typing import Any

import pytest

ROOT = Path(__file__).resolve().parents[1]


def station() -> ModuleType:
    spec = importlib.util.spec_from_file_location(
        "translator_compute_station", ROOT / "compute-runtime" / "station.py"
    )
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def configuration(provider: str, worker: str) -> dict[str, Any]:
    return {
        "services": {
            "translation-provider": {
                "image": provider,
                "volumes": [
                    {
                        "type": "volume",
                        "source": "translation-provider-socket",
                        "target": "/run/aelev-translator",
                    },
                    {
                        "type": "bind",
                        "source": "/station/provider-credential.env",
                        "target": "/run/secrets/provider/credential.env",
                        "read_only": True,
                        "bind": {"create_host_path": False},
                    },
                ],
            },
            "translator-worker": {"image": worker},
        }
    }


def test_compute_bundle_is_not_declared_by_control_compose() -> None:
    control = (ROOT / "compose.remote.yml").read_text()
    compute = (ROOT / "compose.compute.yml").read_text()
    assert "translation-provider:" not in control
    assert "translator-worker:" not in control
    assert "profiles: [compute]" not in control
    assert "extends:" not in compute
    assert "translation-provider:" in compute
    assert "translator-worker:" in compute


def test_station_requires_separate_exact_images(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    module = station()
    provider = "registry.example/provider@sha256:" + "a" * 64
    worker = "registry.example/worker@sha256:" + "b" * 64

    def pinned_configuration(_arguments: list[str], *, capture: bool = False) -> str:
        return json.dumps(configuration(provider, worker))

    monkeypatch.setattr(module, "_execute", pinned_configuration)
    assert set(module._configuration(["docker"])["services"]) == {
        "translation-provider",
        "translator-worker",
    }

    for forbidden in ("command", "entrypoint", "environment", "healthcheck"):
        opaque = configuration(provider, worker)
        opaque["services"]["translation-provider"][forbidden] = (
            ["forbidden"]
            if forbidden in {"command", "entrypoint"}
            else {"forbidden": True}
        )

        def coupled_configuration(
            _arguments: list[str], *, capture: bool = False, value: object = opaque
        ) -> str:
            return json.dumps(value)

        monkeypatch.setattr(module, "_execute", coupled_configuration)
        with pytest.raises(RuntimeError, match="CONFIGURATION_INVALID"):
            module._configuration(["docker"])
    for forbidden in ("network_mode", "ports", "expose"):
        exposed = configuration(provider, worker)
        exposed["services"]["translation-provider"][forbidden] = (
            "none" if forbidden == "network_mode" else ["443"]
        )

        def exposed_configuration(
            _arguments: list[str], *, capture: bool = False, value: object = exposed
        ) -> str:
            return json.dumps(value)

        monkeypatch.setattr(module, "_execute", exposed_configuration)
        with pytest.raises(RuntimeError, match="CONFIGURATION_INVALID"):
            module._configuration(["docker"])
    mutable = "registry.example/translator:latest"

    def mutable_configuration(_arguments: list[str], *, capture: bool = False) -> str:
        return json.dumps(configuration(mutable, worker))

    monkeypatch.setattr(module, "_execute", mutable_configuration)
    with pytest.raises(RuntimeError, match="PINNED_IMAGE_REQUIRED"):
        module._configuration(["docker"])

    def monolith_configuration(_arguments: list[str], *, capture: bool = False) -> str:
        return json.dumps(configuration(provider, provider))

    monkeypatch.setattr(module, "_execute", monolith_configuration)
    with pytest.raises(RuntimeError, match="CONFIGURATION_INVALID"):
        module._configuration(["docker"])


def exact_image(reference: str, service: str) -> dict[str, Any]:
    provider = service == "translation-provider"
    return {
        "Id": "sha256:" + ("c" if provider else "d") * 64,
        "RepoDigests": [reference],
        "Os": "linux",
        "Config": {
            "User": "10001:10001",
            "Labels": {
                "org.opencontainers.image.source": "https://github.com/sapogov1978/"
                + (
                    "AELEV-translation-provider"
                    if provider
                    else "AELEV-platform-infrastructure"
                ),
                (
                    "io.aelev.translation-provider.contract"
                    if provider
                    else "io.aelev.translator.role"
                ): "opaque-v1" if provider else "opaque-provider-worker",
            },
        },
    }


@pytest.mark.parametrize("missing_provider", [False, True])
def test_prepare_reuses_exact_local_images_and_pulls_only_an_absent_service(
    monkeypatch: pytest.MonkeyPatch, missing_provider: bool
) -> None:
    module = station()
    provider = "registry.example/provider@sha256:" + "a" * 64
    worker = "registry.example/worker@sha256:" + "b" * 64
    command = ["docker", "--host", "unix:///own.sock", "compose"]
    calls: list[list[str]] = []
    absent = missing_provider

    def execute(arguments: list[str], *, capture: bool = False) -> str:
        nonlocal absent
        calls.append(arguments)
        if arguments[-2:] == ["pull", "translation-provider"]:
            return ""
        reference = arguments[-1]
        if reference == provider and absent:
            absent = False
            raise subprocess.CalledProcessError(
                1,
                arguments,
                stderr="Error response from daemon: No such image: " + reference + "\n",
            )
        assert arguments[:5] == [
            "docker",
            "--host",
            "unix:///own.sock",
            "image",
            "inspect",
        ]
        service = (
            "translation-provider" if reference == provider else "translator-worker"
        )
        return json.dumps(exact_image(reference, service))

    monkeypatch.setattr(module, "_execute", execute)
    module._prepare_images(
        "docker", "unix:///own.sock", command, configuration(provider, worker)
    )
    assert [row for row in calls if "pull" in row] == (
        [command + ["pull", "translation-provider"]] if missing_provider else []
    )


@pytest.mark.parametrize(
    "conflict", ["digest", "source", "role", "user", "os", "daemon"]
)
def test_prepare_refuses_wrong_local_identity_without_pull(
    monkeypatch: pytest.MonkeyPatch, conflict: str
) -> None:
    module = station()
    reference = "registry.example/provider@sha256:" + "a" * 64
    image = exact_image(reference, "translation-provider")
    if conflict == "digest":
        image["RepoDigests"] = ["registry.example/provider@sha256:" + "b" * 64]
    elif conflict == "source":
        image["Config"]["Labels"]["org.opencontainers.image.source"] = (
            "https://foreign.example/repository"
        )
    elif conflict == "role":
        image["Config"]["Labels"]["io.aelev.translation-provider.contract"] = (
            "foreign-v1"
        )
    elif conflict == "user":
        image["Config"]["User"] = "0:0"
    elif conflict == "os":
        image["Os"] = "windows"
    calls: list[list[str]] = []

    def execute(arguments: list[str], *, capture: bool = False) -> str:
        calls.append(arguments)
        if conflict == "daemon":
            raise subprocess.CalledProcessError(
                1, arguments, stderr="Cannot connect to the Docker daemon"
            )
        return json.dumps(image)

    monkeypatch.setattr(module, "_execute", execute)
    with pytest.raises(
        RuntimeError, match="IMAGE_IDENTITY_INVALID|IMAGE_INSPECTION_FAILED"
    ):
        module._prepare_images(
            "docker",
            "unix:///own.sock",
            ["compose"],
            {"services": {"translation-provider": {"image": reference}}},
        )
    assert not any("pull" in row for row in calls)


def test_prepare_validates_the_pulled_artifact_before_accepting(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    module = station()
    reference = "registry.example/provider@sha256:" + "a" * 64
    calls: list[list[str]] = []

    def execute(arguments: list[str], *, capture: bool = False) -> str:
        calls.append(arguments)
        if len(calls) == 1:
            raise subprocess.CalledProcessError(
                1,
                arguments,
                stderr="Error response from daemon: No such image: " + reference,
            )
        if arguments[-2:] == ["pull", "translation-provider"]:
            return ""
        image = exact_image(reference, "translation-provider")
        image["Config"]["Labels"] = {}
        return json.dumps(image)

    monkeypatch.setattr(module, "_execute", execute)
    with pytest.raises(RuntimeError, match="IMAGE_IDENTITY_INVALID"):
        module._prepare_images(
            "docker",
            "unix:///own.sock",
            ["compose"],
            {"services": {"translation-provider": {"image": reference}}},
        )
    assert calls[1] == ["compose", "pull", "translation-provider"]


def test_station_rejects_remote_docker(monkeypatch: pytest.MonkeyPatch) -> None:
    module = station()
    answers = iter(
        (
            "remote",
            json.dumps([{"Endpoints": {"docker": {"Host": "ssh://compute.example"}}}]),
        )
    )

    def execute(_arguments: list[str], *, capture: bool = False) -> str:
        return next(answers)

    monkeypatch.setattr(module, "_execute", execute)
    with pytest.raises(RuntimeError, match="REMOTE_DOCKER_FORBIDDEN"):
        module._local_engine("/usr/bin/docker")


def test_compose_is_pinned_to_the_verified_local_endpoint(tmp_path: Path) -> None:
    module = station()
    env_file = tmp_path / "compute.env"
    env_file.write_text(
        "AELEV_INFRASTRUCTURE_TRANSLATOR_COMPUTE_COMPOSE_PROJECT="
        "aelev-translator-compute\n"
    )
    command = module._compose("/usr/bin/docker", "unix:///run/docker.sock", env_file)
    assert command[:6] == [
        "/usr/bin/docker",
        "--host",
        "unix:///run/docker.sock",
        "compose",
        "--project-name",
        "aelev-translator-compute",
    ]


def test_compose_rejects_missing_project_identity(tmp_path: Path) -> None:
    module = station()
    env_file = tmp_path / "compute.env"
    env_file.write_text("OWNER=translator\n")
    with pytest.raises(RuntimeError, match="COMPUTE_PROJECT_INVALID"):
        module._compose("/usr/bin/docker", "unix:///run/docker.sock", env_file)


def test_unix_and_windows_entries_expose_same_lifecycle() -> None:
    unix = (ROOT / "compute-runtime" / "bootstrap.sh").read_text()
    windows = (ROOT / "compute-runtime" / "bootstrap.ps1").read_text()
    source = (ROOT / "compute-runtime" / "station.py").read_text()
    for action in ("doctor", "prepare", "start", "status", "stop"):
        assert action in source
    assert "station.py" in unix
    assert "station.py" in windows


def network_configuration(role: str) -> dict[str, Any]:
    targets = ["/run/secrets/compute-provider/identity.json"] + (
        [
            "/run/secrets/provider/credential.env",
            "/run/secrets/compute-provider/transport.json",
        ]
        if role == "provider"
        else ["/run/secrets/database", "/run/secrets/telemetry/client"]
    )
    service: dict[str, Any] = {
        "image": "registry.example/" + role + "@sha256:" + "a" * 64,
        "read_only": True,
        "cap_drop": ["ALL"],
        "security_opt": ["no-new-privileges:true"],
        "restart": "on-failure:3",
        "volumes": [
            {
                "type": "bind",
                "source": "/operator/own-tls",
                "bind": {"create_host_path": False},
                "target": "/run/secrets/compute-provider",
                "read_only": True,
            },
            *[
                {
                    "type": "bind",
                    "source": "/operator" + target,
                    "target": target,
                    "read_only": True,
                    "bind": {"create_host_path": False},
                }
                for target in targets
            ],
        ],
    }
    if role == "provider":
        # Compose normalizes inherited image defaults to null. They are not
        # implementation overrides and must remain distinct from a command.
        service["command"] = None
        service["entrypoint"] = None
        service["ports"] = [
            {"target": 18487, "published": "38487", "host_ip": "0.0.0.0"}
        ]
    else:
        service["command"] = ["python", "-m", "translator_service.runtime", "worker"]
        service["environment"] = {
            "AELEV_TRANSLATOR_PROVIDER_TRANSPORT": "mtls",
            "AELEV_TRANSLATOR_PROVIDER_TLS_ROOT": "/run/secrets/compute-provider",
            "AELEV_TRANSLATOR_PROVIDER_CERTIFICATE_LIFECYCLE_CONFIG": (
                "/run/secrets/compute-provider/owner-settings.json"
            ),
            "AELEV_TRANSLATOR_PROVIDER_URL": "https://provider.example:38487",
        }
    return {
        "services": {
            "translation-provider"
            if role == "provider"
            else "translator-worker": service
        },
    }


@pytest.mark.parametrize("role", ["provider", "worker"])
def test_owner_volume_keeps_trusted_configuration_inside_one_readonly_mount(
    role: str,
) -> None:
    module = station()
    value = network_configuration(role)
    service = next(iter(value["services"].values()))
    service["volumes"] = [
        m
        for m in service["volumes"]
        if m["target"]
        not in {
            "/run/secrets/compute-provider/identity.json",
            "/run/secrets/compute-provider/transport.json",
        }
    ]
    mount = service["volumes"][0]
    mount.update(type="volume", source="owner-tls")
    mount.pop("bind")
    value["volumes"] = {"owner-tls": {"name": "owner-instance-tls", "external": True}}
    assert module._network_configuration(value, role) == value
    value["volumes"]["owner-tls"]["external"] = False
    with pytest.raises(RuntimeError, match="CONFIGURATION_INVALID"):
        module._network_configuration(value, role)


@pytest.mark.parametrize("role", ["provider", "worker"])
def test_network_placement_is_independent_and_preserves_security_boundary(
    role: str,
) -> None:
    module = station()
    original = network_configuration(role)
    assert module._network_configuration(original, role) is original
    service_name = next(iter(original["services"]))
    for key, value in (
        ("privileged", True),
        ("read_only", False),
        ("restart", "always"),
        ("network_mode", "host"),
        ("depends_on", {"other": {"condition": "service_healthy"}}),
    ):
        changed = deepcopy(original)
        changed["services"][service_name][key] = value
        with pytest.raises(RuntimeError, match="CONFIGURATION_INVALID"):
            module._network_configuration(changed, role)
    for mutation in ("credential", "socket", "write", "local-volume"):
        changed = deepcopy(original)
        service = changed["services"][service_name]
        if mutation == "credential":
            service.setdefault("environment", {})["OPENAI_API_KEY"] = (
                "forbidden-not-a-real-key"
            )
        elif mutation == "socket":
            service["volumes"].append(
                {
                    "type": "volume",
                    "target": "/run/aelev-translator",
                    "source": "forbidden",
                }
            )
        elif mutation == "write":
            service["volumes"][0]["read_only"] = False
        else:
            service["volumes"][0]["type"] = "volume"
        with pytest.raises(RuntimeError, match="CONFIGURATION_INVALID"):
            module._network_configuration(changed, role)


@pytest.mark.parametrize("role", ["provider", "worker"])
def test_network_recipe_can_be_selected_without_other_role_inputs(
    tmp_path: Path, role: str
) -> None:
    module = station()
    env = tmp_path / "placement.env"
    env.write_text(
        "AELEV_INFRASTRUCTURE_TRANSLATOR_COMPUTE_COMPOSE_PROJECT=translator-"
        + role
        + "\n"
    )
    command = module._compose("/usr/bin/docker", "unix:///run/docker.sock", env, role)
    assert command[-1] == str(ROOT / f"compose.compute-{role}.mtls.yml")


@pytest.mark.parametrize(
    "change", ["foreign-owner", "stopped", "image", "config", "replicas"]
)
def test_network_start_requires_owned_unchanged_running_incarnation(
    monkeypatch: pytest.MonkeyPatch, change: str
) -> None:
    module = station()
    configuration = network_configuration("provider")
    service_name = "translation-provider"
    command = [
        "/usr/bin/docker",
        "--host",
        "unix:///run/docker.sock",
        "compose",
        "--project-name",
        "test-provider",
    ]
    row: dict[str, Any] = {
        "Config": {
            "Image": configuration["services"][service_name]["image"],
            "Labels": {
                "com.docker.compose.service": service_name,
                "com.docker.compose.project": "test-provider",
                "com.docker.compose.project.working_dir": str(ROOT.resolve()),
                "com.docker.compose.config-hash": "a" * 64,
            },
        },
        "Image": "sha256:" + "b" * 64,
        "State": {"Running": True, "Health": {"Status": "healthy"}},
    }
    if change == "foreign-owner":
        row["Config"]["Labels"]["com.docker.compose.project.working_dir"] = "/foreign"
    elif change == "stopped":
        row["State"]["Running"] = False
    elif change == "image":
        row["Image"] = "sha256:" + "c" * 64
    elif change == "config":
        row["Config"]["Labels"]["com.docker.compose.config-hash"] = "d" * 64

    def execute(arguments: list[str], *, capture: bool = False) -> str:
        assert not any(
            value in {"up", "stop", "start", "restart", "rm"} for value in arguments
        )
        if arguments[-3:] == ["ps", "--all", "--quiet"]:
            return "a" * 64 + ("\n" + "b" * 64 if change == "replicas" else "")
        if "--hash" in arguments:
            return service_name + " " + "a" * 64
        if "image" in arguments:
            return "sha256:" + "b" * 64
        return json.dumps([row])

    monkeypatch.setattr(module, "_execute", execute)
    with pytest.raises(RuntimeError, match="OWNER_HANDOFF_REQUIRED"):
        module._network_owner(command[0], command[2], command, configuration, "start")
