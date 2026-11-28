"""Real local TLS validation of the public receiver; no Docker/provider calls."""

from __future__ import annotations

import ast
import base64
import copy
import hashlib
import importlib.machinery
import importlib.util
import json
import ssl
import sys
import time
from pathlib import Path
from types import CodeType

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "translator-service/test"))
from provider_tls_fixtures import CLIENT, SERVER, Authority  # noqa: E402

SPEC = importlib.util.spec_from_file_location(
    "public_certificate_receiver",
    ROOT / "observability/delivery/certificate_delivery.py",
)
assert SPEC is not None and SPEC.loader is not None
receiver = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(receiver)


@pytest.fixture
def delivered(tmp_path: Path) -> tuple[Path, dict, Authority]:
    tmp_path = tmp_path.resolve()
    issuer = Authority(tmp_path / "issuer")
    peer_issuer = Authority(tmp_path / "peer-issuer")
    leaf, key = issuer.leaf([CLIENT])
    root = tmp_path / "volumes"
    directory = root / "tls"
    directory.mkdir(parents=True, mode=0o700)
    (directory / "client.key").write_bytes(key.read_bytes())
    (directory / "client.key").chmod(0o600)
    # Own and peer issuers are explicit; delivery must not replace this bundle.
    (directory / "ca.crt").write_bytes(
        peer_issuer.cert.read_bytes() + issuer.cert.read_bytes()
    )
    (directory / "identity.json").write_text(
        json.dumps(
            {
                "schema_version": 1,
                "environment": "test",
                "delivery": "pem-files-v1",
                "server_spiffe_id": SERVER,
                "client_spiffe_id": CLIENT,
            }
        )
    )
    (directory / "explicit-owner-settings").write_text(
        json.dumps(
            {
                "consumer_owner": "translator-service",
                "report": "/run/secrets/own/owner-report.json",
                "certificates": {"declared-client": "/run/secrets/own/client.crt"},
            }
        )
    )
    decode = getattr(ssl, "_ssl")._test_decode_cert  # noqa: B009
    report = {
        "schema_version": 1,
        "owner": "telemetry-certificate-renewal",
        "consumer_owner": "translator-service",
        "healthy": True,
        "renewal_healthy": True,
        "ready": True,
        "checked_at": time.time(),
        "last_success_at": time.time(),
        "certificates": [
            {
                "id": "declared-client",
                "healthy": True,
                "certificate_sha256": hashlib.sha256(leaf.read_bytes()).hexdigest(),
                "certificate_expires_at": ssl.cert_time_to_seconds(
                    decode(str(leaf))["notAfter"]
                ),
                "ca_expires_at": ssl.cert_time_to_seconds(
                    decode(str(issuer.cert))["notAfter"]
                ),
            }
        ],
    }
    payload = {
        "schema_version": 2,
        "owner": "telemetry-certificate-renewal",
        "consumer_owner": "translator-service",
        "installation_id": "owner-installation",
        "destinations": [
            {
                "id": "declared-client",
                "role": "tls",
                "volume": "owner-installation_tls",
                "file": "client.crt",
            }
        ],
        "report_destination": {
            "role": "tls",
            "volume": "owner-installation_tls",
            "file": "owner-report.json",
        },
        "report": report,
        "certificates": [
            {
                "id": "declared-client",
                "certificate_base64": base64.b64encode(leaf.read_bytes()).decode(),
                "issuer_certificate_base64": base64.b64encode(
                    issuer.cert.read_bytes()
                ).decode(),
            }
        ],
    }
    return root, payload, issuer


def test_real_initial_delivery_and_exact_replay_preserve_key_and_peer_trust(
    delivered: tuple,
) -> None:
    root, payload, _ = delivered
    directory = root / "tls"
    before = {
        name: (directory / name).read_bytes()
        for name in ("client.key", "ca.crt", "identity.json", "explicit-owner-settings")
    }
    result = receiver.run(payload, root)
    assert result["code"] == "CERTIFICATE_DELIVERY_VERIFIED"
    assert result["certificate_sha256"] == {
        "declared-client": hashlib.sha256(
            (directory / "client.crt").read_bytes()
        ).hexdigest()
    }
    assert (
        result["report_sha256"]
        == hashlib.sha256(receiver.encoded(payload["report"])).hexdigest()
    )
    assert receiver.run(payload, root) == result
    assert before == {name: (directory / name).read_bytes() for name in before}
    assert (directory / "owner-report.json").read_bytes() == receiver.encoded(
        payload["report"]
    )


