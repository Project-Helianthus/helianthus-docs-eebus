"""Check contract-bearing Markdown markers against the repository's policy data."""

import json
from pathlib import Path, PurePosixPath

from check_readability import reject_duplicate_keys


POLICY_PATH = Path("scripts/contract_page_policy.json")


def _nonblank(value: object) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _valid_page_path(path: str) -> bool:
    parsed = PurePosixPath(path)
    return (
        not parsed.is_absolute()
        and ".." not in parsed.parts
        and "\\" not in path
        and parsed.as_posix() == path
        and parsed.suffix == ".md"
    )


def _validate_markers(markers: object, location: str) -> None:
    if not isinstance(markers, list):
        raise ValueError(f"{location} must be a rule array")
    for index, rule in enumerate(markers):
        if (
            not isinstance(rule, dict)
            or rule.keys() != {"marker", "reason"}
            or not all(_nonblank(value) for value in rule.values())
        ):
            raise ValueError(f"{location}[{index}] needs a non-empty marker and reason")


def _validate_page(relative: str, page: object) -> None:
    if not _valid_page_path(relative):
        raise ValueError(f"invalid Markdown path: {relative!r}")
    if not isinstance(page, dict) or page.keys() != {"label", "required", "stale"}:
        raise ValueError(f"{relative} needs label, required and stale fields")
    if not _nonblank(page["label"]):
        raise ValueError(f"{relative}.label must be a non-empty string")
    for kind in ("required", "stale"):
        _validate_markers(page[kind], f"{relative}.{kind}")
    if not page["required"]:
        raise ValueError(f"{relative}.required must contain at least one rule")


def _load_pages(path: Path) -> dict:
    data = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=reject_duplicate_keys)
    if not isinstance(data, dict) or data.keys() != {"version", "pages"}:
        raise ValueError("expected version and pages")
    if type(data["version"]) is not int or data["version"] != 1:
        raise ValueError("unsupported contract page policy version")
    pages = data["pages"]
    if not isinstance(pages, dict) or not pages:
        raise ValueError("pages must be a non-empty object")
    for relative, page in pages.items():
        _validate_page(relative, page)
    return pages


def _page_errors(root: Path, relative: str, page: dict) -> list[str]:
    path = root / relative
    label = page["label"]
    if not path.is_file():
        return [f"{relative}: {label} page is missing"]
    try:
        text = " ".join(path.read_text(encoding="utf-8").split())
    except (OSError, UnicodeError):
        return [f"{relative}: {label} page is unreadable"]
    return [
        f"{relative}: missing {label} marker: {rule['marker']}"
        for rule in page["required"]
        if rule["marker"] not in text
    ] + [
        f"{relative}: stale {label} wording: {rule['marker']}"
        for rule in page["stale"]
        if rule["marker"] in text
    ]


def contract_page_errors(root: Path) -> list[str]:
    try:
        pages = _load_pages(root / POLICY_PATH)
    except OSError as error:
        return [f"{POLICY_PATH}: invalid contract page policy data: {error.strerror}"]
    except ValueError as error:
        return [f"{POLICY_PATH}: invalid contract page policy data: {error}"]
    return [
        error
        for relative, page in pages.items()
        for error in _page_errors(root, relative, page)
    ]
