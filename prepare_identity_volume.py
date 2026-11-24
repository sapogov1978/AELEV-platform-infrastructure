"""One-time own PEM preplacement using the existing renewal-delivery binding.

Keys and trusted configuration are never overwritten. Public renewal remains
the separate existing bind-delivery/once/check interface.
"""

from __future__ import annotations

import argparse
import json
import re
import ssl
import stat
import sys
import uuid
from pathlib import Path
from typing import Any

import renewal_delivery as delivery


def require(value: bool) -> None:
    if not value:
        raise ValueError("OWNER_IDENTITY_PREPLACEMENT_SCOPE_INVALID")


def source(path: Path, *, key: bool = False) -> None:
    require(
        path.is_absolute() and not any(p.is_symlink() for p in (path, *path.parents))
    )
    metadata = path.stat()
    require(
        stat.S_ISREG(metadata.st_mode)
        and metadata.st_nlink == 1
        and 0 < metadata.st_size <= 262144
    )
    require(not key or stat.S_IMODE(metadata.st_mode) == 0o600)
    require("," not in str(path))


PAYLOAD = r"""
def _need(value, code):
    if not value: raise ValueError(code)
import hashlib, json, os, pathlib, re, ssl, stat, sys
root = pathlib.Path('/target')
uid, gid = (int(sys.argv[1]), int(sys.argv[2]))
names = json.loads(sys.argv[3])
consumer = sys.argv[4]
_need(3 <= len(names) <= 6 and len(names) == len(set(names)), 'OWNER_IDENTITY_PREPLACEMENT_SCOPE_INVALID')
_need(all((re.fullmatch('[a-zA-Z0-9][a-zA-Z0-9_.-]{0,100}', n) for n in names)), 'OWNER_IDENTITY_PREPLACEMENT_SCOPE_INVALID')
raw = []
for i in range(len(names)):
    p = pathlib.Path('/source') / str(i)
    s = p.lstat()
    _need(stat.S_ISREG(s.st_mode) and s.st_nlink == 1 and (0 < s.st_size <= 262144), 'OWNER_IDENTITY_PREPLACEMENT_SCOPE_INVALID')
    raw.append(p.read_bytes())
policy = json.loads(raw[1])
settings = json.loads(raw[2])
_need(set(policy) == {'schema_version', 'environment', 'delivery', 'server_spiffe_id', 'client_spiffe_id'}, 'OWNER_IDENTITY_PREPLACEMENT_SCOPE_INVALID')
_need(type(policy['schema_version']) is int and policy['schema_version'] == 1, 'OWNER_IDENTITY_PREPLACEMENT_SCOPE_INVALID')
_need(policy['delivery'] == 'pem-files-v1' and policy['environment'] in ('local', 'test', 'production'), 'OWNER_IDENTITY_PREPLACEMENT_SCOPE_INVALID')
_need(set(settings) == {'consumer_owner', 'report', 'certificates'}, 'OWNER_IDENTITY_PREPLACEMENT_SCOPE_INVALID')
_need(settings['consumer_owner'] == consumer and pathlib.PurePosixPath(settings['report']).is_absolute(), 'OWNER_IDENTITY_PREPLACEMENT_SCOPE_INVALID')
_need(isinstance(settings['certificates'], dict) and settings['certificates'], 'OWNER_IDENTITY_PREPLACEMENT_SCOPE_INVALID')
_need(all((isinstance(k, str) and k and isinstance(v, str) and pathlib.PurePosixPath(v).is_absolute() for k, v in settings['certificates'].items())), 'OWNER_IDENTITY_PREPLACEMENT_SCOPE_INVALID')
for name, body in zip(names, raw):
    if name in ('ca.crt', 'client-ca.crt'):
        _need(re.fullmatch(b'(?:-----BEGIN CERTIFICATE-----\\r?\\n[A-Za-z0-9+/=\\r\\n]+-----END CERTIFICATE-----\\s*)+', body), 'OWNER_IDENTITY_PREPLACEMENT_SCOPE_INVALID')
        context = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
        context.load_verify_locations(cadata=body.decode('ascii'))
        _need(1 <= len(context.get_ca_certs()) == body.count(b'-----BEGIN CERTIFICATE-----') <= 8, 'OWNER_IDENTITY_PREPLACEMENT_SCOPE_INVALID')
dest = [root / n for n in names]
exists = [p.exists() or p.is_symlink() for p in dest]
_need(all(exists) or not any(exists), 'OWNER_IDENTITY_PARTIAL_TARGET')
if all(exists):
    s = root.stat()
    _need((s.st_uid, s.st_gid, stat.S_IMODE(s.st_mode)) == (uid, gid, 448), 'OWNER_IDENTITY_PREPLACEMENT_SCOPE_INVALID')
    for p, b in zip(dest, raw):
        s = p.lstat()
        _need(stat.S_ISREG(s.st_mode) and s.st_nlink == 1, 'OWNER_IDENTITY_PREPLACEMENT_SCOPE_INVALID')
        _need((s.st_uid, s.st_gid, stat.S_IMODE(s.st_mode)) == (uid, gid, 384), 'OWNER_IDENTITY_PREPLACEMENT_SCOPE_INVALID')
        _need(p.read_bytes() == b, 'OWNER_IDENTITY_EXISTING_BYTES_CHANGED')
else:
    _need(not list(root.iterdir()), 'OWNER_IDENTITY_TARGET_NOT_EMPTY')
    os.chmod(root, 448)
    os.chown(root, uid, gid)
    for p, b in zip(dest, raw):
        fd = os.open(p, os.O_CREAT | os.O_EXCL | os.O_WRONLY | os.O_NOFOLLOW, 384)
        with os.fdopen(fd, 'wb') as f:
            f.write(b)
            f.flush()
            os.fchmod(f.fileno(), 384)
            os.fchown(f.fileno(), uid, gid)
            os.fsync(f.fileno())
    fd = os.open(root, os.O_RDONLY | os.O_DIRECTORY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)
print(json.dumps({'status': 'OWNER_PRIVATE_IDENTITY_PREPLACED', 'files': len(names), 'uid': uid, 'gid': gid, 'sha256': {n: hashlib.sha256(b).hexdigest() for n, b in zip(names, raw)}}))
"""


