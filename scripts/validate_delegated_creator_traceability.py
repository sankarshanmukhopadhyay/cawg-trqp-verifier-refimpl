#!/usr/bin/env python3
"""Validate traceability manifest structure and repository-local evidence paths.

This is a metadata consistency check, not a claim of CAWG profile conformance.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "conformance" / "delegated-creator-taskforce-traceability.json"
EXPECTED = {f"DC-{i:02d}" for i in range(1, 13)}
STATUSES = {"represented", "partial", "missing", "external"}
NEXT = {"upstream-semantics", "await-taskforce", "local-validation", "none"}
DECEMBER = ROOT / "conformance" / "delegated-creator-sessions7-8-verifier-tests.json"
DECEMBER_COUNTS = {"001": 13, "002": 12, "003": 10, "006": 10}
DECEMBER_STATES = {"partial", "not_implemented", "external_evidence", "decision_required"}


def validate_december():
    data = json.loads(DECEMBER.read_text(encoding="utf-8"))
    assert data["schema_version"] == "0.1"
    assert data["row_fields"] == [
        "draft_test_id", "draft_case", "assessment", "rationale", "related_local_evidence"
    ]
    assert set(data["interpretation"]) == DECEMBER_STATES
    cases = data["cases"]
    assert len(cases) == len(DECEMBER_COUNTS)
    assert len({case["id"] for case in cases}) == len(cases)
    for case in cases:
        suffix = case["id"].removeprefix("CAWG-DCTF-2026-")
        assert suffix in DECEMBER_COUNTS and case["id"] == f"CAWG-DCTF-2026-{suffix}"
        assert case["source_status"] and case["title"]
        rows = case["tests"]
        assert len(rows) == DECEMBER_COUNTS[suffix]
        assert {row[0] for row in rows} == {f"T{i}" for i in range(1, len(rows) + 1)}
        for test_id, draft_case, state, rationale, evidence in rows:
            assert draft_case.strip() and rationale.strip(), (case["id"], test_id)
            assert state in DECEMBER_STATES, (case["id"], test_id)
            # Related local tests never constitute a passing draft verifier test.
            assert (evidence is not None) == (state == "partial"), (case["id"], test_id)
            if evidence is not None:
                target = (ROOT / evidence).resolve()
                assert target.is_relative_to(ROOT) and target.is_file(), evidence
    for path in data["local_evidence"].values():
        target = (ROOT / path).resolve()
        assert target.is_relative_to(ROOT) and target.is_file(), path

def validate():
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    assert data["schema_version"] == "1.0"
    assert data["basis"]["authority"].startswith("informative")
    rows = data["requirements"]
    assert isinstance(rows, list) and len(rows) == 12
    ids = [row["id"] for row in rows]
    assert len(ids) == len(set(ids)) and set(ids) == EXPECTED
    for row in rows:
        assert row["status"] in STATUSES, row["id"]
        assert row["next"] in NEXT, row["id"]
        assert isinstance(row["title"], str) and row["title"].strip()
        assert isinstance(row["gap"], str) and row["gap"].strip()
        assert isinstance(row["evidence"], list) and row["evidence"]
        for path in row["evidence"]:
            target = (ROOT / path).resolve()
            assert target.is_relative_to(ROOT), path
            assert target.is_file(), path
    validate_december()

if __name__ == "__main__":
    validate()
    print("Delegated Creator traceability: 12 original rows, 45 draft test dispositions; semantic conformance NOT asserted")
