"""Exercise the actual local chain consumer path, including false-success cases."""
import copy
import json
import socket
import sys
from pathlib import Path
from unittest.mock import patch

import pytest
from jsonschema import Draft202012Validator, ValidationError

from cawg_trqp_refimpl.experimental_two_edge_chain import assess_two_edge_chain

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from taskforce_chain_fixtures import CONTEXT, PUBLIC, envelope, inputs  # noqa: E402
from run_taskforce_chain_demo import report  # noqa: E402

SCHEMA = json.loads((ROOT / "schemas/experimental-two-edge-chain.schema.json").read_text())
VALIDATOR = Draft202012Validator(SCHEMA)


def check(request=None, parent=None, child=None, keys=None):
    req, grant, issued, pins = inputs()
    with patch.object(socket.socket, "connect", side_effect=AssertionError("network prohibited")):
        outcome = assess_two_edge_chain(
            req if request is None else request,
            grant if parent is None else parent,
            issued if child is None else child,
            pins if keys is None else keys,
        )
    VALIDATOR.validate(outcome)
    assert outcome["assured_authority"] == "indeterminate"
    assert outcome["trusted_time"] == outcome["registry_recognition"] == "not_checked"
    assert not any(term in json.dumps(outcome) for term in ("brand", "agency", "creator", CONTEXT))
    return outcome


def test_valid_local_chain_and_public_demo():
    result = check()
    assert result["parent_integrity"] == result["child_integrity"] == "verified"
    assert result["chain_at_use"] == result["chain_current"] == "signed_terms_in_scope"
    public = report()
    assert public["all_match"] is True
    assert public["independent_interoperability"] is False
    assert len(public["results"]) == 3


@pytest.mark.parametrize("parent_actions", [["publish"], ["delegate"]])
def test_signed_parent_must_express_onward_right_and_child_action(parent_actions):
    parent = envelope("brand", "agency", parent_actions)
    result = check(parent=parent)
    assert result["parent_integrity"] == "verified"
    assert result["chain_at_use"] == "indeterminate"
    assert result["reason"] == "child_not_attenuated_or_onward_grant_missing"


@pytest.mark.parametrize("change", [
    {"actions": ["publish", "delegate"]},
    {"actions": ["transform"]},
    {"resources": ["campaign:other"]},
    {"purposes": ["editorial"]},
    {"start": "2026-05-31T23:59:59Z"},
    {"end": "2026-07-01T00:00:01Z"},
])
def test_signed_child_cannot_expand_parent_grant(change):
    child = envelope("agency", "creator", change.get("actions", ["publish"]),
                     resources=change.get("resources", ["campaign:1"]),
                     purposes=change.get("purposes", ["advertising"]),
                     start=change.get("start", "2026-06-02T00:00:00Z"),
                     end=change.get("end", "2026-06-30T00:00:00Z"))
    result = check(child=child)
    assert result["child_integrity"] == "verified"
    assert result["reason"] == "child_not_attenuated_or_onward_grant_missing"


def test_agency_key_continuity_and_actor_link():
    child = envelope("agency", "creator", ["publish"], signer_ids={
        "delegator": "other", "delegate": "creator"})
    assert check(child=child)["reason"] == "edge_link_mismatch"
    child = envelope("other", "creator", ["publish"], signer_ids={
        "delegator": "other", "delegate": "creator"})
    assert check(child=child)["reason"] == "edge_link_mismatch"
    request, _, _, _ = inputs()
    assert check(request=dict(request, actor="other"))["chain_at_use"] == "signed_terms_out_of_scope"


def test_tamper_unknown_key_and_missing_parent():
    _, parent, child, _ = inputs()
    tampered = copy.deepcopy(parent)
    tampered["statement"]["actions"].remove("delegate")
    assert check(parent=tampered)["parent_integrity"] == "invalid"
    assert check(parent={})["chain_at_use"] == "indeterminate"
    assert check(keys={})["chain_at_use"] == "indeterminate"
    tampered = copy.deepcopy(child)
    tampered["context_sha256"] = "d" * 64
    assert check(child=tampered)["child_integrity"] == "invalid"


def test_requested_time_and_exact_expiry_boundary():
    request, _, _, _ = inputs()
    later = dict(request, evaluated_at="2026-06-30T00:00:00Z")
    result = check(request=later)
    assert result["chain_at_use"] == "signed_terms_in_scope"
    assert result["chain_current"] == "signed_terms_out_of_scope"
    at_end = dict(request, used_at="2026-06-30T00:00:00Z",
                  evaluated_at="2026-06-30T00:00:00Z")
    assert check(request=at_end)["chain_at_use"] == "signed_terms_out_of_scope"
    assert check(request=dict(request, used_at="2026-06-05T00:00:00Z",
                              evaluated_at="2026-06-04T00:00:00Z"))["request_status"] == "invalid"


def test_report_schema_rejects_fabricated_assurance():
    report = check()
    with pytest.raises(ValidationError):
        VALIDATOR.validate(dict(report, assured_authority="verified"))
    with pytest.raises(ValidationError):
        VALIDATOR.validate(dict(report, parent_integrity="invalid"))
    with pytest.raises(ValidationError):
        VALIDATOR.validate(dict(report, verified_label=True))