def prepare(
    spec: dict[str, Any],
    volume: str,
    key: Path,
    policy: Path,
    settings: Path,
    uid: int,
    gid: int,
    transport: Path | None = None,
    trust: list[Path] | None = None,
) -> dict[str, Any]:
    ids = {v["id"] for v in spec["destinations"]}
    delivery.validate(spec, spec["consumer_owner"], ids)
    require((uid, gid) == (10001, 10001))
    files = [key, policy, settings, *([transport] if transport else []), *(trust or [])]
    require(key.name in {"client.key", "server.key"} and policy.name == "identity.json")
    require(transport is None or transport.name == "transport.json")
    require(all(p.name in {"ca.crt", "client-ca.crt"} for p in trust or []))
    require(3 <= len(files) <= 6 and len({p.name for p in files}) == len(files))
    for path in files:
        source(path, key=path == key)
    policy_value, settings_value = (
        json.loads(policy.read_bytes()),
        json.loads(settings.read_bytes()),
    )
    require(
        set(policy_value)
        == {
            "schema_version",
            "environment",
            "delivery",
            "server_spiffe_id",
            "client_spiffe_id",
        }
        and policy_value["delivery"] == "pem-files-v1"
    )
    require(
        set(settings_value) == {"consumer_owner", "report", "certificates"}
        and settings_value["consumer_owner"] == spec["consumer_owner"]
    )
    for path in trust or []:
        raw = path.read_bytes()
        require(
            re.fullmatch(
                rb"(?:-----BEGIN CERTIFICATE-----\r?\n[A-Za-z0-9+/=\r\n]+-----END CERTIFICATE-----\s*)+",
                raw,
            )
            is not None
        )
        context = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
        context.load_verify_locations(cadata=raw.decode("ascii"))
        require(
            1
            <= len(context.get_ca_certs())
            == raw.count(b"-----BEGIN CERTIFICATE-----")
            <= 8
        )
    selected = [
        v for v in [*spec["destinations"], spec["report"]] if v["volume"] == volume
    ]
    require(bool(selected) and len({v["role"] for v in selected}) == 1)
    role = selected[0]["role"]
    labels = {
        "io.aelev.owner": spec["consumer_owner"],
        "io.aelev.installation": spec["installation_id"],
        "io.aelev.role": role,
    }
    if spec["schema_version"] == 1:
        labels["io.aelev.project"] = spec["project"]
    require(
        delivery.command(spec, "info", "--format", "{{.ID}}").decode().strip()
        == spec["daemon_id"]
    )
    image = json.loads(
        delivery.command(
            spec, "image", "inspect", spec["image"], "--format", "{{json .}}"
        )
    )
    require(
        image.get("Id") == spec["image"]
        and image.get("Os") == "linux"
        and image.get("Config", {})
        .get("Labels", {})
        .get("io.aelev.certificate-delivery")
        == "1"
    )
    names = (
        delivery.command(spec, "volume", "ls", "--format", "{{.Name}}")
        .decode()
        .splitlines()
    )
    if volume not in names:
        arguments = ["volume", "create"]
        for name, value in sorted(labels.items()):
            arguments.extend(("--label", name + "=" + value))
        delivery.command(spec, *arguments, volume)
    observed = json.loads(
        delivery.command(spec, "volume", "inspect", volume, "--format", "{{json .}}")
    )
    require(
        observed.get("Name") == volume
        and observed.get("Driver") == "local"
        and observed.get("Scope") == "local"
        and observed.get("Options") in (None, {})
        and isinstance(observed.get("CreatedAt"), str)
        and observed.get("Labels") == labels
    )
    arguments = [
        "run",
        "--rm",
        "--pull",
        "never",
        "--name",
        spec["project"] + "-identity-preparation-" + uuid.uuid4().hex,
        "--network",
        "none",
        "--read-only",
        "--user",
        "0:0",
        "--cap-drop",
        "ALL",
        "--cap-add",
        "CHOWN",
        "--cap-add",
        "DAC_OVERRIDE",
        "--security-opt",
        "no-new-privileges:true",
        "--pids-limit",
        "64",
        "--memory",
        "128m",
    ]
    for i, path in enumerate(files):
        arguments.extend(
            ("--mount", f"type=bind,source={path},target=/source/{i},readonly")
        )
    arguments.extend(
        (
            "--mount",
            f"type=volume,source={volume},target=/target,volume-nocopy",
            "--entrypoint",
            "python",
            spec["image"],
            "-c",
            PAYLOAD,
            str(uid),
            str(gid),
            json.dumps([p.name for p in files]),
            spec["consumer_owner"],
        )
    )
    return json.loads(delivery.command(spec, *arguments))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--binding", required=True, type=Path)
    parser.add_argument("--volume", required=True)
    parser.add_argument("--key", required=True, type=Path)
    parser.add_argument("--policy", required=True, type=Path)
    parser.add_argument("--settings", required=True, type=Path)
    parser.add_argument("--uid", required=True, type=int)
    parser.add_argument("--gid", required=True, type=int)
    parser.add_argument("--transport", type=Path)
    parser.add_argument("--trust", action="append", type=Path, default=[])
    args = parser.parse_args()
    try:
        source(args.binding)
        result = prepare(
            json.loads(args.binding.read_bytes()),
            args.volume,
            args.key,
            args.policy,
            args.settings,
            args.uid,
            args.gid,
            args.transport,
            args.trust,
        )
        print(json.dumps(result))
    except (OSError, ValueError, KeyError, TypeError, RuntimeError):
        sys.stderr.write("OWNER_IDENTITY_PREPLACEMENT_FAILED\n")
        raise SystemExit(2) from None


if __name__ == "__main__":
    main()
