#!/usr/bin/env python3
"""Replay a two-edge signed-term result and two negative local cases."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from jsonschema import Draft202012Validator

from cawg_trqp_refimpl.experimental_two_edge_chain import assess_two_edge_chain
from taskforce_chain_fixtures import inputs

ROOT = Path(__file__).resolve().parents[1]


def report():
    request, parent, child, keys = inputs()
    schema = json.loads((ROOT / "schemas/experimental-two-edge-chain.schema.json").read_text())
    validator = Draft202012Validator(schema)
    cases = {
        "locally_scoped": (request, parent, child, "signed_terms_in_scope"),
        "wrong_actor": (dict(request, actor="different-actor"), parent, child,
                        "signed_terms_out_of_scope"),
        "missing_parent": (request, {}, child, "indeterminate"),
    }
    results = []
    for name, (operation, grant, issued, expected) in cases.items():
        actual = assess_two_edge_chain(operation, grant, issued, keys)
        validator.validate(actual)
        matches = (actual["chain_at_use"] == expected and
                   actual["assured_authority"] == "indeterminate")
        results.append({"case": name, "expected_chain_at_use": expected,
                        "actual": actual, "matches": matches})
    return {"format_version": "0.1", "source": "public local fixture keys",
            "independent_interoperability": False,
            "all_match": all(item["matches"] for item in results), "results": results}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    data = report()
    payload = json.dumps(data, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.write_text(payload, encoding="utf-8")
    else:
        print(payload, end="")
    return 0 if data["all_match"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
