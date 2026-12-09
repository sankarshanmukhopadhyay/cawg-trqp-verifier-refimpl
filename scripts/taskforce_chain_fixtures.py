"""Deterministic public test keys; no issuer, trust or signing-time claim."""
from __future__ import annotations

import base64

from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

from cawg_trqp_refimpl.experimental_two_party_delegation import signing_bytes

CONTEXT = "c" * 64
KEYS = {role: Ed25519PrivateKey.from_private_bytes(bytes([i]) * 32)
        for i, role in enumerate(("brand", "agency", "creator", "other"), 1)}
PUBLIC = {role: key.public_key().public_bytes(
    serialization.Encoding.Raw, serialization.PublicFormat.Raw)
    for role, key in KEYS.items()}


def envelope(delegator, delegate, actions, *, resources=("campaign:1",),
             purposes=("advertising",), start="2026-06-01T00:00:00Z",
             end="2026-07-01T00:00:00Z", signer_ids=None):
    statement = {"delegator": delegator, "delegate": delegate,
                 "actions": list(actions), "resources": list(resources),
                 "purposes": list(purposes), "not_before": start, "not_after": end}
    ids = signer_ids or {"delegator": delegator, "delegate": delegate}
    return {"statement": statement, "context_sha256": CONTEXT,
            "signatures": {role: {"key_id": key_id,
                "signature_b64": base64.b64encode(KEYS[key_id].sign(
                    signing_bytes(statement, CONTEXT, role, key_id))).decode()}
                for role, key_id in ids.items()}}


def inputs():
    request = {"principal": "brand", "actor": "creator", "action": "publish",
               "resource": "campaign:1", "purpose": "advertising",
               "consent_subject": None, "used_at": "2026-06-03T12:00:00Z",
               "evaluated_at": "2026-06-04T12:00:00Z", "context_sha256": CONTEXT}
    parent = envelope("brand", "agency", ["delegate", "publish"])
    child = envelope("agency", "creator", ["publish"],
                     start="2026-06-02T00:00:00Z", end="2026-06-30T00:00:00Z")
    return request, parent, child, PUBLIC
