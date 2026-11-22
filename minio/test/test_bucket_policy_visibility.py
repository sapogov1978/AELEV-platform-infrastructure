"""Offline real-shell coverage with only tools observed in the pinned image."""

from __future__ import annotations

import base64
import hashlib
import json
import shutil
import stat
import subprocess
import sys
from typing import Any, cast
import unittest

import test_bucket_file_secrets as credentials

# Sanitized actual pinned mc capture: request/host IDs only were replaced.
FATAL = b'{"status":"error","error":{"message":"Unable to make user/group policy association","cause":{"message":"The canned policy does not exist. (Specified canned policy does not exist)","error":{"Code":"XMinioAdminNoSuchPolicy","Message":"The canned policy does not exist. (Specified canned policy does not exist)","BucketName":"","Key":"","RequestID":"SANITIZED_RequestID","HostID":"SANITIZED_HostID","Region":""}},"type":"fatal"}}\n'
SCRIPT_OVERRIDE: str | None = None


def response(code: int, stdout: bytes = b"", stderr: bytes = b"") -> dict[str, Any]:
    return {
        "code": code,
        "stdout": base64.b64encode(stdout).decode(),
        "stderr": base64.b64encode(stderr).decode(),
    }


def operation(row: credentials.McCall) -> list[str]:
    args = row["argv"]
    return args[2:] if args[:2] == ["--json", "--no-color"] else args


