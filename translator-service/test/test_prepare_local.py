"""Permissions accepted by the create-only local Translator preparation."""

from __future__ import annotations

import importlib.util
import os
import sys
from pathlib import Path

import pytest
from provider_tls_fixtures import Authority

type PreparedOwner = tuple[Path, dict[str, str], Authority]

SCRIPT = Path(__file__).resolve().parents[1] / "prepare-local.py"
SPEC = importlib.util.spec_from_file_location("translator_prepare_local", SCRIPT)
assert SPEC is not None and SPEC.loader is not None
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_private_input_accepts_owner_or_exact_read_group_only(tmp_path: Path) -> None:
    secret = tmp_path / "secret.key"
    secret.write_text("fixture\n")
    secret.chmod(0o600)
    assert MODULE.private_mode_allowed(secret, os.getgid())

    secret.chmod(0o640)
    assert MODULE.private_mode_allowed(secret, os.getgid())
    assert not MODULE.private_mode_allowed(secret, os.getgid() + 1)

    for mode in (0o660, 0o604, 0o644):
        secret.chmod(mode)
        assert not MODULE.private_mode_allowed(secret, os.getgid())


@pytest.fixture
def prepared_owner(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> PreparedOwner:
    root = tmp_path.resolve() / "translator"
    root.mkdir()
    env = MODULE.read_env(SCRIPT.parent / ".env.example")
    env["AELEV_INFRASTRUCTURE_TRANSLATOR_SECRET_GID"] = str(os.getgid())
    env["AELEV_INFRASTRUCTURE_TRANSLATOR_KAFKA_SECURITY_PROTOCOL"] = "SSL"
    issuer = Authority(tmp_path.resolve() / "issuer")
    for admin in (False, True):
        label = "ADMIN_" if admin else ""
        directory = (
            root / env[f"AELEV_INFRASTRUCTURE_TRANSLATOR_KAFKA_{label}SECRET_ROOT"]
        )
        directory.mkdir(parents=True)
        leaf, key = issuer.leaf([])
        for name, raw in (
            ("ca.crt", issuer.cert.read_bytes()),
            ("client.crt", leaf.read_bytes()),
            ("client.key", key.read_bytes()),
        ):
            (directory / name).write_bytes(raw)
            (directory / name).chmod(0o600)
        for suffix, name in (
            ("CA_FILE", "ca.crt"),
            ("CLIENT_CERT_FILE", "client.crt"),
            ("CLIENT_KEY_FILE", "client.key"),
        ):
            env[f"AELEV_INFRASTRUCTURE_TRANSLATOR_KAFKA_{label}{suffix}"] = name
    # Existing API material is deliberately separate from the Kafka validation.
    # Its prior create-only API preparation is not reimplemented by this test.
    pki = root / env["AELEV_INFRASTRUCTURE_TRANSLATOR_API_TLS_ROOT"]
    for name in (
        "api-ca/ca.crt",
        "api-ca/ca.key",
        "api-tls/server.crt",
        "api-tls/server.key",
        "api-tls/clients-ca.crt",
        "api-operator/operator.crt",
        "api-operator/operator.key",
        "api-operator/api-ca.crt",
        "api-operator/operator.p12",
        "api-operator/p12-password",
    ):
        target = pki.parent / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(b"prior-api-input\n")
        target.chmod(0o600)
    monkeypatch.setattr(MODULE, "ROOT", root)
    monkeypatch.setattr(sys, "argv", [str(SCRIPT), "--identity-ca", str(issuer.cert)])
    return root, env, issuer


def write_environment(root: Path, env: dict[str, str]) -> None:
    (root / ".env").write_text(
        "".join(f"{key}={value}\n" for key, value in env.items())
    )


def test_prepared_ssl_kafka_survives_full_local_preparation_and_repeat(
    prepared_owner: PreparedOwner,
) -> None:
    root, env, _ = prepared_owner
    write_environment(root, env)
    paths = [
        root / ".env",
        *(root / "secrets/kafka-runtime").iterdir(),
        *(root / "secrets/kafka-admin").iterdir(),
    ]
    before = {path: path.read_bytes() for path in paths}
    assert MODULE.main() == 0
    password = (
        root
        / env["AELEV_INFRASTRUCTURE_TRANSLATOR_DATABASE_SECRET_ROOT"]
        / "postgres-password"
    )
    password_before = password.read_bytes()
    assert password_before.strip()
    assert MODULE.main() == 0
    assert {path: path.read_bytes() for path in paths} == before
    assert password.read_bytes() == password_before


def test_default_plaintext_remains_local_and_needs_no_kafka_pem(
    prepared_owner: PreparedOwner,
) -> None:
    root, env, _ = prepared_owner
    env["AELEV_INFRASTRUCTURE_TRANSLATOR_KAFKA_SECURITY_PROTOCOL"] = "PLAINTEXT"
    for directory in (root / "secrets/kafka-runtime", root / "secrets/kafka-admin"):
        for path in directory.iterdir():
            path.unlink()
    write_environment(root, env)
    assert MODULE.main() == 0
    assert not list((root / "secrets/kafka-runtime").iterdir())


@pytest.mark.parametrize(
    "conflict",
    [
        "missing-admin",
        "foreign-ca",
        "wrong-key",
        "absolute-filename",
        "open-key",
        "production",
        "database-mode",
        "telemetry",
    ],
)
def test_bad_prepared_kafka_or_nonlocal_profile_refuses_before_local_secret_creation(
    prepared_owner: PreparedOwner, conflict: str
) -> None:
    root, env, issuer = prepared_owner
    runtime = root / "secrets/kafka-runtime"
    if conflict == "missing-admin":
        (root / "secrets/kafka-admin/client.crt").unlink()
    elif conflict == "foreign-ca":
        foreign = Authority(root.parent / "foreign-issuer")
        (runtime / "ca.crt").write_bytes(foreign.cert.read_bytes())
    elif conflict == "wrong-key":
        _, key = issuer.leaf([])
        (runtime / "client.key").write_bytes(key.read_bytes())
    elif conflict == "absolute-filename":
        env["AELEV_INFRASTRUCTURE_TRANSLATOR_KAFKA_CA_FILE"] = str(runtime / "ca.crt")
    elif conflict == "open-key":
        (runtime / "client.key").chmod(0o644)
    elif conflict == "production":
        env["AELEV_INFRASTRUCTURE_TRANSLATOR_ENVIRONMENT"] = "production"
    elif conflict == "database-mode":
        env["AELEV_INFRASTRUCTURE_TRANSLATOR_DATABASE_SSLMODE"] = "verify-full"
    else:
        env["AELEV_INFRASTRUCTURE_TRANSLATOR_OTLP_HTTP_ENDPOINT"] = (
            "https://own-sender:4318"
        )
    write_environment(root, env)
    assert MODULE.main() == 2
    assert not (root / "secrets/database/postgres-password").exists()
