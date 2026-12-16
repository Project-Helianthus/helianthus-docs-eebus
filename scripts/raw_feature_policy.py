"""Validate the closed M6.25 machine schema against the local policy data.

Each check contains a dotted path, a comparison name and an expected operand.
Paths address schema fields or the projected typed-value, state and envelope
fields built by the corresponding rule group. All checks in a rule must hold.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from check_readability import reject_duplicate_keys

RULES_PATH = Path(__file__).with_suffix(".json")
RULE_GROUPS = ("schema", "mutation", "envelope")
MISSING = object()


def _object(value: object) -> dict[str, Any]:
    return value if isinstance(value, dict) else {}


def _array(value: object) -> list[Any]:
    return value if isinstance(value, list) else []


def _at(value: object, path: str) -> object:
    for key in path.split("."):
        value = _object(value).get(key, MISSING)
    return value


def _nonblank(value: object) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _strings(value: object) -> bool:
    return isinstance(value, list) and all(_nonblank(item) for item in value)


def _members(actual: object, expected: list[str]) -> bool:
    return (
        isinstance(actual, list)
        and all(isinstance(item, str) for item in actual)
        and set(actual) == set(expected)
    )


def _uncertain_recovery(actual: object, expected: dict) -> bool:
    return isinstance(actual, list) and len(actual) == 2 and any(
        _members(_at(candidate, "required"), expected["required"])
        and _at(candidate, "properties.protocol_accepted") == expected["protocol_accepted"]
        for candidate in actual
    )


def _signatures_match(actual: object, expected: list[list[str]]) -> bool:
    return isinstance(actual, list) and {tuple(row) for row in actual} == {
        tuple(row) for row in expected
    }


def _dictionary_keys(value: object, expected: list[str]) -> bool:
    return isinstance(value, dict) and value.keys() == set(expected)


def _contains_rejection(value: object, _expected: object) -> bool:
    return isinstance(value, dict) and False in value.values()


# A rule can only compare a fixed view with literal data using these predicates.
COMPARISONS = {
    "equals": lambda actual, expected: actual == expected,
    "members": _members,
    "keys": _dictionary_keys,
    "false": lambda actual, _expected: actual is False,
    "absent": lambda actual, _expected: actual is MISSING,
    "object": lambda actual, _expected: isinstance(actual, dict),
    "rejecting-pattern": _contains_rejection,
    "uncertain-recovery": _uncertain_recovery,
    "signatures": _signatures_match,
}


def _valid_recovery_operand(value: object) -> bool:
    return (
        isinstance(value, dict)
        and value.keys() == {"required", "protocol_accepted"}
        and _strings(value["required"])
        and isinstance(value["protocol_accepted"], dict)
    )


def _valid_operand(operation: str, value: object) -> bool:
    if operation in {"keys", "members"}:
        return _strings(value)
    if operation in {"absent", "object", "rejecting-pattern"}:
        return value is None
    if operation == "false":
        return value is False
    if operation == "uncertain-recovery":
        return _valid_recovery_operand(value)
    if operation == "signatures":
        return isinstance(value, list) and all(
            _strings(row) and len(row) == 6 for row in value
        )
    return True


def _valid_check(check: object) -> bool:
    return (
        isinstance(check, list)
        and len(check) == 3
        and _nonblank(check[0])
        and isinstance(check[1], str)
        and check[1] in COMPARISONS
        and _valid_operand(check[1], check[2])
    )


def _validate_rule_group(rules: object, group: str) -> None:
    if not isinstance(rules, list) or not rules:
        raise ValueError(f"{group} must be a non-empty rule array")
    for index, rule in enumerate(rules):
        label = f"{group}[{index}]"
        if not isinstance(rule, dict) or rule.keys() != {"reason", "diagnostic", "checks"}:
            raise ValueError(f"{label} must contain reason, diagnostic and checks")
        if not all(_nonblank(rule[key]) for key in ("reason", "diagnostic")):
            raise ValueError(f"{label} reason and diagnostic must be non-empty strings")
        if not isinstance(rule["checks"], list) or not rule["checks"]:
            raise ValueError(f"{label}.checks must be a non-empty array")
        for check_index, check in enumerate(rule["checks"]):
            if not _valid_check(check):
                raise ValueError(f"{label}.checks[{check_index}] has an invalid path, comparison or operand")


def _validate_surface(rules: object) -> None:
    if not isinstance(rules, list) or not rules:
        raise ValueError("surface must be a non-empty rule array")
    for index, rule in enumerate(rules):
        if (
            not isinstance(rule, dict)
            or rule.keys() != {"reason", "value"}
            or not all(_nonblank(rule[key]) for key in ("reason", "value"))
        ):
            raise ValueError(f"surface[{index}] must contain a non-empty reason and value")


def _load_rules(path: Path) -> dict:
    rules = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=reject_duplicate_keys)
    if not isinstance(rules, dict) or rules.keys() != {"version", *RULE_GROUPS, "surface"}:
        raise ValueError("expected version, schema, mutation, envelope and surface rule groups")
    if type(rules["version"]) is not int or rules["version"] != 1:
        raise ValueError("unsupported raw feature policy version")
    for group in RULE_GROUPS:
        _validate_rule_group(rules[group], group)
    _validate_surface(rules["surface"])
    return rules


def _typed_variant_view(definition: object, variant_type: str) -> dict:
    variants = [
        item for item in _array(_at(definition, "oneOf"))
        if _at(item, "type") == variant_type
    ]
    first = variants[0] if variants else {}
    return {"count": len(variants), **{
        field: first.get(field, MISSING)
        for field in ("not", "propertyNames", "patternProperties")
    }}


def _schema_view(schema: dict) -> dict:
    definitions = _object(schema.get("$defs"))
    return {
        **schema,
        "typed_string": _typed_variant_view(definitions.get("TypedScalarV1"), "string"),
        "typed_objects": {
            name: _typed_variant_view(definitions.get(name), "object")
            for name in ("TypedValueDepth3V1", "TypedValueDepth2V1", "TypedValueV1")
        },
    }


def _excluded_fields(variant: dict) -> list[str] | None:
    excluded = []
    for branch in _array(_at(variant, "not.anyOf")):
        required = _at(branch, "required")
        if required is MISSING:
            continue
        if not isinstance(required, list) or not all(isinstance(field, str) for field in required):
            return None
        if len(set(required)) == 1:
            excluded.append(required[0])
    return excluded


def _state_view(definition: object) -> dict:
    variants = _at(definition, "oneOf")
    states = {}
    for variant in _array(variants):
        name = _at(variant, "properties.state.const")
        if isinstance(name, str):
            states[name] = {**variant, "excluded": _excluded_fields(variant)}
    return {"count": len(variants) if isinstance(variants, list) else None, "states": states}


def _mutation_view(schema: dict) -> dict:
    return {
        **schema,
        "mutation": _state_view(_at(schema, "$defs.MutationV1")),
        "rollback": _state_view(_at(schema, "$defs.RollbackV1")),
    }


def _ref_name(candidate: object) -> str | None:
    reference = _at(candidate, "$ref")
    prefix = "#/$defs/"
    if isinstance(reference, str) and reference.startswith(prefix):
        return reference.removeprefix(prefix)
    return None


def _nullable_ref_name(candidate: object) -> str | None:
    direct = _ref_name(candidate)
    if direct is not None:
        return direct
    variants = _array(_at(candidate, "oneOf"))
    references = {name for variant in variants if (name := _ref_name(variant)) is not None}
    null_count = sum(_at(variant, "type") == "null" for variant in variants)
    if len(variants) == 2 and len(references) == 1 and null_count == 1:
        return f"{references.pop()}|null"
    return None


def _error_name(candidate: object) -> str | None:
    if _at(candidate, "type") == "null":
        return "null"
    if _ref_name(candidate) == "ErrorV1":
        code = _at(candidate, "properties.code.const")
        return f"ErrorV1:{code}" if isinstance(code, str) else "ErrorV1"
    return None


def _envelope_signature(variant: object) -> tuple | None:
    properties = _at(variant, "properties")
    meta = _at(properties, "meta.properties")
    request = _at(properties, "request")
    data = _at(properties, "data")
    signature = (
        _at(meta, "tool.const"),
        _at(meta, "scope.const"),
        _at(meta, "auth_scope.const"),
        _nullable_ref_name(request),
        "null" if _at(data, "type") == "null" else _ref_name(data),
        _error_name(_at(properties, "error")),
    )
    return signature if all(isinstance(part, str) for part in signature) else None


def _envelope_view(schema: dict) -> dict:
    variants = _at(schema, "$defs.EnvelopeV1.oneOf")
    return {
        **schema,
        "envelope": {
            "runtime": _nullable_ref_name(_at(schema, "$defs.EnvelopeMetaV1.properties.runtime")),
            "count": len(variants) if isinstance(variants, list) else None,
            "signatures": [
                signature for item in _array(variants)
                if (signature := _envelope_signature(item)) is not None
            ],
        },
    }


def _rule_matches(view: dict, rule: dict) -> bool:
    return all(
        COMPARISONS[operation](_at(view, path), expected)
        for path, operation, expected in rule["checks"]
    )


def _rule_diagnostics(view: dict, rules: list[dict]) -> list[str]:
    return [rule["diagnostic"] for rule in rules if not _rule_matches(view, rule)]


def _forbidden_surface_diagnostics(schema: dict, rules: list[dict]) -> list[str]:
    serialized = json.dumps(schema, sort_keys=True).casefold()
    return [
        f"issue-76 forbidden machine surface {rule['value']!r}"
        for rule in rules
        if rule["value"].casefold() in serialized
    ]


def machine_contract_errors(root: Path, schema_rel: Path) -> list[str]:
    """Report violations of the raw-feature machine contract."""
    try:
        rules = _load_rules(RULES_PATH)
    except (OSError, ValueError) as error:
        return [f"scripts/{RULES_PATH.name}: invalid raw feature policy data: {error}"]

    path = root / schema_rel
    if not path.is_file() or path.is_symlink():
        return [f"{schema_rel}: issue-76 machine contract is missing"]
    try:
        schema = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return [f"{schema_rel}: issue-76 machine contract is not valid JSON"]
    if not isinstance(schema, dict):
        return [f"{schema_rel}: issue-76 machine contract root must be an object"]

    diagnostics = [
        *_rule_diagnostics(_schema_view(schema), rules["schema"]),
        *_rule_diagnostics(_mutation_view(schema), rules["mutation"]),
        *_rule_diagnostics(_envelope_view(schema), rules["envelope"]),
        *_forbidden_surface_diagnostics(schema, rules["surface"]),
    ]
    return [f"{schema_rel}: {diagnostic}" for diagnostic in diagnostics]
