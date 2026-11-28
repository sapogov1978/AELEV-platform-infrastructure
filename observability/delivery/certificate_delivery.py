"""Receive the existing public renewal envelope in an owner PEM volume.

The private key, identity policy, lifecycle settings and peer trust are placed
once by the owner. This receiver never receives keys or retargets peer trust.
"""

from __future__ import annotations

import base64
import fcntl
import hashlib
import json
import math
import os
import re
import ssl
import sys
import tempfile
import time
from pathlib import Path
from typing import Any, cast

ROOT = Path("/var/lib/aelev-renewal")
LIMIT = 1024 * 1024


def require(value: bool) -> None:
    if not value:
        raise ValueError("CERTIFICATE_DELIVERY_SCOPE_INVALID")


def encoded(value: Any) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":")).encode()


def read(path: Path, maximum: int = 65536) -> bytes:
    require(not any(p.is_symlink() for p in (path, *path.parents)))
    require(path.is_file() and 0 < path.stat().st_size <= maximum)
    return path.read_bytes()


def atomic(path: Path, raw: bytes) -> None:
    require(path.parent.is_dir() and not path.is_symlink())
    descriptor, name = tempfile.mkstemp(prefix=".certificate-", dir=path.parent)
    temporary = Path(name)
    try:
        with os.fdopen(descriptor, "wb") as stream:
            os.fchmod(stream.fileno(), 0o600)
            stream.write(raw)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, path)
        descriptor = os.open(path.parent, os.O_RDONLY | os.O_DIRECTORY)
        try:
            os.fsync(descriptor)
        finally:
            os.close(descriptor)
    finally:
        temporary.unlink(missing_ok=True)


def public_bundle(raw: bytes) -> list[dict[str, Any]]:
    require(0 < len(raw) <= 65536)
    require(
        re.fullmatch(
            rb"(?:-----BEGIN CERTIFICATE-----\r?\n[A-Za-z0-9+/=\r\n]+"
            rb"-----END CERTIFICATE-----\s*)+",
            raw,
        )
        is not None
    )
    require(1 <= raw.count(b"-----BEGIN CERTIFICATE-----") <= 8)
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
    context.load_verify_locations(cadata=raw.decode("ascii"))
    require(len(context.get_ca_certs()) == raw.count(b"-----BEGIN CERTIFICATE-----"))
    return context.get_ca_certs()


def certificate(path: Path, key: Path, issuer: Path, role: str) -> dict[str, Any]:
    """The existing bounded MemoryBIO proof, with purpose and actual key matching."""

    def reject_password() -> str:
        raise ValueError("CERTIFICATE_DELIVERY_ENCRYPTED_KEY_UNSUPPORTED")

    client = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
    client.check_hostname = False
    server = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    server.load_cert_chain(path, key, password=reject_password)
    if role == "server":
        client.load_verify_locations(cafile=issuer)
        client.verify_flags |= ssl.VERIFY_X509_STRICT
    else:
        client.verify_mode = ssl.CERT_NONE
        client.load_cert_chain(path, key, password=reject_password)
        server.load_verify_locations(cafile=issuer)
        server.verify_mode = ssl.CERT_REQUIRED
        server.verify_flags |= ssl.VERIFY_X509_STRICT
    ci, co, si, so = ssl.MemoryBIO(), ssl.MemoryBIO(), ssl.MemoryBIO(), ssl.MemoryBIO()
    c, s = (
        client.wrap_bio(ci, co, server_side=False),
        server.wrap_bio(si, so, server_side=True),
    )
    complete: set[str] = set()
    for _ in range(32):
        for name, endpoint in (("client", c), ("server", s)):
            if name not in complete:
                try:
                    endpoint.do_handshake()
                    complete.add(name)
                except ssl.SSLWantReadError:
                    pass
        si.write(co.read())
        ci.write(so.read())
        if len(complete) == 2:
            value = c.getpeercert() if role == "server" else s.getpeercert()
            require(isinstance(value, dict))
            return cast(dict[str, Any], value)
    raise ValueError("CERTIFICATE_DELIVERY_TLS_INVALID")