class VisibilityTests(unittest.TestCase):
    def case(
        self, files: bool, replies: list[dict[str, Any]], *, foreign: str | None = None
    ) -> tuple[subprocess.CompletedProcess[str], credentials.FileCredentialTests]:
        fixture = credentials.FileCredentialTests()
        fixture.setUp()
        self.addCleanup(fixture.doCleanups)
        # The exact cached image has these utilities. No host jq/python/awk/
        # sed/grep/JSON parser can accidentally make the production shell pass.
        for name in ("cat", "cp", "mkdir", "chmod", "wc", "tr"):
            executable = shutil.which(name)
            self.assertIsNotNone(executable)
            (fixture.bin / name).symlink_to(cast(str, executable))
        reply_file = fixture.file("responses.json", json.dumps(replies).encode())
        sleep_log = fixture.directory / "sleeps.jsonl"
        sleep = fixture.bin / "sleep"
        sleep.write_text(
            "#!" + sys.executable + "\n"
            "import json, os, sys\n"
            "with open(os.environ['FIXTURE_SLEEP_LOG'],'a') as f: f.write(json.dumps(sys.argv[1:])+'\\n')\n"
        )
        sleep.chmod(0o700)
        mc = fixture.bin / "mc"
        mc.write_text(
            "#!" + sys.executable + "\n"
            "import base64,json,os,sys\n"
            "a=sys.argv[1:]; op=a[2:] if a[:2]==['--json','--no-color'] else a\n"
            "old=[]\n"
            "try:\n"
            " with open(os.environ['FIXTURE_LOG']) as f: old=[json.loads(x) for x in f]\n"
            "except FileNotFoundError: pass\n"
            "attach=op[:3]==['admin','policy','attach']\n"
            "index=sum((r['argv'][2:] if r['argv'][:2]==['--json','--no-color'] else r['argv'])[:3]==['admin','policy','attach'] for r in old)\n"
            "p=sys.stdin.read() if (op[:2]==['alias','set'] or op[:3]==['admin','user','add']) and len(op)==4 else ''\n"
            "env={k:v for k,v in os.environ.items() if 'PASSWORD_NEVER_PUBLIC' in v}\n"
            "with open(os.environ['FIXTURE_LOG'],'a') as f: f.write(json.dumps({'argv':a,'stdin':p,'leaked_env':env})+'\\n')\n"
            "if attach:\n"
            " with open(os.environ['FIXTURE_REPLY_FILE']) as f: replies=json.load(f)\n"
            " r=replies[min(index,len(replies)-1)]\n"
            " sys.stdout.buffer.write(base64.b64decode(r['stdout'])); sys.stdout.flush()\n"
            " sys.stderr.buffer.write(base64.b64decode(r['stderr'])); sys.stderr.flush()\n"
            " sys.exit(r['code'])\n"
        )
        mc.chmod(0o700)
        if foreign is not None:
            directory = fixture.directory / "mc"
            directory.mkdir()
            target = fixture.directory / "foreign"
            target.mkdir()
            fixture.file("foreign/keep", b"must remain unchanged")
            if foreign == "symlink":
                (directory / "policy-attach-retry").symlink_to(target)
            else:
                (directory / "policy-attach-retry").mkdir()
        result = fixture.run_script(
            files=files,
            script_text=SCRIPT_OVERRIDE,
            changes={
                "PATH": str(fixture.bin),
                "FIXTURE_REPLY_FILE": str(reply_file),
                "FIXTURE_SLEEP_LOG": str(sleep_log),
            },
        )
        return result, fixture

    def assert_counts(
        self, fixture: credentials.FileCredentialTests, attaches: int
    ) -> None:
        operations = [operation(row) for row in fixture.calls()]
        self.assertEqual(sum(op[:2] == ["alias", "set"] for op in operations), 1)
        self.assertEqual(sum(op[:1] == ["mb"] for op in operations), 1)
        self.assertEqual(sum(op[:2] == ["version", "enable"] for op in operations), 1)
        self.assertEqual(
            sum(op[:3] == ["admin", "user", "add"] for op in operations), 1
        )
        self.assertEqual(
            sum(op[:3] == ["admin", "policy", "create"] for op in operations), 1
        )
        self.assertEqual(
            sum(op[:3] == ["admin", "policy", "attach"] for op in operations), attaches
        )
        for row in fixture.calls():
            if operation(row)[:3] == ["admin", "policy", "attach"]:
                self.assertEqual(row["argv"][:2], ["--json", "--no-color"])
                self.assertEqual(
                    operation(row)[3:],
                    ["infrastructure", "fixture-policy", "--user", credentials.ACCESS],
                )
                self.assertFalse(row["leaked_env"])

    def test_actual_compact_and_pretty_visibility_retry_both_branches(self) -> None:
        self.assertEqual(
            hashlib.sha256(FATAL).hexdigest(),
            "18460e66c881d4e246bebe7fdd9f90d4fd0677195a8d25d8053789ffe64004f1",
        )
        pretty = json.dumps(json.loads(FATAL), indent=2).encode() + b"\n"
        for files in (False, True):
            for body in (FATAL, pretty):
                with self.subTest(files=files, pretty=body == pretty):
                    result, fixture = self.case(files, [response(1, body), response(0)])
                    self.assertEqual(result.returncode, 0, result.stderr)
                    self.assert_counts(fixture, 2)

    def test_mc_success_including_already_applied_never_retries(self) -> None:
        for files in (False, True):
            result, fixture = self.case(files, [response(0, b'{"status":"success"}\n')])
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assert_counts(fixture, 1)
            self.assertFalse((fixture.directory / "sleeps.jsonl").exists())

    def test_exhaustion_has_five_attaches_and_no_creation_replay(self) -> None:
        for files in (False, True):
            result, fixture = self.case(files, [response(1, FATAL)])
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("MINIO_PROVISION_POLICY_VISIBILITY_EXHAUSTED", result.stderr)
            self.assert_counts(fixture, 5)
            sleeps = [
                json.loads(line)
                for line in (fixture.directory / "sleeps.jsonl")
                .read_text()
                .splitlines()
            ]
            self.assertEqual(sleeps, [["1"], ["2"], ["4"], ["8"]])

    def test_auth_unknown_user_transport_and_timeout_fail_once(self) -> None:
        replies = [
            response(1, FATAL.replace(b"XMinioAdminNoSuchPolicy", code))
            for code in (b"AccessDenied", b"XMinioAdminNoSuchUser", b"Unknown")
        ]
        replies += [response(code, FATAL) for code in (2, 124, 137)]
        replies += [
            response(1, b'{"status":"error","error":{"message":"transport failed"}}')
        ]
        for files in (False, True):
            for reply in replies:
                result, fixture = self.case(files, [reply])
                self.assertNotEqual(result.returncode, 0)
                self.assert_counts(fixture, 1)
                self.assertFalse((fixture.directory / "sleeps.jsonl").exists())

    def test_malformed_ambiguous_control_and_oversize_documents_fail_once(self) -> None:
        invalid = [
            FATAL[:-5],
            FATAL + FATAL,
            FATAL.replace(b'"status":"error"', b'"status":"error","status":"error"', 1),
            FATAL.replace(
                b'"Code":"XMinioAdminNoSuchPolicy"', b'"Code":"AccessDenied"'
            ),
            FATAL.replace(b'"SANITIZED_RequestID"', b'"bad\\q"'),
            FATAL.replace(b'"SANITIZED_RequestID"', b'"bad\\u12"'),
            FATAL.replace(b'"SANITIZED_RequestID"', b'"bad\\uZZZZ"'),
            FATAL.replace(b'"SANITIZED_RequestID"', b'"bad\x00id"'),
            FATAL.replace(b'"SANITIZED_RequestID"', b'"bad\nid"'),
            FATAL.replace(b'"SANITIZED_RequestID"', b'"bad\xffid"'),
            FATAL.replace(b'"fatal"', b'"error"'),
            FATAL.replace(b'"BucketName":""', b'"BucketName":"unexpected"'),
            b' "XMinioAdminNoSuchPolicy" ',
            b" " * 4097 + FATAL,
        ]
        decoy = json.loads(FATAL)
        decoy["error"]["cause"]["error"]["Code"] = "AccessDenied"
        decoy["error"]["cause"]["error"][
            "RequestID"
        ] = '"Code":"XMinioAdminNoSuchPolicy"'
        invalid.append(json.dumps(decoy).encode())
        invalid.append(
            FATAL.replace(b"The canned policy does not exist.", b"Different cause.", 1)
        )
        for files in (False, True):
            for body in invalid:
                result, fixture = self.case(files, [response(1, body)])
                self.assertNotEqual(result.returncode, 0)
                self.assert_counts(fixture, 1)

    def test_metadata_escaped_strings_and_token_whitespace_are_preserved(self) -> None:
        body = json.loads(FATAL)
        body["error"]["cause"]["error"]["RequestID"] = 'has space "quote" \\ slash Ω'
        body["error"]["cause"]["error"]["Region"] = "region with space"
        encoded = json.dumps(body, indent="\t").replace("\n", "\r\n").encode()
        for files in (False, True):
            result, fixture = self.case(files, [response(1, encoded), response(0)])
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assert_counts(fixture, 2)

    def test_stderr_mixed_output_is_private_and_never_printed(self) -> None:
        marker = b"RAW_FIXTURE_PASSWORD_NEVER_PUBLIC"
        for files in (False, True):
            for stderr in (marker, b"\x00", b" " * 4097):
                result, fixture = self.case(files, [response(1, FATAL, stderr)])
                self.assertNotEqual(result.returncode, 0)
                self.assertNotIn("PASSWORD_NEVER_PUBLIC", result.stdout + result.stderr)
                self.assert_counts(fixture, 1)
                directory = fixture.directory / "mc/policy-attach-retry"
                self.assertEqual(stat.S_IMODE(directory.stat().st_mode), 0o700)
                self.assertTrue(
                    all(
                        stat.S_IMODE(path.stat().st_mode) == 0o600
                        for path in directory.iterdir()
                    )
                )

    def test_foreign_or_symlink_diagnostic_directory_is_preserved(self) -> None:
        for files in (False, True):
            for foreign in ("directory", "symlink"):
                result, fixture = self.case(files, [response(0)], foreign=foreign)
                self.assertNotEqual(result.returncode, 0)
                self.assert_counts(fixture, 0)
                self.assertEqual(
                    (fixture.directory / "foreign/keep").read_bytes(),
                    b"must remain unchanged",
                )


if __name__ == "__main__":
    unittest.main()
