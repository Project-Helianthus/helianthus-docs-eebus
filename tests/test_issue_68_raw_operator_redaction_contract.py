from __future__ import annotations

import hashlib
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

import sys

sys.path.insert(0, str(ROOT / "scripts"))

import validate_repository_policy as repository_policy  # noqa: E402
from tests.policy_test_support import copy_repository_fixture  # noqa: E402


def copy_repo(tmp_path: Path) -> Path:
    return copy_repository_fixture(ROOT, tmp_path / "repo")


class Issue68RawOperatorRedactionContractTests(unittest.TestCase):
    maxDiff = None

    def test_validator_has_the_complete_issue_68_contract_marker_inventory(self) -> None:
        self.assertEqual(
            repository_policy.issue_68_raw_operator_redaction_errors.__doc__,
            "Enforce the forward-only raw-operator/redacted-public correction.",
        )
        self.assertEqual(
            set(repository_policy.ISSUE68_REQUIRED_MARKERS),
            {
                "single namespace",
                "authorized raw default",
                "shareable redacted tier",
                "boundary authorization",
                "service fields",
                "device fields",
                "entity fields",
                "feature fields",
                "use-case fields",
                "unknown fields",
                "operational identity metadata",
                "reference binding",
                "cross-tier rejection",
                "secret exclusion",
                "reference exception",
                "candidate ref exclusion",
                "public identity redaction",
            },
        )

    def test_forward_contract_requires_the_operator_raw_and_public_redacted_boundary(self) -> None:
        self.assertEqual(
            repository_policy.issue_68_raw_operator_redaction_errors(ROOT),
            [],
        )

    def test_historical_m2_g16_and_protocol_artifacts_are_byte_locked(self) -> None:
        for relative, expected_sha256 in repository_policy.ISSUE68_M2_LOCKED_ARTIFACTS.items():
            self.assertEqual(
                hashlib.sha256((ROOT / relative).read_bytes()).hexdigest(),
                expected_sha256,
                relative.as_posix(),
            )
        self.assertEqual(
            hashlib.sha256(
                (ROOT / repository_policy.ISSUE68_G16_LOCKED_ARTIFACT).read_bytes()
            ).hexdigest(),
            repository_policy.ISSUE68_G16_LOCKED_SHA256,
        )
        self.assertEqual(
            hashlib.sha256(
                (ROOT / repository_policy.ISSUE68_STABLE_PROTOCOL).read_bytes()
            ).hexdigest(),
            repository_policy.ISSUE68_STABLE_PROTOCOL_SHA256,
        )

    def test_validator_rejects_mutation_of_each_historical_lock(self) -> None:
        locked = {
            **repository_policy.ISSUE68_M2_LOCKED_ARTIFACTS,
            repository_policy.ISSUE68_G16_LOCKED_ARTIFACT: repository_policy.ISSUE68_G16_LOCKED_SHA256,
            repository_policy.ISSUE68_STABLE_PROTOCOL: repository_policy.ISSUE68_STABLE_PROTOCOL_SHA256,
        }
        for relative in locked:
            with self.subTest(relative=relative), tempfile.TemporaryDirectory() as tmp:
                repo = copy_repo(Path(tmp))
                path = repo / relative
                path.write_bytes(path.read_bytes() + b"\nissue-68-lock-probe\n")

                errors = repository_policy.issue_68_raw_operator_redaction_errors(repo)

                self.assertTrue(
                    any(relative.as_posix() in error and "byte-identical" in error for error in errors),
                    errors,
                )

    def test_validator_rejects_candidate_ref_in_stable_public_api(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            repo = copy_repo(Path(tmp))
            stable_reference = repo / "api/eebusruntime-v1/reference.md"
            stable_reference.write_text(
                stable_reference.read_text(encoding="utf-8") + "\ncandidate_ref\n",
                encoding="utf-8",
            )

            errors = repository_policy.issue_68_raw_operator_redaction_errors(repo)

            self.assertIn(
                "api/eebusruntime-v1/reference.md: issue-68 candidate_ref leaked into stable public API",
                errors,
            )

    def test_disconnected_marker_only_amendment_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            repo = copy_repo(Path(tmp))
            amendment = repo / repository_policy.ISSUE68_AMENDMENT_REL
            amendment.write_text(
                "\n".join(repository_policy.ISSUE68_REQUIRED_MARKERS.values()) + "\n",
                encoding="utf-8",
            )

            errors = repository_policy.issue_68_raw_operator_redaction_errors(repo)
            self.assertTrue(any("disconnected" in error for error in errors), errors)

    def test_validator_rejects_each_missing_page_boundary_statement(self) -> None:
        relative = "api/_candidate/msp-06-eebus-mcp-v1.md"
        page = " ".join((ROOT / relative).read_text(encoding="utf-8").split())
        mutations = {
            "operator socket": "owner-only operator socket",
            "operator modes": "the socket is mode `0600` in a mode `0700` directory",
            "same-euid proof": "the peer must have the same effective user",
            "no caller selector": "o argument, header or principal selects the boundary",
            "redacted ordinary reads": "`mask_tier=redacted`, `auth_scope=eebus.public.read`",
            "raw owner reads": "`mask_tier=raw`, `auth_scope=eebus.raw.read`",
            "forward amendment binding": "msp-068-raw-operator-redaction-amendment.md",
        }
        for name, statement in mutations.items():
            with self.subTest(name=name), tempfile.TemporaryDirectory() as tmp:
                repo = copy_repo(Path(tmp))
                self.assertIn(statement, page)
                (repo / relative).write_text(page.replace(statement, "removed"), encoding="utf-8")
                errors = repository_policy.issue_68_raw_operator_redaction_errors(repo)
                self.assertTrue(
                    any(relative in error and name in error for error in errors), errors
                )

    def test_validator_rejects_contradiction_and_selector_controlled_tier(self) -> None:
        for phrase in (
            "All runtime reads are redacted.",
            "Header selects `mask_tier`.",
        ):
            with self.subTest(phrase=phrase), tempfile.TemporaryDirectory() as tmp:
                repo = copy_repo(Path(tmp))
                path = repo / repository_policy.ISSUE68_AMENDMENT_REL
                path.write_text(
                    path.read_text(encoding="utf-8") + "\n" + phrase + "\n",
                    encoding="utf-8",
                )
                errors = repository_policy.issue_68_raw_operator_redaction_errors(repo)
                self.assertTrue(any("contradictory boundary language" in error for error in errors), errors)

    def test_validator_rejects_secret_reference_ambiguity(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            repo = copy_repo(Path(tmp))
            path = repo / repository_policy.ISSUE68_AMENDMENT_REL
            path.write_text(
                path.read_text(encoding="utf-8")
                + "\nTokens are forbidden in every tier.\n",
                encoding="utf-8",
            )
            errors = repository_policy.issue_68_raw_operator_redaction_errors(repo)
            self.assertTrue(any("ambiguously forbids evidence references" in error for error in errors), errors)


    def test_validator_rejects_stale_redacted_carveout_and_missing_builder(self) -> None:
        for replacement in (
            "The inventory uses eebusraw.RedactedID.",
            "The local MCP view is separate from this historical public Go inventory.",
        ):
            with self.subTest(replacement=replacement), tempfile.TemporaryDirectory() as tmp:
                repo = copy_repo(Path(tmp))
                path = repo / repository_policy.ISSUE68_RAW_SNAPSHOT_REL
                path.write_text(
                    path.read_text(encoding="utf-8") + "\n" + replacement + "\n",
                    encoding="utf-8",
                )
                errors = repository_policy.issue_68_raw_operator_redaction_errors(repo)
                self.assertTrue(any("stale redacted compatibility carveout" in error for error in errors), errors)

        with tempfile.TemporaryDirectory() as tmp:
            repo = copy_repo(Path(tmp))
            path = repo / repository_policy.ISSUE68_RAW_SNAPSHOT_REL
            path.write_text(
                path.read_text(encoding="utf-8").replace(
                    "`BuildRedactedSnapshotV1`",
                    "`MissingRedactedBuilder`",
                ),
                encoding="utf-8",
            )
            errors = repository_policy.issue_68_raw_operator_redaction_errors(repo)
            self.assertTrue(any("redacted builder" in error for error in errors), errors)

if __name__ == "__main__":
    unittest.main()