def settings(directory: Path, consumer: str, report_name: str) -> dict[str, Any]:
    found = []
    # Names are declared by the owner; there is no global settings filename.
    for path in directory.iterdir():
        if path.name in {
            "client.key",
            "server.key",
            "client.crt",
            "server.crt",
            "ca.crt",
            "client-ca.crt",
            report_name,
        } or path.name.startswith("."):
            continue
        try:
            value = json.loads(read(path, 16384))
        except (ValueError, UnicodeError):
            continue
        if isinstance(value, dict) and set(value) == {
            "consumer_owner",
            "report",
            "certificates",
        }:
            found.append(value)
    require(len(found) == 1)
    value = found[0]
    require(value["consumer_owner"] == consumer and isinstance(value["report"], str))
    require(
        Path(value["report"]).is_absolute()
        and Path(value["report"]).name == report_name
    )
    require(
        isinstance(value["certificates"], dict)
        and 1 <= len(value["certificates"]) <= 16
    )
    require(
        all(
            isinstance(k, str) and isinstance(v, str) and Path(v).is_absolute()
            for k, v in value["certificates"].items()
        )
    )
    return value


def run(value: dict[str, Any], root: Path = ROOT) -> dict[str, Any]:
    require(
        set(value)
        == {
            "owner",
            "schema_version",
            "consumer_owner",
            "installation_id",
            "destinations",
            "report_destination",
            "report",
            "certificates",
        }
    )
    require(
        value["owner"] == "telemetry-certificate-renewal"
        and type(value["schema_version"]) is int
        and value["schema_version"] in {1, 2}
    )
    consumer = value["consumer_owner"]
    require(
        isinstance(consumer, str)
        and re.fullmatch(r"[a-z][a-z0-9-]{0,62}", consumer) is not None
    )
    target = value["report_destination"]
    require(isinstance(target, dict) and set(target) == {"volume", "role", "file"})
    require(
        target["file"]
        not in {
            "identity.json",
            "transport.json",
            "client.key",
            "server.key",
            "client.crt",
            "server.crt",
            "ca.crt",
            "client-ca.crt",
        }
    )
    require(isinstance(value["destinations"], list))
    for item in [*value["destinations"], target]:
        require(
            isinstance(item, dict)
            and all(
                isinstance(item.get(k), str)
                and re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_.-]{0,100}", item[k])
                is not None
                for k in ("role", "file")
            )
        )
        require(item["role"] == target["role"] and item["volume"] == target["volume"])
    directory = root / target["role"]
    policy = None
    config = None
    if (directory / "identity.json").exists():
        config = settings(directory, consumer, target["file"])
        policy = json.loads(read(directory / "identity.json", 16384))
        require(
            set(policy)
            == {
                "schema_version",
                "environment",
                "delivery",
                "server_spiffe_id",
                "client_spiffe_id",
            }
            and type(policy["schema_version"]) is int
            and policy["schema_version"] == 1
            and policy["delivery"] == "pem-files-v1"
            and policy["environment"] in {"local", "test", "production"}
        )
    selected = {item["id"]: item for item in value["destinations"]}
    require(
        len(selected) == len(value["destinations"])
        and bool(selected)
        and (config is None or set(selected) == set(config["certificates"]))
    )
    require(
        all(
            set(v) == {"id", "volume", "role", "file"}
            and (config is None or Path(config["certificates"][k]).name == v["file"])
            and v["file"] in {"client.crt", "server.crt"}
            for k, v in selected.items()
        )
    )
    report = value["report"]
    require(
        isinstance(report, dict)
        and report.get("owner") == value["owner"]
        and report.get("schema_version") == 1
        and report.get("consumer_owner") == consumer
    )
    checked: Any = report.get("checked_at")
    require(
        type(checked) in (int, float)
        and math.isfinite(checked)
        and 0 <= time.time() - checked <= 180
    )
    require(type(report.get("healthy")) is bool)
    healthy = report["healthy"]
    if not healthy:
        require(report.get("ready") is False and report.get("renewal_healthy") is False)
    if report.get("ready") is True:
        success: Any = report.get("last_success_at")
        require(
            type(success) in (int, float)
            and math.isfinite(success)
            and 0 <= success <= time.time()
        )
    require(
        isinstance(value["certificates"], list)
        and (
            len(value["certificates"]) == len(selected)
            if healthy
            else not value["certificates"]
        )
    )
    status = directory / target["file"]
    descriptor = os.open(
        directory / ("." + target["file"] + ".lock"),
        os.O_CREAT | os.O_RDWR | os.O_NOFOLLOW,
        0o600,
    )
    try:
        fcntl.flock(descriptor, fcntl.LOCK_EX | fcntl.LOCK_NB)
        if status.exists():
            require(checked >= json.loads(read(status)).get("checked_at", 0))
        hashes: dict[str, str] = {}
        prepared = []
        entries = report.get("certificates", [])
        require(
            isinstance(entries, list)
            and all(isinstance(v, dict) for v in entries)
            and {v.get("id") for v in entries} == set(selected)
        )
        by_id = {v["id"]: v for v in entries}
        require(len(by_id) == len(entries))
        for item in value["certificates"]:
            require(
                set(item) == {"id", "certificate_base64", "issuer_certificate_base64"}
                and item["id"] in selected
                and item["id"] not in hashes
            )
            name = item["id"]
            destination = directory / selected[name]["file"]
            # Non-compute owners already place their approved initial identity.
            # Kafka/SQL certificate DNs do not acquire an HTTP URI policy here.
            require(policy is not None or destination.is_file())
            role = destination.stem
            key = directory / (role + ".key")
            read(key)
            require(key.stat().st_mode & 0o077 == 0)
            trust = directory / ("ca.crt" if role == "client" else "client-ca.crt")
            public_bundle(read(trust))
            raw = base64.b64decode(item["certificate_base64"], validate=True)
            issuer_raw = base64.b64decode(
                item["issuer_certificate_base64"], validate=True
            )
            issuer_certificates = public_bundle(issuer_raw)
            require(
                0 < len(raw) <= 65536
                and raw.count(b"-----BEGIN CERTIFICATE-----") == 1
                and b"PRIVATE KEY" not in raw
            )
            digest = hashlib.sha256(raw).hexdigest()
            require(
                by_id[name].get("healthy") is True
                and by_id[name].get("certificate_sha256") == digest
            )
            ca_expiry = by_id[name].get("ca_expires_at")
            require(
                type(ca_expiry) in (int, float)
                and math.isfinite(ca_expiry)
                and ca_expiry
                in {
                    ssl.cert_time_to_seconds(ca["notAfter"])
                    for ca in issuer_certificates
                }
            )
            with tempfile.TemporaryDirectory(prefix="public-certificate-") as temporary:
                cert, issuer = (
                    Path(temporary) / "leaf.crt",
                    Path(temporary) / "issuer.crt",
                )
                cert.write_bytes(raw)
                issuer.write_bytes(issuer_raw)
                decoded = certificate(cert, key, issuer, role)
            if policy is not None:
                require(
                    [v for k, v in decoded.get("subjectAltName", ()) if k == "URI"]
                    == [policy[role + "_spiffe_id"]]
                )
            expiry = ssl.cert_time_to_seconds(decoded["notAfter"])
            require(
                expiry == by_id[name].get("certificate_expires_at")
                and expiry - time.time() > 30 * 86400
            )
            if destination.exists():
                # The trusted sender pins the approved issuer and full X.509
                # scope; decoding the prior leaf also permits expired recovery.
                old = getattr(ssl, "_ssl")._test_decode_cert(str(destination))  # noqa: B009
                require(
                    old["subject"] == decoded["subject"]
                    and old.get("subjectAltName") == decoded.get("subjectAltName")
                    and expiry >= ssl.cert_time_to_seconds(old["notAfter"])
                )
            prepared.append((destination, raw))
            hashes[name] = digest
        for destination, raw in prepared:
            if not destination.exists() or read(destination) != raw:
                atomic(destination, raw)
        # Public issuer validates our own leaf; it never replaces peer trust.
        atomic(status, encoded(report))
        return {
            "code": "CERTIFICATE_DELIVERY_VERIFIED",
            "installation_id": value["installation_id"],
            "report_sha256": hashlib.sha256(encoded(report)).hexdigest(),
            "certificate_sha256": hashes,
        }
    finally:
        os.close(descriptor)


def main() -> None:
    try:
        raw = sys.stdin.buffer.read(LIMIT + 1)
        require(len(raw) <= LIMIT)
        print(json.dumps(run(json.loads(raw))))
    except (OSError, ValueError, TypeError, KeyError, OverflowError):
        sys.stderr.write('{"code":"CERTIFICATE_DELIVERY_FAILED"}\n')
        raise SystemExit(1) from None


if __name__ == "__main__":
    main()
