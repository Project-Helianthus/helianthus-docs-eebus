"""Exercise the data-driven page rules with independent policy and page fixtures."""

import json
from pathlib import Path
import shutil
import tempfile
import unittest
from unittest.mock import patch

from tests.policy_test_support import (
    REPO,
    check_repository_result,
    copy_contract_page_fixture,
    materialize_policy_fixture,
)

from contract_page_policy import contract_page_errors
import validate_repository_policy as repository_policy


POLICY = Path("scripts/contract_page_policy.json")
PUBLICATION = Path("api/_candidate/eebus-output-publication-v1.md")
REMOTE = Path("api/_candidate/eebus-remote-sources-v1.md")
SYNTHETIC_PAGE = "api/_candidate/synthetic.md"


class ContractPageCorpusTests(unittest.TestCase):
    def setUp(self) -> None:
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)

    def test_current_pages_pass(self) -> None:
        copy_contract_page_fixture(self.root)
        self.assertEqual(contract_page_errors(self.root), [])

    def test_missing_pages_keep_their_own_diagnostics(self) -> None:
        (self.root / POLICY.parent).mkdir()
        shutil.copy2(REPO / POLICY, self.root / POLICY)
        self.assertCountEqual(contract_page_errors(self.root), [
            "api/_candidate/portal-participation-contract-v1.md: issue-178 page is missing",
            "architecture/_candidate/msp-085-live-r2-vr940-source-inventory.md: issue-178 page is missing",
            "api/_candidate/eebus-output-binding-contract-v1.md: issue-179 page is missing",
            f"{PUBLICATION}: issue-186 page is missing",
            f"{REMOTE}: remote-sources page is missing",
        ])

    def test_example_label_and_wrapping_can_change(self) -> None:
        copy_contract_page_fixture(self.root)
        page = self.root / PUBLICATION
        text = page.read_text(encoding="utf-8")
        edited = text.replace("Example: a one-phase car", "Case: a one-phase\ncar", 1)
        self.assertNotEqual(edited, text)
        page.write_text(edited, encoding="utf-8")
        self.assertEqual(contract_page_errors(self.root), [])

    def test_example_with_wrong_current_is_rejected(self) -> None:
        copy_contract_page_fixture(self.root)
        page = self.root / PUBLICATION
        text = page.read_text(encoding="utf-8")
        edited = text.replace("rounded down to 13 A", "rounded down to 14 A", 1)
        self.assertNotEqual(edited, text)
        page.write_text(edited, encoding="utf-8")
        errors = contract_page_errors(self.root)
        self.assertEqual(len(errors), 1, errors)
        self.assertTrue(errors[0].startswith(f"{PUBLICATION}: missing issue-186 marker: "))
        self.assertIn("rounded down to 13 A", errors[0])

    def test_omitting_remote_phase_link_syntax_is_rejected(self) -> None:
        copy_contract_page_fixture(self.root)
        page = self.root / REMOTE
        original = page.read_text(encoding="utf-8")
        edited = original.replace("`ski/entity-address/phase:resource`", "a phase link")
        self.assertNotEqual(original, edited)
        page.write_text(edited, encoding="utf-8")
        self.assertEqual(contract_page_errors(self.root), [
            f"{REMOTE}: missing remote-sources marker: `ski/entity-address/phase:resource`",
        ])

    def test_repository_checks_both_vector_families_even_with_invalid_page_data(self) -> None:
        repository = materialize_policy_fixture(self.root / "repository")
        (repository / POLICY).write_text("{}", encoding="utf-8")
        vector = ("synthetic", lambda _record: "rejected", {}, "admitted")
        with (
            patch.object(repository_policy, "ISSUE179_VECTORS", (vector,)),
            patch.object(repository_policy, "ISSUE186_VECTORS", (vector,)),
        ):
            result = check_repository_result(repository)
        self.assertEqual(result.returncode, 1)
        self.assertEqual(set(result.stderr.splitlines()), {
            f"{POLICY}: invalid contract page policy data: expected version and pages",
            "api/_candidate/eebus-output-binding-contract-v1.md: issue-179 vector synthetic returned rejected",
            f"{PUBLICATION}: issue-186 vector synthetic returned rejected",
        })


class ContractPageDataTests(unittest.TestCase):
    def setUp(self) -> None:
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.path = self.root / POLICY
        self.path.parent.mkdir()
        self.document = {
            "version": 1,
            "pages": {
                SYNTHETIC_PAGE: {
                    "label": "synthetic",
                    "required": [{"marker": "Keep the original.", "reason": "Preserve the value."}],
                    "stale": [{"marker": "Invent an original.", "reason": "Forbid substitutes."}],
                },
            },
        }

    def assert_data_error(self, reason: str) -> None:
        self.assertEqual(contract_page_errors(self.root), [
            f"{POLICY}: invalid contract page policy data: {reason}",
        ])

    def test_missing_policy_data_is_reported(self) -> None:
        self.assert_data_error("No such file or directory")

    def test_duplicate_keys_are_rejected(self) -> None:
        self.path.write_text('{"version": 1, "version": 1}', encoding="utf-8")
        self.assert_data_error("duplicate JSON key: version")

    def test_unsupported_version_is_rejected(self) -> None:
        self.document["version"] = True
        self.path.write_text(json.dumps(self.document), encoding="utf-8")
        self.assert_data_error("unsupported contract page policy version")

    def test_marker_without_a_reason_is_rejected(self) -> None:
        self.document["pages"][SYNTHETIC_PAGE]["required"][0]["reason"] = ""
        self.path.write_text(json.dumps(self.document), encoding="utf-8")
        self.assert_data_error(f"{SYNTHETIC_PAGE}.required[0] needs a non-empty marker and reason")

    def test_required_and_stale_verdicts_follow_the_policy_data(self) -> None:
        page = self.root / SYNTHETIC_PAGE
        page.parent.mkdir(parents=True)
        page.write_text("Keep the original.", encoding="utf-8")
        self.path.write_text(json.dumps(self.document), encoding="utf-8")
        self.assertEqual(contract_page_errors(self.root), [])

        rules = self.document["pages"][SYNTHETIC_PAGE]
        rules["required"][0]["marker"] = "Use the replacement."
        rules["stale"][0]["marker"] = "Keep the original."
        self.path.write_text(json.dumps(self.document), encoding="utf-8")
        self.assertEqual(contract_page_errors(self.root), [
            f"{SYNTHETIC_PAGE}: missing synthetic marker: Use the replacement.",
            f"{SYNTHETIC_PAGE}: stale synthetic wording: Keep the original.",
        ])
