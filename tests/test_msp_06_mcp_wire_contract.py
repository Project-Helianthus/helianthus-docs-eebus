"""The eeBUS driver methods page names every driver member and no removed tool."""

from __future__ import annotations

import base64
import json
import re
import unittest
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]
CONTRACT_REL = "api/_candidate/msp-06-eebus-mcp-v1.md"
CONTRACT = ROOT / CONTRACT_REL
LANDING = ROOT / "api/README.md"

ATTRIBUTES = ("remotes", "sources", "pairing_status")
ADMIN_READS = ("status", "partners", "spine")
PAIRING = (
    "open_pairing_window",
    "close_pairing_window",
    "select",
    "connect",
    "connect_with_pin",
    "confirm",
    "cancel",
    "retry_trusted",
    "untrust",
)
RUNTIME_READS = (
    "runtime_status_get",
    "services_list",
    "services_get",
    "sessions_list",
    "sessions_get",
    "topology_get",
    "pairing_status_get",
    "snapshot_capture",
    "snapshot_drop",
)
RAW_FEATURE = (
    "features_get",
    "features_data_get",
    "features_data_set",
    "mutations_get",
    "mutations_rollback",
)
GROUPS = {
    "read attribute": ATTRIBUTES,
    "administration read": ADMIN_READS,
    "pairing": PAIRING,
    "runtime read": RUNTIME_READS,
    "raw feature": RAW_FEATURE,
}

# Dated evidence records and the copies of docs-ebus platform pages keep the
# wording they were published with.
EXCLUDED_PAGES = ("evidence/EV-", "docs/platform/")
REMOVED_TOOL = re.compile(
    r"eebus\.v1\.(?:\*|runtime|services|sessions|topology|snapshot|pairing|features|mutations)"
    r"|eebus_v1_\*"
    r"|eebus_v1_(?:runtime|services|sessions|topology|snapshot|pairing|features|mutations)"
)


def read_markdown(path: Path) -> tuple[dict[str, str], str]:
    _, front_matter, body = path.read_text(encoding="utf-8").split("---", 2)
    return yaml.safe_load(front_matter), body


def section(body: str, heading: str) -> str:
    matches = list(re.finditer(rf"(?m)^{re.escape(heading)}$", body))
    if len(matches) != 1:
        raise AssertionError(f"{heading} must appear exactly once, got {len(matches)}")
    rest = body[matches[0].end() :]
    level = len(heading) - len(heading.lstrip("#"))
    end = re.search(rf"(?m)^#{{1,{level}}} ", rest)
    return rest[: end.start()] if end else rest


def table(text: str) -> list[list[str]]:
    """Return the body rows of the first Markdown table in text."""
    rows: list[list[str]] = []
    for line in text.splitlines():
        if line.startswith("|"):
            rows.append([cell.strip() for cell in line.strip("|").split("|")])
        elif rows:
            break
    return rows[2:]


def code(cell: str) -> str:
    return cell.strip("`")


