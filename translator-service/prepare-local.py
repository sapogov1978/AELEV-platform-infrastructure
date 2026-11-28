#!/usr/bin/env python3
"""Prepare missing local-only Translator inputs without replacing operator state."""

from __future__ import annotations

import argparse
import json
import os
import re
import secrets
import shutil
import ssl
import stat
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent


class PreparationError(RuntimeError):
    """A stable, secret-free local preparation failure."""


def read_env(path: Path) -> dict[str, str]:
    values: dict[str, str] = {}
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line or line.lstrip().startswith("#"):
            continue
        key, separator, value = line.partition("=")
        if not separator or not key or key in values:
            raise PreparationError(f"TRANSLATOR_LOCAL_ENV_INVALID:{number}")
        values[key] = value
    return values


def owned_path(value: str) -> Path:
    path = (ROOT / value).resolve()
    if path != ROOT and ROOT not in path.parents:
        raise PreparationError("TRANSLATOR_LOCAL_PATH_OUTSIDE_OWNER")
    return path


def private_mode_allowed(path: Path, secret_gid: int) -> bool:
    mode = stat.S_IMODE(path.stat().st_mode)
    return mode == 0o600 or (mode == 0o640 and path.stat().st_gid == secret_gid)


def private_file(path: Path, value: str, secret_gid: int) -> None:
    path.parent.mkdir(parents=True, exist_ok=True, mode=0o750)
    if path.exists():
        if (
            not path.is_file()
            or not path.read_text(encoding="utf-8").strip()
            or not private_mode_allowed(path, secret_gid)
        ):
            raise PreparationError("TRANSLATOR_LOCAL_SECRET_INVALID")
        return
    descriptor = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(descriptor, "w", encoding="utf-8") as output:
        output.write(value + "\n")