@pytest.mark.parametrize(
    "failure",
    [
        "wrong-key",
        "wrong-uri",
        "wrong-issuer",
        "wrong-hash",
        "wrong-owner",
        "stale",
        "incomplete",
    ],
)
def test_bad_public_delivery_refuses_before_leaf_or_report_changes(
    delivered: tuple, failure: str
) -> None:
    root, original, issuer = delivered
    payload = copy.deepcopy(original)
    directory = root / "tls"
    if failure in {"wrong-key", "wrong-uri"}:
        leaf, key = issuer.leaf([SERVER if failure == "wrong-uri" else CLIENT])
        payload["certificates"][0]["certificate_base64"] = base64.b64encode(
            leaf.read_bytes()
        ).decode()
        payload["report"]["certificates"][0]["certificate_sha256"] = hashlib.sha256(
            leaf.read_bytes()
        ).hexdigest()
        if failure == "wrong-uri":
            (directory / "client.key").write_bytes(key.read_bytes())
    elif failure == "wrong-issuer":
        foreign = Authority(root.parent / "wrong-issuer")
        payload["certificates"][0]["issuer_certificate_base64"] = base64.b64encode(
            foreign.cert.read_bytes()
        ).decode()
    elif failure == "wrong-hash":
        payload["report"]["certificates"][0]["certificate_sha256"] = "0" * 64
    elif failure == "wrong-owner":
        payload["consumer_owner"] = "foreign-owner"
    elif failure == "stale":
        payload["report"]["checked_at"] = time.time() - 181
    else:
        payload["destinations"] = []
    with pytest.raises((ValueError, ssl.SSLError)):
        receiver.run(payload, root)
    assert not (directory / "client.crt").exists()
    assert not (directory / "owner-report.json").exists()


def test_negative_receipt_withdraws_readiness_without_rotating_material(
    delivered: tuple,
) -> None:
    root, payload, _ = delivered
    receiver.run(payload, root)
    current = (root / "tls/client.crt").read_bytes()
    payload["certificates"] = []
    payload["report"].update(
        healthy=False, ready=False, renewal_healthy=False, checked_at=time.time()
    )
    payload["report"]["certificates"][0]["healthy"] = False
    assert receiver.run(payload, root)["certificate_sha256"] == {}
    assert (root / "tls/client.crt").read_bytes() == current
    assert json.loads((root / "tls/owner-report.json").read_bytes())["ready"] is False


def test_plain_kafka_owner_renews_existing_dn_identity_without_http_policy(
    delivered: tuple,
) -> None:
    root, payload, issuer = delivered
    directory = root / "tls"
    leaf, key = issuer.leaf([])
    (directory / "identity.json").unlink()
    (directory / "explicit-owner-settings").unlink()
    (directory / "client.key").write_bytes(key.read_bytes())
    (directory / "client.crt").write_bytes(leaf.read_bytes())
    payload["consumer_owner"] = payload["report"]["consumer_owner"] = (
        "policy-management"
    )
    payload["certificates"][0]["certificate_base64"] = base64.b64encode(
        leaf.read_bytes()
    ).decode()
    payload["report"]["certificates"][0]["certificate_sha256"] = hashlib.sha256(
        leaf.read_bytes()
    ).hexdigest()
    before = {
        name: (directory / name).read_bytes() for name in ("client.key", "ca.crt")
    }
    assert receiver.run(payload, root)["code"] == "CERTIFICATE_DELIVERY_VERIFIED"
    assert before == {name: (directory / name).read_bytes() for name in before}
    assert not (directory / "identity.json").exists()
    (directory / "client.crt").unlink()
    with pytest.raises(ValueError):
        receiver.run(payload, root)


