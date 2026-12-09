---
layout: default
title: "Roadmap"
description: "Completed work, current release posture, and future work."
parent: "Governance & Policy"
nav_order: 5
---
# Roadmap

## Completed foundation through v0.16.0

v0.16.0 closed the practical roadmap items that were open after the v0.15.0 hardening release.

### External assurance-suite ingestion

- Added `conformance/assurance-suite-manifest.json` and `scripts/export_conformance_pack.py`.
- Mapped fixture packages to implementation identity, assurance level, vector class, replay contract, and evidence surfaces.
- Added machine validation with `python scripts/export_conformance_pack.py --check`.

### Binary CAWG/C2PA parser adapter boundary

- Added `src/cawg_trqp_refimpl/manifest_adapters.py`.
- Preserved JSON fixture and C2PA-style JSON envelope processing through `JsonManifestAdapter`.
- Reserved `C2PABinaryManifestAdapter` with deterministic unsupported-backend behavior.
- Documented the stable signal contract in `docs/parser-adapter-contract.md`.

### Descriptor policy and operational hardening

- Added `controls.descriptor_policy` with `observe`, `warn`, and `fail` semantics.
- Added structured HTTP audit events and operational deployment guidance.
- Added release checksum tooling and refreshed signed/replayable evidence artifacts.

## v0.17.0–v0.19.2 progression

Subsequent releases moved the repository from a broad executable verifier surface toward a more explicit adoption and assurance contract. The current repository includes executable adoption journeys, operator/public-safety assurance walkthroughs, machine-readable portfolio assurance evidence, scale/cache assurance guidance, and an explicit repository governance/status model.

The repository remains **pilot-ready**, not an independent certification service. CAWG/C2PA and TRQP normative authority remains upstream; this repository owns only its reference implementation behavior, repository-local profiles/fixtures, and generated assurance evidence.

## Completed v0.19.2 hardening tranche

