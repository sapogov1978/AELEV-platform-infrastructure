"""Pure owner declarations as native kafka-acls.sh argument lists; no execution."""

from __future__ import annotations

import argparse
import json
import re

from .contracts import (
    NORMAL_REQUEST_TOPIC,
    NORMAL_REQUEST_TOPIC_V2,
    PRIORITY_REQUEST_TOPIC,
    PRIORITY_REQUEST_TOPIC_V2,
    RESULT_TOPIC,
    RESULT_TOPIC_V2,
)

REQUESTS = (
    NORMAL_REQUEST_TOPIC,
    NORMAL_REQUEST_TOPIC_V2,
    PRIORITY_REQUEST_TOPIC,
    PRIORITY_REQUEST_TOPIC_V2,
)
RESULTS = (RESULT_TOPIC, RESULT_TOPIC_V2)


def principal(value: str) -> str:
    if (
        not value.startswith("User:")
        or not 6 <= len(value) <= 2048
        or "*" in value
        or any(ord(c) < 32 or ord(c) == 127 for c in value)
    ):
        raise ValueError("TRANSLATOR_KAFKA_EXACT_PRINCIPAL_REQUIRED")
    return value


def grant(
    identity: str, resource: str, name: str, operations: tuple[str, ...]
) -> list[str]:
    result = [
        "--add",
        "--allow-principal",
        principal(identity),
        "--resource-pattern-type",
        "literal",
    ]
    for operation in operations:
        result.extend(("--operation", operation))
    return result + ["--" + resource] + ([name] if name else [])


def arguments(
    identity: str, topic_admin: str, normal_group: str, priority_group: str
) -> list[list[str]]:
    for group in (normal_group, priority_group):
        if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,254}", group):
            raise ValueError("TRANSLATOR_KAFKA_EXACT_GROUP_REQUIRED")
    commands = [
        grant(topic_admin, "topic", topic, ("Create", "Describe", "DescribeConfigs"))
        for topic in REQUESTS + RESULTS
    ]
    commands.extend(
        grant(identity, "topic", topic, ("Read", "Describe")) for topic in REQUESTS
    )
    commands.extend(
        grant(identity, "topic", topic, ("Write", "Describe")) for topic in RESULTS
    )
    commands.extend(
        grant(identity, "topic", topic, ("Write", "Describe"))
        for topic in (NORMAL_REQUEST_TOPIC_V2, PRIORITY_REQUEST_TOPIC_V2)
    )
    commands.extend(
        grant(identity, "group", group, ("Read",))
        for group in sorted({normal_group, priority_group})
    )
    commands.append(grant(identity, "cluster", "", ("IdempotentWrite",)))
    return commands


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--principal", required=True)
    parser.add_argument("--topic-admin-principal", required=True)
    parser.add_argument("--normal-group", required=True)
    parser.add_argument("--priority-group", required=True)
    values = parser.parse_args()
    print(
        json.dumps(
            arguments(
                values.principal,
                values.topic_admin_principal,
                values.normal_group,
                values.priority_group,
            )
        )
    )


if __name__ == "__main__":
    main()