def test_report_destination_cannot_overwrite_preplaced_identity_policy(
    delivered: tuple,
) -> None:
    root, payload, _ = delivered
    directory = root / "tls"
    before = (directory / "identity.json").read_bytes()
    payload["report_destination"]["file"] = "identity.json"
    with pytest.raises(ValueError):
        receiver.run(payload, root)
    assert (directory / "identity.json").read_bytes() == before
    assert not (directory / "client.crt").exists()


def test_private_preplacement_payload_remains_closed_under_python_optimization(
    tmp_path: Path,
) -> None:
    import prepare_identity_volume as prepare

    assert not any(
        isinstance(node, ast.Assert) for node in ast.walk(ast.parse(prepare.PAYLOAD))
    )
    payload_path = tmp_path / "preplacement.py"
    payload_path.write_text(prepare.PAYLOAD, encoding="utf-8")

    class OptimizedSourceLoader(importlib.machinery.SourceFileLoader):
        def get_code(self, fullname: str) -> CodeType:
            source = self.get_source(fullname)
            if source is None:
                raise ValueError("own preplacement fixture source is missing")
            return compile(source, self.path, "exec", optimize=2)

    loader = OptimizedSourceLoader("preplacement", str(payload_path))
    spec = importlib.util.spec_from_loader("preplacement", loader)
    assert spec is not None
    module = importlib.util.module_from_spec(spec)
    previous = sys.argv
    sys.argv = ["preparation", "10001", "10001", "[]", "owner"]
    try:
        with pytest.raises(
            ValueError, match="OWNER_IDENTITY_PREPLACEMENT_SCOPE_INVALID"
        ):
            loader.exec_module(module)
    finally:
        sys.argv = previous


@pytest.mark.parametrize("conflict", ["foreign-volume", "wrong-image-capability"])
def test_preplacement_scope_conflict_never_launches_a_writer(
    delivered: tuple, monkeypatch: pytest.MonkeyPatch, conflict: str
) -> None:
    import prepare_identity_volume as prepare

    root, payload, _ = delivered
    directory = root / "tls"
    docker = root / "docker"
    docker.write_text("#!/bin/sh\nexit 1\n")
    docker.chmod(0o700)
    spec = {
        "schema_version": 2,
        "consumer_owner": "translator-service",
        "installation_id": "owner-installation",
        "project": "owner-installation",
        "docker": str(docker),
        "docker_endpoint": "unix:///tmp/test.sock",
        "daemon_id": "89ff420b-c681-46be-a35e-df6e2b83d1ef",
        "image": "sha256:" + "a" * 64,
        "destinations": payload["destinations"],
        "report": payload["report_destination"],
    }
    calls = []

    def command(_spec: dict, *args: str) -> bytes:
        calls.append(args)
        if args[0] == "info":
            return spec["daemon_id"].encode()
        if args[:2] == ("image", "inspect"):
            return json.dumps(
                {
                    "Id": spec["image"],
                    "Os": "linux",
                    "Config": {
                        "Labels": {
                            "io.aelev.certificate-delivery": (
                                "0" if conflict == "wrong-image-capability" else "1"
                            )
                        }
                    },
                }
            ).encode()
        if args[:2] == ("volume", "ls"):
            return b"owner-installation_tls\n"
        if args[:2] == ("volume", "inspect"):
            return json.dumps(
                {
                    "Name": "owner-installation_tls",
                    "Driver": "local",
                    "Scope": "local",
                    "Options": {},
                    "CreatedAt": "2026-11-24T00:00:00Z",
                    "Labels": {
                        "io.aelev.owner": "foreign-owner",
                        "io.aelev.installation": "owner-installation",
                        "io.aelev.role": "tls",
                    },
                }
            ).encode()
        raise AssertionError("a mutating Docker operation was attempted")

    monkeypatch.setattr(prepare.delivery, "command", command)
    with pytest.raises(ValueError):
        prepare.prepare(
            spec,
            "owner-installation_tls",
            directory / "client.key",
            directory / "identity.json",
            directory / "explicit-owner-settings",
            10001,
            10001,
            trust=[directory / "ca.crt"],
        )
    assert not any(
        args[0] == "run" or args[:2] == ("volume", "create") for args in calls
    )
