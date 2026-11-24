"""Full runtime coverage, fixture isolation and preservation of existing owners."""

from __future__ import annotations

import json
import os
import tempfile
import unittest
from pathlib import Path
from typing import Any
from unittest import mock

from tools import full_local, full_runtime

ROOT = Path(__file__).resolve().parents[1]


class FullRuntimeTest(unittest.TestCase):
    def test_failed_native_output_is_retained_privately_without_public_disclosure(
        self,
    ) -> None:
        import stat
        import subprocess

        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            reply = subprocess.CompletedProcess(
                ["docker"], 1, "private output", "private failure"
            )
            with (
                mock.patch.object(full_runtime.subprocess, "run", return_value=reply),
                self.assertRaisesRegex(
                    full_local.FullLocalError, "^FULL_RUNTIME_COMMAND_FAILED$"
                ),
            ):
                full_runtime.command(["docker"], root)
            outputs = list((root / "runtime").glob("full-runtime-failure-*"))
            self.assertEqual(len(outputs), 1)
            self.assertEqual(stat.S_IMODE(outputs[0].stat().st_mode), 0o700)
            self.assertEqual((outputs[0] / "stderr").read_text(), "private failure")
            for file in outputs[0].iterdir():
                self.assertEqual(stat.S_IMODE(file.stat().st_mode), 0o600)
            self.assertEqual(
                json.loads((outputs[0] / "result.json").read_text()),
                {"status": "FAILED"},
            )

    def test_timeout_diagnostic_remains_unknown_and_handles_partial_bytes(self) -> None:
        import subprocess

        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            timeout = subprocess.TimeoutExpired(
                ["docker"], 1200, output=b"partial output", stderr=b"partial failure"
            )
            with (
                mock.patch.object(
                    full_runtime.subprocess, "run", side_effect=timeout
                ) as run,
                self.assertRaisesRegex(full_local.FullLocalError, "RESULT_UNKNOWN"),
            ):
                full_runtime.command(["docker"], root)
            run.assert_called_once()
            output = next((root / "runtime").glob("full-runtime-failure-*"))
            self.assertEqual((output / "stdout").read_bytes(), b"partial output")
            self.assertEqual(
                json.loads((output / "result.json").read_text()), {"status": "UNKNOWN"}
            )

    def test_core_initializer_runs_under_the_existing_lifecycle_lock(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            lock = root / "runtime/lifecycle.lock"
            lock.mkdir(parents=True)
            manifest = {
                "environment_files": [],
                "profile": "full-local",
                "release": "1.1.7",
            }
            (root / "full-local.json").write_text(json.dumps(manifest))
            initialize = mock.Mock()
            with (
                mock.patch.dict(os.environ, {}, clear=True),
                mock.patch.object(full_local, "command") as command,
                mock.patch.object(
                    full_local, "validate_contract", return_value=(manifest, [])
                ),
                mock.patch.object(
                    full_local, "adapt_created_env_identities", return_value=[]
                ),
                mock.patch.object(full_local, "prepare_owner_inputs", return_value=[]),
                mock.patch.object(
                    full_local, "prepare_local_runtime_secret_access", return_value=[]
                ),
            ):
                full_local.initialize_profile(
                    root, provider_fixture=False, initialize_core=initialize
                )
            initialize.assert_called_once_with()
            command.assert_not_called()
            self.assertTrue(lock.is_dir())

    def _startup_model(self) -> tuple[dict, dict]:
        manifest = json.loads((ROOT / "full-local.json").read_text())
        required = set(manifest["root_compose"]["required_services"])
        services: dict[str, Any] = {name: {} for name in required}
        tasks = [
            "platform-ui-configuration-init",
            "grafana-oidc-provision",
            "blackbox-exporter-operator-provision",
            "prometheus-operator-provision",
            "translator-api-provision",
            "owner-configuration-init",
        ]
        services.update({name: {} for name in tasks})
        services["site-replication-applier"] = {
            "depends_on": {"minio-site-a-1": {"condition": "service_healthy"}}
        }
        model = {"name": "owned", "services": services}
        return manifest, model

    def test_complete_start_covers_all_real_manifest_roles_without_replacement(
        self,
    ) -> None:
        manifest, model = self._startup_model()
        required = set(manifest["root_compose"]["required_services"])
        commands: list[list[str]] = []

        def execute(arguments: list[str], root: Path) -> str:
            commands.append(arguments)
            return json.dumps(model) if "config" in arguments else ""

        with (
            mock.patch.object(full_runtime, "command", side_effect=execute),
            mock.patch.object(full_runtime, "guard_existing"),
            mock.patch.object(full_runtime, "wait_ready"),
        ):
            result = full_runtime.up(ROOT, manifest)
        starts = [args for args in commands if "up" in args]
        self.assertEqual(
            set(starts[-1][starts[-1].index("--no-recreate") + 1 :]),
            required,
        )
        self.assertTrue(all("--no-recreate" in args for args in starts))
        self.assertFalse(
            any(
                word in args
                for args in commands
                for word in ["stop", "rm", "down", "RESUME", "RESET"]
            )
        )
        self.assertEqual(result["status"], "RUNTIME_HEALTHY")
        self.assertFalse(result["provider_admission_proven"])

    def test_plan_covers_the_actual_manifest_without_docker_or_files(self) -> None:
        expected = json.loads((ROOT / "full-local.json").read_text())
        with mock.patch.object(full_runtime, "command") as command:
            actual = full_runtime.plan(ROOT)
        self.assertEqual(
            actual["services"], expected["root_compose"]["required_services"]
        )
        self.assertEqual(actual["owners"], expected["owners"])
        self.assertEqual(len(actual["services"]), 53)
        self.assertFalse(actual["provider_fixture_selected"])
        self.assertFalse(actual["inference_requested"])
        command.assert_not_called()

    def test_regular_initializer_removes_inherited_fixture_selection(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            manifest = {
                "environment_files": [],
                "profile": "full-local",
                "release": "1.1.7",
            }
            (root / "full-local.json").write_text(json.dumps(manifest))
            with (
                mock.patch.dict(
                    os.environ,
                    {full_runtime.FIXTURE_VARIABLE: "health-only-no-inference-v1"},
                ),
                mock.patch.object(full_local, "command") as command,
                mock.patch.object(
                    full_local, "validate_contract", return_value=(manifest, [])
                ),
                mock.patch.object(
                    full_local, "adapt_created_env_identities", return_value=[]
                ),
                mock.patch.object(full_local, "prepare_owner_inputs", return_value=[]),
                mock.patch.object(
                    full_local, "prepare_local_runtime_secret_access", return_value=[]
                ),
            ):
                full_local.initialize_profile(root, provider_fixture=False)
            self.assertNotIn(
                full_runtime.FIXTURE_VARIABLE, command.call_args.kwargs["environment"]
            )

    def test_clean_room_default_still_selects_its_explicit_health_fixture(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            manifest = {
                "environment_files": [],
                "profile": "full-local",
                "release": "1.1.7",
            }
            (root / "full-local.json").write_text(json.dumps(manifest))
            with (
                mock.patch.object(full_local, "command") as command,
                mock.patch.object(
                    full_local, "validate_contract", return_value=(manifest, [])
                ),
                mock.patch.object(
                    full_local, "adapt_created_env_identities", return_value=[]
                ),
                mock.patch.object(full_local, "prepare_owner_inputs", return_value=[]),
                mock.patch.object(
                    full_local, "prepare_local_runtime_secret_access", return_value=[]
                ),
            ):
                full_local.initialize_profile(root)
            self.assertEqual(
                command.call_args.kwargs["environment"][full_runtime.FIXTURE_VARIABLE],
                "health-only-no-inference-v1",
            )

    def test_full_start_rejects_ambient_fixture_before_any_effect(self) -> None:
        with (
            mock.patch.dict(os.environ, {full_runtime.FIXTURE_VARIABLE: ""}),
            mock.patch.object(full_runtime, "contract") as contract,
            mock.patch.object(full_local, "initialize_profile") as initialize,
            self.assertRaisesRegex(
                full_local.FullLocalError, "FIXTURE_ENVIRONMENT_REFUSED"
            ),
        ):
            full_runtime.execute_full(
                "up", ROOT, no_build=True, verify_scope=mock.Mock()
            )
        contract.assert_not_called()
        initialize.assert_not_called()

    def test_build_is_nonfixture_and_never_starts_runtime(self) -> None:
        with (
            mock.patch.dict(os.environ, {}, clear=True),
            mock.patch.object(
                full_runtime,
                "contract",
                return_value={
                    "root_compose": {
                        "required_services": [],
                        "profiles": [],
                        "file": "compose.yml",
                    }
                },
            ),
            mock.patch.object(full_local, "build_profile") as build,
            mock.patch.object(full_runtime, "command") as command,
        ):
            full_runtime.execute_full(
                "build", ROOT, no_build=False, verify_scope=mock.Mock()
            )
        build.assert_called_once_with(
            ROOT, provider_fixture=False, initialize_core=None
        )
        command.assert_not_called()

    def _existing(self) -> tuple[dict[str, Any], dict[str, Any]]:
        row: dict[str, object] = {
            "Image": "sha256:original",
            "Config": {
                "Labels": {
                    "com.docker.compose.service": "owner-api",
                    "com.docker.compose.config-hash": "original",
                }
            },
            "State": {"Running": True},
        }
        model: dict[str, object] = {
            "name": "owned",
            "services": {"owner-api": {"image": "owner@sha256:pinned"}},
        }
        return row, model

    def test_config_change_requires_handoff_before_any_start(self) -> None:
        row, model = self._existing()
        with (
            mock.patch.object(full_runtime, "containers", return_value=[row]),
            mock.patch.object(
                full_runtime, "command", return_value="owner-api changed\n"
            ) as command,
            self.assertRaisesRegex(full_local.FullLocalError, "OWNER_HANDOFF_REQUIRED"),
        ):
            full_runtime.guard_existing(
                ROOT, ["docker", "compose"], model, {"owner-api"}
            )
        self.assertEqual(len(command.call_args_list), 1)

    def test_native_image_change_requires_handoff_even_when_tag_is_unchanged(
        self,
    ) -> None:
        row, model = self._existing()
        with (
            mock.patch.object(full_runtime, "containers", return_value=[row]),
            mock.patch.object(
                full_runtime,
                "command",
                side_effect=["owner-api original\n", "sha256:changed\n"],
            ),
            self.assertRaisesRegex(full_local.FullLocalError, "IMAGE_HANDOFF_REQUIRED"),
        ):
            full_runtime.guard_existing(
                ROOT, ["docker", "compose"], model, {"owner-api"}
            )

    def test_replica_count_is_not_silently_reduced(self) -> None:
        row, model = self._existing()
        with (
            mock.patch.object(full_runtime, "containers", return_value=[row, row]),
            mock.patch.object(
                full_runtime,
                "command",
                side_effect=["owner-api original\n", "sha256:original\n"],
            ),
            self.assertRaisesRegex(
                full_local.FullLocalError, "REPLICA_HANDOFF_REQUIRED"
            ),
        ):
            full_runtime.guard_existing(
                ROOT, ["docker", "compose"], model, {"owner-api"}
            )

    def test_unchanged_incarnation_is_accepted_without_any_mutating_command(
        self,
    ) -> None:
        row, model = self._existing()
        with (
            mock.patch.object(full_runtime, "containers", return_value=[row]),
            mock.patch.object(
                full_runtime,
                "command",
                side_effect=["owner-api original\n", "sha256:original\n"],
            ) as command,
        ):
            full_runtime.guard_existing(
                ROOT, ["docker", "compose"], model, {"owner-api"}
            )
        self.assertFalse(
            any(
                "up" in call.args[0] or "stop" in call.args[0]
                for call in command.call_args_list
            )
        )

    def test_no_health_restart_no_is_not_mistaken_for_a_completed_job(self) -> None:
        model = {
            "name": "owned",
            "services": {
                "owner-api": {"restart": "no"},
                "migrator": {},
                "consumer": {
                    "depends_on": {
                        "migrator": {"condition": "service_completed_successfully"}
                    }
                },
            },
        }
        with mock.patch.object(
            full_runtime,
            "states",
            return_value={
                "owner-api": [{"Running": True, "Status": "running"}],
                "migrator": [{"Running": False, "Status": "exited", "ExitCode": 0}],
            },
        ):
            self.assertEqual(
                full_runtime.pending_services(model, {"owner-api", "migrator"}, ROOT),
                [],
            )

    def test_start_cannot_recreate_existing_containers(self) -> None:
        with mock.patch.object(full_runtime, "command") as command:
            full_runtime.start(["docker", "compose"], ["owner-api"], ROOT)
        self.assertIn("--no-recreate", command.call_args.args[0])
        self.assertIn("--pull", command.call_args.args[0])

    def test_unknown_command_result_is_reported_without_retry(self) -> None:
        import subprocess

        with (
            mock.patch.object(full_runtime, "record_command_failure"),
            mock.patch.object(
                full_runtime.subprocess,
                "run",
                side_effect=subprocess.TimeoutExpired(["docker"], 1200),
            ) as run,
            self.assertRaisesRegex(full_local.FullLocalError, "COMMAND_RESULT_UNKNOWN"),
        ):
            full_runtime.command(["docker", "compose", "up"], ROOT)
        run.assert_called_once()


if __name__ == "__main__":
    unittest.main()