class EEBusDriverMethodsPageTests(unittest.TestCase):
    def setUp(self) -> None:
        self.metadata, self.body = read_markdown(CONTRACT)
        self.text = " ".join(self.body.split())

    def test_page_stays_an_unpublished_candidate(self) -> None:
        self.assertEqual(self.metadata["publication_status"], "candidate")
        self.assertEqual(self.metadata["candidate_output_path"], CONTRACT_REL)
        for channel in (
            "stable_navigation",
            "search",
            "sitemap",
            "versioned_bundle",
            "release_bundle",
        ):
            with self.subTest(channel=channel):
                self.assertEqual(self.metadata[channel], "false")
        self.assertIn("msp-06-eebus-mcp-v1.md", LANDING.read_text(encoding="utf-8"))

    def test_inventory_lists_each_driver_member_once_with_its_kind(self) -> None:
        rows = table(section(self.body, "## Member Inventory"))
        names = [code(row[0]) for row in rows]
        self.assertEqual(len(names), len(set(names)))
        self.assertEqual(len(names), 29)
        for group, members in GROUPS.items():
            with self.subTest(group=group):
                self.assertEqual(
                    {code(row[0]) for row in rows if row[3] == group}, set(members)
                )
        for row in rows:
            with self.subTest(member=row[0]):
                expected = "attribute" if code(row[0]) in ATTRIBUTES else "method"
                self.assertEqual(row[1], expected)

    def test_each_group_states_arguments_and_results_per_member(self) -> None:
        for heading, members in (
            ("## Read Attributes", ATTRIBUTES),
            ("## Pairing Methods", PAIRING),
            ("## Runtime Reads", RUNTIME_READS),
            ("## Raw Feature Methods", RAW_FEATURE),
        ):
            with self.subTest(heading=heading):
                rows = table(section(self.body, heading))
                self.assertEqual([code(row[0]) for row in rows], list(members))
                for row in rows:
                    self.assertTrue(all(row), row)
        for method in ADMIN_READS:
            with self.subTest(method=method):
                self.assertIn("Errors:", section(self.body, f"### `{method}`"))

    def test_both_call_forms_name_the_generic_driver_call(self) -> None:
        calling = section(self.body, "## Calling A Method")
        example = json.loads(re.search(r"```json\n(.*?)```", calling, re.S).group(1))
        self.assertEqual(set(example), {"key", "input"})
        self.assertEqual(set(example["key"]), {"namespace", "instance", "node", "local"})
        self.assertEqual(example["key"]["namespace"], "eebusreg")
        self.assertEqual(
            json.loads(base64.b64decode(example["input"], validate=True)),
            {"view": "trusted"},
        )
        self.assertIn("`driver_method_call`", section(self.body, "### MCP"))
        graphql = section(self.body, "### GraphQL")
        self.assertIn("eebusreg_call(", graphql)
        self.assertIn(example["input"], graphql)
        attributes = section(self.body, "### Read Attributes")
        self.assertIn("`driver_member_get`", attributes)
        self.assertIn("`eebusreg_read`", attributes)

    def test_caller_boundary_separates_owner_and_ordinary_results(self) -> None:
        rows = {row[0]: row[1:] for row in table(section(self.body, "## Caller Boundary"))}
        self.assertEqual(
            rows["The five raw feature methods"], ["`permission_denied`", "served"]
        )
        ordinary, owner = rows["The nine runtime reads"]
        self.assertIn("`mask_tier=redacted`", ordinary)
        self.assertIn("`auth_scope=eebus.public.read`", ordinary)
        self.assertIn("`mask_tier=raw`", owner)
        self.assertIn("`auth_scope=eebus.raw.read`", owner)
        self.assertIn("this page treats a call through them as ordinary", self.text)

    def test_runtime_read_errors_are_exact(self) -> None:
        errors = section(self.body, "## Runtime Reads").split("### Errors")[1]
        self.assertEqual(
            {code(row[0]): tuple(code(cell) for cell in row[1:]) for row in table(errors)},
            {
                "invalid_argument": ("invalid argument", "false", "mcp"),
                "not_found": ("not found", "false", "mcp"),
                "permission_denied": ("permission denied", "false", "policy"),
                "backend_unavailable": ("eeBUS runtime unavailable", "true", "eebusruntime"),
                "timeout": ("eeBUS runtime request timed out", "true", "eebusruntime"),
                "snapshot_gone": ("snapshot no longer available", "false", "snapshot-store"),
                "quota_exceeded": ("snapshot quota exceeded", "true", "snapshot-store"),
                "contract_violation": ("eeBUS MCP contract violation", "false", "mcp"),
            },
        )

    def test_administration_error_codes_are_listed(self) -> None:
        listed = set(
            re.findall(r"`([a-z_]+)`", section(self.body, "## Administration Error Codes"))
        )
        self.assertLessEqual(
            {
                "admin_boundary_unavailable",
                "invalid_request",
                "state_conflict",
                "snapshot_expired",
                "idempotency_conflict",
                "observation_stale",
                "identity_mismatch",
                "pairing_closed",
                "trust_denied",
                "backoff_active",
                "terminal_quarantine",
                "persistence_failure",
                "pin_rejected",
                "unknown_state",
                "spine_topology_unavailable",
            },
            listed,
        )

    def test_no_page_presents_a_removed_gateway_tool(self) -> None:
        for path in sorted(ROOT.rglob("*.md")):
            relative = path.relative_to(ROOT).as_posix()
            # Hidden files and directories are local scratch, not repository pages.
            hidden = any(part.startswith(".") for part in path.relative_to(ROOT).parts)
            if hidden or relative.startswith(EXCLUDED_PAGES):
                continue
            with self.subTest(page=relative):
                self.assertIsNone(REMOVED_TOOL.search(path.read_text(encoding="utf-8")))
        self.assertFalse((ROOT / "api/_candidate/msp-06").exists())


if __name__ == "__main__":
    unittest.main()
