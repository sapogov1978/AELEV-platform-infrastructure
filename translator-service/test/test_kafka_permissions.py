"""Exact owner rights are exported without contacting Kafka."""

import pytest

from translator_service.contracts import (
    NORMAL_REQUEST_TOPIC_V2,
    PRIORITY_REQUEST_TOPIC_V2,
)
from translator_service.kafka_permissions import REQUESTS, RESULTS, arguments


def test_exact_owner_resources_and_separate_admin() -> None:
    rows = arguments("User:CN=runtime", "User:CN=admin", "normal", "priority")
    assert len(rows) == 17
    for row in rows:
        assert row[0] == "--add"
        assert row[row.index("--resource-pattern-type") + 1] == "literal"
        assert "*" not in " ".join(row)
        if row[row.index("--allow-principal") + 1] == "User:CN=admin":
            assert row[-1] in REQUESTS + RESULTS
            assert "Create" in row and "Read" not in row and "Write" not in row
        else:
            assert "Create" not in row
            if "--topic" in row:
                if "Read" in row:
                    assert row[-1] in REQUESTS
                if "Write" in row:
                    assert row[-1] in RESULTS + (
                        NORMAL_REQUEST_TOPIC_V2,
                        PRIORITY_REQUEST_TOPIC_V2,
                    )
    assert {row[-1] for row in rows if "--group" in row} == {"normal", "priority"}
    assert [row[-1] for row in rows if "IdempotentWrite" in row] == ["--cluster"]


def test_operator_translation_publishes_only_current_request_generation() -> None:
    rows = arguments("User:CN=runtime", "User:CN=admin", "normal", "priority")
    runtime_writes = {
        row[-1]
        for row in rows
        if row[row.index("--allow-principal") + 1] == "User:CN=runtime"
        and "--topic" in row
        and "Write" in row
    }
    assert runtime_writes == set(RESULTS) | {
        NORMAL_REQUEST_TOPIC_V2,
        PRIORITY_REQUEST_TOPIC_V2,
    }


@pytest.mark.parametrize("principal", ["User:*", "User:CN=x\nUser:CN=y"])
def test_unsafe_principal_is_rejected(principal: str) -> None:
    with pytest.raises(ValueError, match="EXACT_PRINCIPAL"):
        arguments(principal, "User:CN=admin", "normal", "priority")


def test_group_must_be_literal_and_repeat_is_deterministic() -> None:
    with pytest.raises(ValueError, match="EXACT_GROUP"):
        arguments("User:CN=r", "User:CN=a", "*", "priority")
    rows = arguments("User:CN=r", "User:CN=a", "same", "same")
    assert rows == arguments("User:CN=r", "User:CN=a", "same", "same")
    assert len([row for row in rows if "--group" in row]) == 1