The [v0.19.2 release](https://github.com/sankarshanmukhopadhyay/cawg-trqp-verifier-refimpl/releases/tag/v0.19.2) closes [#38](https://github.com/sankarshanmukhopadhyay/cawg-trqp-verifier-refimpl/issues/38), [#39](https://github.com/sankarshanmukhopadhyay/cawg-trqp-verifier-refimpl/issues/39), [#40](https://github.com/sankarshanmukhopadhyay/cawg-trqp-verifier-refimpl/issues/40) and [#41](https://github.com/sankarshanmukhopadhyay/cawg-trqp-verifier-refimpl/issues/41). All four are completed, not current work.

## v0.20.0 experimental capability baseline and remaining evidence gate

The [v0.20.0 release](https://github.com/sankarshanmukhopadhyay/cawg-trqp-verifier-refimpl/releases/tag/v0.20.0) versions the experimental Delegated Creator model, scenario corpus, cryptographic statement-integrity test, evidence non-elevation, bounded C2PA adapter, and reproducible local assurance reports. These are informative, repository-local experiments, not adopted CAWG semantics or proof of independent interoperability.



[Issue #75](https://github.com/sankarshanmukhopadhyay/cawg-trqp-verifier-refimpl/issues/75) remains open for external evidence closure and independent adoption validation. Independent C2PA/TRQP interoperability, identity/trust anchoring, signing-time assurance and actual delegated C2PA coverage remain **not demonstrated**. The next useful work is independently reproducible real-asset and trust-endpoint evidence, not further synthetic scenario expansion.

The Sessions 7–8 [draft verifier-test disposition](conformance/delegated-creator-sessions7-8-verifier-tests.json)
separately inventories 45 proposed tests from four v0.1 use case drafts. It
does not alter this external gate or treat local related tests as full use-case
passes. Before any multi-edge authority implementation, specify the signed
onward-delegation permission and attenuation rule; otherwise transitive
authority would be inferred from two unrelated single-edge signatures.

The post-reconciliation [bounded two-edge experiment](docs/agentic-ai/taskforce-two-party-experiment.md#bounded-two-edge-chain-experiment)
tests a repository-local signed `delegate` action, child attenuation and
agency key continuity for one exact context. It remains a signed-term
feasibility check: neither a public paid label nor authenticated governance,
asset binding, trusted time or live status follows from its local positive
result. The matrix classifies sponsorship T2 as partial local evidence only.

## Post-v0.20.0 experimental consent evidence tranche

The repository-local consent evaluator and two synthetic cross-taskforce scenarios separate consent evidence, delegated authority, historical use and current withdrawal. Matching claimed consent is not authentic consent; independent trust and signing-time evidence remain unsupported. This bounded extension does not constitute expansion into a consent registry, legal adjudication or a CAWG conformance profile. See [experimental consent assurance](docs/agentic-ai/experimental-consent-assurance.md) and [external gate #75](https://github.com/sankarshanmukhopadhyay/cawg-trqp-verifier-refimpl/issues/75).

## Completed v0.21.0 experimental consent-assurance increment

[v0.21.0](https://github.com/sankarshanmukhopadhyay/cawg-trqp-verifier-refimpl/releases/tag/v0.21.0) adds a separate locally normalized consent-evidence evaluator, a strict output schema, withdrawal observation-time semantics and two executable synthetic scenarios. The existing verifier and operational profiles are unchanged. Input evidence, timestamps and consent records remain caller-provided; cryptographic authenticity, subject-to-key linkage, legal sufficiency and independent interoperability are not established. Work in [#90](https://github.com/sankarshanmukhopadhyay/cawg-trqp-verifier-refimpl/issues/90)–[#94](https://github.com/sankarshanmukhopadhyay/cawg-trqp-verifier-refimpl/issues/94) is bounded to this evidence surface; [#75](https://github.com/sankarshanmukhopadhyay/cawg-trqp-verifier-refimpl/issues/75) remains the external evidence gate.

## Post-v0.21.0 verifier cache/revocation correctness tranche

[Issue #105](https://github.com/sankarshanmukhopadhyay/cawg-trqp-verifier-refimpl/issues/105) and [PR #106](https://github.com/sankarshanmukhopadhyay/cawg-trqp-verifier-refimpl/pull/106) address distinct revocation-feed freshness, observed-epoch cache reuse and exact TTL expiry defects. The implementation and negative/consumer-path validation are available on the PR branch; CI and DCO passed across the supported Python matrix. Merge and independent acceptance remain subject to the repository governance process. This is **unreleased** development, not part of the v0.21.0 tagged baseline.

Legacy demonstration bundles with future-issued feeds have not been rewritten. Their old positive freshness determinations are compatibility evidence, not proof that the current verifier would reproduce them as fresh. The completion gate explicitly checks the known historical discrepancy and a separate genuinely fresh replay.

The implementation cannot guarantee immediate notice of externally changed authority, cross-process invalidation, authenticated epoch semantics or a distributed propagation SLA. Any production deployment claiming these properties requires separate adapter-level and operational evidence.

## Deferred capability work

### Real binary CAWG/C2PA backend

Integrate a redistribution-safe binary C2PA parser behind `ManifestParserAdapter` only when deterministic fixture validation, dependency behavior, and licensing are settled. The adapter boundary is intentionally retained until those conditions can be evidenced.

### Production service packaging

Container/reverse-proxy examples, rate-limit policy, structured log routing, health/readiness probes, distributed cache adapters, single-flight refresh, and environment-specific load evidence remain deployment work. The repository should not convert benchmark contracts into fixed production throughput claims.

### Cross-repository alignment

Continue mapping assurance-suite, descriptor-policy, and adversarial-vector contracts into related TRQP conformance, assurance hub, TSPP, and trust infrastructure schema repositories where those repositories own the relevant contract surface.

## Completion rule

`make validate` is the repository-native completion gate. A roadmap item is not considered complete merely because documentation or code exists: its claimed behavior must have executable validation and reviewable evidence appropriate to the claim.