def prepared_kafka_identity(
    env: dict[str, str], *, admin: bool, secret_gid: int
) -> None:
    """Validate already delivered own SSL files; never issue or replace them."""
    prefix = "AELEV_INFRASTRUCTURE_TRANSLATOR_KAFKA_"
    root_key = prefix + ("ADMIN_SECRET_ROOT" if admin else "SECRET_ROOT")
    root = ROOT / env[root_key]
    if any(path.is_symlink() for path in (root, *root.parents)):
        raise PreparationError("TRANSLATOR_LOCAL_KAFKA_IDENTITY_INVALID")
    root = owned_path(env[root_key])
    files: list[Path] = []
    for suffix in ("CA_FILE", "CLIENT_CERT_FILE", "CLIENT_KEY_FILE"):
        name = env[prefix + ("ADMIN_" if admin else "") + suffix]
        if name == "NONE" or not name or Path(name).name != name:
            raise PreparationError("TRANSLATOR_LOCAL_KAFKA_IDENTITY_INVALID")
        path = root / name
        if (
            path.is_symlink()
            or not path.is_file()
            or not 0 < path.stat().st_size <= 131072
        ):
            raise PreparationError("TRANSLATOR_LOCAL_KAFKA_IDENTITY_INVALID")
        files.append(path)
    ca, certificate, key = files
    if not private_mode_allowed(key, secret_gid):
        raise PreparationError("TRANSLATOR_LOCAL_KAFKA_IDENTITY_INVALID")
    for path in (ca, certificate):
        raw = path.read_bytes()
        if (
            re.fullmatch(
                rb"(?:-----BEGIN CERTIFICATE-----\r?\n[A-Za-z0-9+/=\r\n]+"
                rb"-----END CERTIFICATE-----\s*)+",
                raw,
            )
            is None
        ):
            raise PreparationError("TRANSLATOR_LOCAL_KAFKA_IDENTITY_INVALID")
    try:
        # This CA authenticates the remote broker, not the issuer of our client.
        context = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
        context.load_verify_locations(cafile=str(ca))
        if len(context.get_ca_certs()) != ca.read_bytes().count(
            b"-----BEGIN CERTIFICATE-----"
        ):
            raise PreparationError("TRANSLATOR_LOCAL_KAFKA_IDENTITY_INVALID")

        def reject_password() -> str:
            raise PreparationError("TRANSLATOR_LOCAL_KAFKA_IDENTITY_INVALID")

        context.load_cert_chain(certificate, key, password=reject_password)
        result = subprocess.run(
            [
                "openssl",
                "x509",
                "-noout",
                "-purpose",
                "-dates",
                "-ext",
                "basicConstraints,extendedKeyUsage",
                "-in",
                str(certificate),
            ],
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            timeout=10,
            check=False,
        )
        if result.returncode:
            raise PreparationError("TRANSLATOR_LOCAL_KAFKA_IDENTITY_INVALID")
        details = result.stdout.decode("ascii")
        lines = details.splitlines()
        dates = dict(
            line.split("=", 1)
            for line in lines
            if line.startswith(("notBefore=", "notAfter="))
        )
        now = time.time()
        if (
            "SSL client : Yes" not in lines
            or "SSL client CA : No" not in lines
            or "TLS Web Client Authentication" not in details
            or "CA:FALSE" not in details
            or not ssl.cert_time_to_seconds(dates.get("notBefore", ""))
            <= now
            < ssl.cert_time_to_seconds(dates.get("notAfter", ""))
        ):
            raise PreparationError("TRANSLATOR_LOCAL_KAFKA_IDENTITY_INVALID")
    except (OSError, ValueError, subprocess.TimeoutExpired) as error:
        raise PreparationError("TRANSLATOR_LOCAL_KAFKA_IDENTITY_INVALID") from error


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--identity-ca", type=Path, required=True)
    arguments = parser.parse_args()
    try:
        env = read_env(ROOT / ".env")
        kafka_protocol = env.get(
            "AELEV_INFRASTRUCTURE_TRANSLATOR_KAFKA_SECURITY_PROTOCOL"
        )
        if (
            env.get("AELEV_INFRASTRUCTURE_TRANSLATOR_ENVIRONMENT") != "local"
            or env.get("AELEV_INFRASTRUCTURE_TRANSLATOR_DATABASE_SSLMODE") != "disable"
            or kafka_protocol not in {"PLAINTEXT", "SSL"}
            or env.get("AELEV_INFRASTRUCTURE_TRANSLATOR_OTLP_HTTP_ENDPOINT")
        ):
            raise PreparationError("TRANSLATOR_LOCAL_PROFILE_REQUIRED")
        secret_gid_text = env["AELEV_INFRASTRUCTURE_TRANSLATOR_SECRET_GID"]
        if not secret_gid_text.isdecimal():
            raise PreparationError("TRANSLATOR_LOCAL_SECRET_GID_INVALID")
        secret_gid = int(secret_gid_text)
        if kafka_protocol == "SSL":
            for admin in (False, True):
                prepared_kafka_identity(env, admin=admin, secret_gid=secret_gid)
        database = owned_path(
            env["AELEV_INFRASTRUCTURE_TRANSLATOR_DATABASE_SECRET_ROOT"]
        )
        private_file(
            database / "postgres-password", secrets.token_urlsafe(32), secret_gid
        )
        for key in (
            "AELEV_INFRASTRUCTURE_TRANSLATOR_KAFKA_SECRET_ROOT",
            "AELEV_INFRASTRUCTURE_TRANSLATOR_KAFKA_ADMIN_SECRET_ROOT",
        ):
            owned_path(env[key]).mkdir(parents=True, exist_ok=True, mode=0o750)
        telemetry = owned_path(
            env["AELEV_INFRASTRUCTURE_TRANSLATOR_TELEMETRY_SECRET_ROOT"]
        )
        (telemetry / "client").mkdir(parents=True, exist_ok=True, mode=0o750)
        tls = owned_path(env["AELEV_INFRASTRUCTURE_TRANSLATOR_API_TLS_ROOT"])
        pki_root = tls.parent
        required = (
            pki_root / "api-ca/ca.crt",
            pki_root / "api-ca/ca.key",
            tls / "server.crt",
            tls / "server.key",
            tls / "clients-ca.crt",
            pki_root / "api-operator/operator.crt",
            pki_root / "api-operator/operator.key",
            pki_root / "api-operator/api-ca.crt",
            pki_root / "api-operator/operator.p12",
            pki_root / "api-operator/p12-password",
        )
        if pki_root.exists():
            if not all(path.is_file() and path.stat().st_size for path in required):
                raise PreparationError("TRANSLATOR_LOCAL_PKI_PARTIAL")
            private = (
                pki_root / "api-ca/ca.key",
                tls / "server.key",
                pki_root / "api-operator/operator.key",
                pki_root / "api-operator/operator.p12",
                pki_root / "api-operator/p12-password",
            )
            if any(not private_mode_allowed(path, secret_gid) for path in private):
                raise PreparationError("TRANSLATOR_LOCAL_PKI_PERMISSION_INVALID")
        else:
            result = subprocess.run(
                [
                    sys.executable,
                    str(ROOT / "prepare-api-tls.py"),
                    "--local",
                    "--output",
                    str(pki_root),
                ],
                cwd=ROOT,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                check=False,
            )
            if result.returncode:
                raise PreparationError("TRANSLATOR_LOCAL_PKI_PREPARATION_FAILED")
        identity_ca = arguments.identity_ca.resolve()
        if not identity_ca.is_file() or not identity_ca.stat().st_size:
            raise PreparationError("TRANSLATOR_LOCAL_IDENTITY_CA_MISSING")
        trusted_identity = tls / env["AELEV_INFRASTRUCTURE_TRANSLATOR_API_OIDC_CA_FILE"]
        if trusted_identity.exists():
            if trusted_identity.read_bytes() != identity_ca.read_bytes():
                raise PreparationError("TRANSLATOR_LOCAL_IDENTITY_CA_MISMATCH")
        else:
            shutil.copyfile(identity_ca, trusted_identity)
            trusted_identity.chmod(0o644)
        print(
            json.dumps(
                {
                    "status": "PREPARED",
                    "owner": "translator-service",
                    "existing_state_replaced": False,
                },
                sort_keys=True,
            )
        )
        return 0
    except (OSError, KeyError, PreparationError) as error:
        code = (
            str(error) if isinstance(error, PreparationError) else type(error).__name__
        )
        print(json.dumps({"status": "BLOCKED", "code": code}), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
