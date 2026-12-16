"""Focused checks for loading and applying the raw-feature policy data."""

import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import raw_feature_policy  # noqa: E402
from validate_repository_policy import ISSUE76_SCHEMA_REL, _issue_76_machine_contract_errors  # noqa: E402


class RawFeaturePolicyTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.rules = self.root / "raw_feature_policy.json"
        self.schema = self.root / ISSUE76_SCHEMA_REL
        self.schema.parent.mkdir(parents=True)
        self.schema.write_bytes((ROOT / ISSUE76_SCHEMA_REL).read_bytes())
        self.original_rules = raw_feature_policy.RULES_PATH.read_text(encoding="utf-8")
        patcher = patch.object(raw_feature_policy, "RULES_PATH", self.rules)
        patcher.start()
        self.addCleanup(patcher.stop)

    def errors(self):
        return _issue_76_machine_contract_errors(self.root)

    def assert_rule_error(self, message):
        errors = self.errors()
        self.assertEqual(len(errors), 1, errors)
        self.assertIn("scripts/raw_feature_policy.json: invalid raw feature policy data", errors[0])
        self.assertIn(message, errors[0])

    def test_missing_policy_data_is_reported(self):
        self.assert_rule_error("No such file or directory")

    def test_malformed_json_and_duplicate_keys_are_reported(self):
        for contents, error in (
            ("{", "Expecting property name"),
            ('{"version":1,"version":1}', "duplicate JSON key: version"),
        ):
            with self.subTest(data=contents):
                self.rules.write_text(contents, encoding="utf-8")
                self.assert_rule_error(error)

    def test_structurally_invalid_policy_data_is_reported(self):
        for group, value, error in (
            ("version", 2, "unsupported raw feature policy version"),
            ("schema", [], "schema must be a non-empty rule array"),
            ("schema", [{"diagnostic": "example", "reason": "", "checks": []}],
             "schema[0] reason and diagnostic must be non-empty strings"),
            ("mutation", [{"diagnostic": "example", "reason": "reason", "checks": []}],
             "mutation[0].checks must be a non-empty array"),
            ("envelope", [{"diagnostic": "example", "reason": "reason",
                           "checks": [["type", "members", {"object": True}]]}],
             "envelope[0].checks[0] has an invalid path, comparison or operand"),
            ("surface", [{"value": "example"}], "surface[0] must contain"),
        ):
            with self.subTest(group=group, value=value):
                rules = json.loads(self.original_rules)
                rules[group] = value
                self.rules.write_text(json.dumps(rules), encoding="utf-8")
                self.assert_rule_error(error)

    def test_rule_value_change_affects_verdict(self):
        self.rules.write_text(self.original_rules, encoding="utf-8")
        self.assertEqual(self.errors(), [])
        rules = json.loads(self.original_rules)
        checks = (
            check for rule in rules["schema"] for check in rule["checks"]
            if check[0] == "properties.namespace.const"
        )
        check = next(checks)
        check[2] = "synthetic.alternate"
        self.rules.write_text(json.dumps(rules), encoding="utf-8")
        self.assertEqual(self.errors(), [
            f"{ISSUE76_SCHEMA_REL}: issue-76 namespace binding is not exact"
        ])

    def test_malformed_schema_nodes_return_validation_errors(self):
        self.rules.write_text(self.original_rules, encoding="utf-8")
        for path, replacement, diagnostic in (
            (("required",), None, "issue-76 root contract is not closed"),
            (("$defs", "EnvelopeMetaV1", "properties"), [], "issue-82 pre-runtime binding is not exact"),
            (("$defs", "MutationV1", "oneOf"), None, "issue-76 mutation state oneOf is not exact"),
            (("$defs", "ProtocolMessageV1", "properties"), 7,
             "issue-86 optional protocol message data is not exact"),
        ):
            with self.subTest(path=path):
                schema = json.loads((ROOT / ISSUE76_SCHEMA_REL).read_bytes())
                parent = schema
                for field in path[:-1]:
                    parent = parent[field]
                parent[path[-1]] = replacement
                self.schema.write_text(json.dumps(schema), encoding="utf-8")
                self.assertIn(f"{ISSUE76_SCHEMA_REL}: {diagnostic}", self.errors())

    def test_envelope_signature_distinguishes_each_field(self):
        self.rules.write_text(self.original_rules, encoding="utf-8")
        for slot, path, replacement in (
            ("meta", ("properties", "tool", "const"), "eebus.v1.mutations.get"),
            ("meta", ("properties", "scope", "const"), "eebus.raw.write"),
            ("meta", ("properties", "auth_scope", "const"), "eebus.raw.write"),
            ("request", ("oneOf", 0, "$ref"), "#/$defs/FeatureDataGetRequestV1"),
            ("data", ("$ref",), "#/$defs/MutationV1"),
            ("error", ("type",), "object"),
        ):
            with self.subTest(slot=slot, path=path):
                schema = json.loads((ROOT / ISSUE76_SCHEMA_REL).read_bytes())
                variant = schema["$defs"]["EnvelopeV1"]["oneOf"][0]["properties"]
                parent = variant[slot]
                for field in path[:-1]:
                    parent = parent[field]
                parent[path[-1]] = replacement
                self.schema.write_text(json.dumps(schema), encoding="utf-8")
                self.assertEqual(self.errors(), [
                    f"{ISSUE76_SCHEMA_REL}: issue-76 discriminated envelope oneOf is not exact"
                ])
