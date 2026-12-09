"""Bounded local two-edge signed-term composition; never an authority verdict.

The parent's signed actions must expressly include ``delegate`` and every
child action. This is a repository-local experiment, not a CAWG wire rule.
"""
from __future__ import annotations

from .experimental_taskforce_assessment import _timestamp, assess_operation
from .experimental_two_party_delegation import verify_two_party


def assess_two_edge_chain(request, parent, child, pinned_keys):
    """Assess brand -> agency -> creator for an exact caller-supplied operation.

    Both envelopes sign the same supplied context digest. All signer keys are
    local pins; no registry, trusted time, asset, or status proof is inferred.
    The agency uses the same key as parent delegate and child delegator.
    """
    report = {
        "profile": "experimental-two-edge-chain/0.1",
        "request_status": "invalid",
        "parent_integrity": "not_checked",
        "child_integrity": "not_checked",
        "chain_at_use": "indeterminate",
        "chain_current": "indeterminate",
        "assured_authority": "indeterminate",
        "trusted_time": "not_checked",
        "delegation_status_evidence": "not_checked",
        "registry_recognition": "not_checked",
        "c2pa_binding": "not_checked",
        "reason": "request_invalid",
    }
    # Validate the caller's complete request before projecting the child's
    # principal to the intermediate agency; projection must not fill a missing
    # required request field or silently turn an invalid request into success.
    validation = assess_operation(request, child, pinned_keys)
    if validation["request_status"] != "valid":
        return report
    report["request_status"] = "valid"
    report["child_integrity"] = validation["statement_integrity"]
    proof = verify_two_party(parent, pinned_keys,
                             expected_context_sha256=request["context_sha256"])
    report["parent_integrity"] = proof["statement_integrity"]
    if report["parent_integrity"] != "verified" or report["child_integrity"] != "verified":
        report["reason"] = "edge_integrity_unavailable"
        return report

    p, c = parent["statement"], child["statement"]
    child_result = assess_operation(dict(request, principal=c["delegator"]),
                                    child, pinned_keys)
    parent_agency = parent["signatures"]["delegate"]["key_id"]
    child_agency = child["signatures"]["delegator"]["key_id"]
    if (p["delegator"] != request["principal"] or
            p["delegate"] != c["delegator"] or
            parent_agency != child_agency):
        report["reason"] = "edge_link_mismatch"
        return report
    if c["delegate"] != request["actor"]:
        report["chain_at_use"] = report["chain_current"] = "signed_terms_out_of_scope"
        report["reason"] = "requested_actor_out_of_scope"
        return report

    # Exact set attenuation, including a specifically signed right to delegate.
    # A child cannot acquire onward-delegation rights in this two-edge profile.
    if ("delegate" not in p["actions"] or "delegate" in c["actions"] or
            not set(c["actions"]) <= (set(p["actions"]) - {"delegate"}) or
            not set(c["resources"]) <= set(p["resources"]) or
            not set(c["purposes"]) <= set(p["purposes"]) or
            _timestamp(c["not_before"]) < _timestamp(p["not_before"]) or
            _timestamp(c["not_after"]) > _timestamp(p["not_after"])):
        report["reason"] = "child_not_attenuated_or_onward_grant_missing"
        return report

    if child_result["delegation_at_use"] != "signed_terms_in_scope":
        report["chain_at_use"] = "signed_terms_out_of_scope"
    else:
        report["chain_at_use"] = "signed_terms_in_scope"
    if child_result["delegation_current"] != "signed_terms_in_scope":
        report["chain_current"] = "signed_terms_out_of_scope"
    else:
        report["chain_current"] = "signed_terms_in_scope"
    report["reason"] = "signed_chain_terms_only_external_authority_unverified"
    return report
