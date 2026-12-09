---
layout: default
title: "Changelog"
parent: "Releases"
nav_order: 1
---
# Changelog

## [Unreleased]

### Documentation and assurance

- Add a bounded, experimental two-edge signed-term evaluator with a closed non-elevating report, deterministic consumer-path demo and adversarial scope, key and time tests. The local `delegate` action is an explicit experimental rule, not CAWG conformance or authenticated authority.
- Reconcile 45 proposed verifier tests in the December Delegated Creator Sessions 7–8 drafts with related local evidence, missing mechanisms, external evidence and upstream decisions. This inventory establishes no new CAWG conformance or viewer outcome.

- Experimental Sessions 5–6 two-party delegation integrity, scope/consent assessment, offline source-claim authentication and closed public report schema. Six-case executable Wave 1 coverage and Q1–Q23 reconciliation; independent recognition, genuine signed-asset interoperability and legal consent remain unestablished.

### Cache and revocation consistency (PR #106, pending merge)

- Classified absent, malformed, timezone-unqualified and materially future-issued revocation timestamps as unusable freshness evidence, with bounded one-second clock skew.
- Invalidated authorization and recognition cache entries when their policy epoch conflicts with an observed revocation epoch. A refetched but still-incompatible positive determination is rejected under strict enforcement; warning profiles preserve the inconsistency explicitly.
- Corrected the exact TTL expiry boundary and added verifier, HTTP-path, temporal and replay regressions.
- Preserved previously published synthetic audit/replay bundles unchanged. Their historical future-feed freshness assertions now have explicitly recorded compatibility discrepancies; they must not be presented as passing current replay evidence.

**Compatibility:** The change affects freshness classification and authority outcomes under certain profiles, despite unchanged HTTP request schemas. It establishes no external source-update discovery guarantee, authenticated epoch ordering or distributed revocation convergence. [Issue #105](https://github.com/sankarshanmukhopadhyay/cawg-trqp-verifier-refimpl/issues/105) and [PR #106](https://github.com/sankarshanmukhopadhyay/cawg-trqp-verifier-refimpl/pull/106) contain implementation evidence. No new release is claimed.

## [0.21.0] - 2026-11-11

### Experimental consent and delegated-creator evidence

- Added an independent consent-claim evaluator and strict schema that preserve missing, unverified, contradictory and indeterminate evidence states; asserted matching scope never becomes independently assured consent.
- Added temporal consent scope, withdrawal effective/observation time separation, and deterministic adverse cases that distinguish historical use claims from present state.
- Added two publicly reproducible synthetic scenarios: brand-to-agency/performer and studio-to-AI-voice/performer, with a deterministic redacted decision report and cross-boundary non-elevation tests.
- Extended public traceability for provisional creator delegation and consent questions without changing the existing 12-row Delegated Creator baseline or attributing normative authority to taskforce discussions.
- Strengthened the existing delegation temporal regression matrix, verified stable verifier behavior, and synchronized documentation and publication metadata.

**Compatibility:** Stable verification APIs, operational profiles and existing Delegated Creator report contracts are unchanged. New consent outputs are experimental; no real signed consent, issuer trust, trusted time, live TRQP or independent C2PA interoperability is demonstrated. Issue #75 remains open.

[Detailed release notes](RELEASE_NOTES_v0.21.0.md).

## [0.20.0] - 2026-11-03

### Experimental Delegated Creator and assurance evidence

- Added a repository-local, non-normative experimental Delegated Creator profile and five synthetic creative-industry scenario families with a reproducible JSON report and schema.
- Added historical-versus-current scoped delegation evaluation, bounded chain attenuation, structural assertion-order tests and deterministic adverse vectors.
- Added Ed25519 cryptographic integrity verification of a locally defined delegation statement using pinned test keys. Key ownership, organization authority, accepted CAWG assertion bindings and trusted signing time remain **unverified**.
- Added three further human-manager, self-declaration/pseudonymous uniqueness and optional professional-vouching scenarios; caller-supplied claims cannot become positive assured authorization.
- Added separate subject, organization and authority-to-bind evidence states with negative and adversarial non-elevation tests.
- Added an optional, bounded `c2patool` subprocess adapter tested with mocks; no independently obtained signed-asset or TRQP trust-list interoperability demonstration has been performed.
- Published traceability and proposed eight-test assessment with explicit demonstrated/simulated/partial/unsupported dispositions. External evidence remains tracked in [issue #75](https://github.com/sankarshanmukhopadhyay/cawg-trqp-verifier-refimpl/issues/75).

### Release and maintenance

- Expanded release SHA-256 evidence to cover the experimental fixture/traceability/schema inputs.
- Updated the release workflow to use version-matched release notes, validate its artifact inputs, and designate the release latest.
- Added DCO and documentation-link audit workflows, branch housekeeping and dependency updates.
- Published explanatory documentation, feasibility limits, reproduction instructions and an upstream endorsement/delegation boundary analysis.

**Compatibility:** No intentional change to stable verifier APIs or operational profiles. New experimental representations are not cross-implementation or upstream-approved contracts.

See [detailed release notes](RELEASE_NOTES_v0.20.0.md).

## Development working notes retained for context (not a release-scoped changelog)

The following entries were carried over from earlier working notes and may describe work completed before v0.19.2. They are preserved for historical context, not presented as newly introduced in v0.20.0.

### Publication reconciliation (26 October 2026)

- Corrected latest-release identity and metadata drift against v0.19.2.
- Clarified post-release Delegated Creator and external C2PA validation work as experimental.
- Improved consumer-level flow and state explanations and deterministic publication checks.

### Other development on main

### RAHP combined-review closure
- Enforced profile-defined degraded-result disposition so high-assurance decisions cannot silently accept unresolved mandatory semantic predicates.
- Added explicit snapshot authority-state age evidence and stale deny/defer handling.
- Added evidence sensitivity, retention-class, redaction-mode, and disclosure-audience metadata to privacy profiles and audit bundles.
- Made relying-party precedence policy and source classification visible in semantic conflict evidence.
- Added machine-validated normative-source classification to every walkthrough scenario rule and a traceability page for `CW-RH-01` through `CW-RH-05`.

### Documentation and adoption artifacts
- Replaced the explainer presentation with `assets/presentations/cawg-trqp-explainer-v3.pdf` (17 slides), refreshing every slide's content to match current repository capability instead of the v0.19.0-era deck, which still displayed v0.17.0 internally.
- Added dedicated slides for the Agentic AI Assurance model, the 21-scenario walkthrough portfolio (18 sector walkthroughs + 3 cross-sector agentic archetypes), and the threat-model/privacy governance package, none of which were represented in v2.
- Retained `cawg-trqp-explainer-v2.pdf` as a historical, release-tagged artifact and linked it from the new manifest's `supersedes` block rather than deleting it.
- Updated `assets/presentations/manifest.json` with v3 checksums and an `implementation_version` of `"unreleased (post-v0.19.0)"` so the artifact stops claiming alignment with a release it no longer matches.
- Rewrote `docs/presentation.md` with a refreshed slide-by-slide documentation map, a "Why v3" rationale, and an updated maintenance policy requiring version bumps instead of silent overwrites.
- Replaced the hardcoded `implementation_version != 'v0.19.0'` check in `scripts/validate_repository.py` with a check derived from `pyproject.toml`'s declared version, accepting either the exact released version or `"unreleased (post-v{version})"`, so future presentation/version drift fails validation instead of passing silently.

### Agentic AI assurance
- Added a cross-cutting Agentic AI Assurance model covering producer, submitter, verifier, orchestrator, proxy, and downstream decision roles.
- Added explicit principal, mandate, scope, delegation-depth, temporal-validity, revocation, replay, corrigibility, and redress requirements for agent actions.
- Added an Agentic AI Variant to all 18 sector walkthroughs, preserving the boundary between verification findings and substantive institutional judgment.
- Added three executable cross-sector archetypes: agent as content producer, delegated submitter, and verifier/orchestrator.
- Added `validate_agentic_assurance.py` to prevent documentation/scenario drift and wired it into `make validate`.

### Walkthrough portfolio
- Refined every indexed walkthrough with a common operational assurance contract covering bounded decisions, authority/delegation, revocation freshness, visible failure, correction lineage, and replay expectations.
- Added disaster-response damage assessment, legal/administrative evidence submission, industrial inspection and maintenance, and cultural-heritage/archive ingest walkthroughs with machine-readable scenario manifests.
- Added an assurance-pattern coverage matrix to make the walkthrough portfolio easier to navigate by governance problem rather than sector alone.
- Replaced hard-coded walkthrough/scenario counts in validation with discovery-based checks and index discoverability requirements, and added Mermaid walkthrough validation to `make validate`.

### Added
- Added consistent at-a-glance Mermaid governance flows to all fourteen walkthroughs.
- Added a CI validation gate that enforces walkthrough diagram coverage and basic Mermaid fence integrity.

### Added — industry adoption and CAWG implementation

- Added an industry-body decision brief, music-industry application profile, CAWG implementation playbook, and bounded pilot blueprint.
- Added an authorized music distribution walkthrough that wires CAWG validation and normalization to TRQP recognition, authorization, receipts, audit bundles, and appeal.
- Added schema-valid music-industry integration, authorization, recognition, scope-mismatch, revocation, and AI-use examples.
- Added a machine-readable pilot-readiness matrix and conformance tests.


### Fixed

- Restored the Just the Docs layout and navigation parent for the scalability, cache freshness, and high-volume deployment pages so GitHub Pages renders the theme, navigation, tables, and Mermaid diagrams correctly.
- Added repository validation for documentation front matter and navigation-parent integrity to prevent unthemed or orphaned pages from being deployed.

### Changed
- Integrated Dependabot updates for `attrs` 26.1.0, `coverage` 7.15.2, `pycparser` 3.0, `typing_extensions` 4.16.0, `pytest-cov` 7.1.0, and `actions/setup-python` v7.
- Added PyYAML to declared development and validation dependencies, fixing CI collection failures in YAML-backed governance tests.

### Added
- Added a machine-readable AI-assisted property-listing image example, governance walkthrough, decision receipt, disclosure policy, and assurance tests.

### Security and assurance

- Added a complete adversarial threat and risk documentation package with diagram-rich GitHub Pages content, machine-readable registers, scenarios, and conformance tests.

### Added

- Added a CAWG-to-TRQP integration enablement guide that defines the CAWG work programme, responsibility allocation, minimum portable signal, specification ownership, privacy posture, call sequence, conformance criteria, and definition of done.
- Added a versioned CAWG-TRQP integration-signal JSON Schema, positive and negative canonical fixtures, a machine-readable readiness matrix, and conformance tests.

### Added

- Explicit CAWG/C2PA-to-TRQP input contract documenting accepted input forms, mandatory and optional attributes, field derivation, validation, and candidate specification gaps.
- Complete API call catalogue for all six implemented HTTP operations, including request/response structures, transport errors, governance purpose, and review ownership.
- Machine-readable OpenAPI 3.1 contract, canonical API examples, recognition/gateway/error schemas, and an API contract validation gate.
- CI tests that prevent the documented operation inventory and canonical payloads from drifting from the implementation.

- GitHub Pages documentation site rebuilt on the Just the Docs theme, covering every existing document under an audience-organized navigation (Start Here, Architecture & Deployment, Implementation Guides, Assurance & Evidence, Interoperability, Walkthroughs, Governance & Policy, Releases).
- `docs/PRESENTATION_BRIEF.md`, a speaker-ready ten-minute walkthrough for external presentations.
- `.github/ISSUE_TEMPLATE/` (bug report, adoption/interoperability report) and `.github/pull_request_template.md`.
- `.github/dependabot.yml` for Python and GitHub Actions dependency updates.
- `.github/workflows/pages.yml` to build and deploy the documentation site on every push to `main`.
- `.github/workflows/pypi-publish.yml` implementing the PyPI publication step previously described in the v0.17.0 release notes but not present as a workflow file.

### Fixed

- `CITATION.cff` declared `license: Apache-2.0` while `LICENSE` is MIT; corrected to `license: MIT`.
- Added the missing `v0.17.0` changelog entry (release notes existed at `RELEASE_NOTES_v0.17.0.md` but were never reflected here).
- Removed a duplicated, out-of-order `## Unreleased` block that preceded the `# Changelog` heading.
- Refreshed `GITHUB_RELEASE_TEMPLATE.md`, which still referenced the v0.15.0 release.

## [0.19.2] - 2026-09-01

- Isolated per-decision transport, descriptor, cache and revocation evidence.
- Rejected malformed and non-finite process evidence at the typed boundary.
- Unified repository CI completion under `make validate`; added adversarial vectors and published checksum evidence.
- [Release and assets](https://github.com/sankarshanmukhopadhyay/cawg-trqp-verifier-refimpl/releases/tag/v0.19.2).

## [0.19.1] - 2026-08-20

- Added the TRQP portfolio integration contract and pinned upstream semantic/schema/assurance baselines.
- Aligned conformance evidence to repository release identity without changing verifier semantics.
- [Release](https://github.com/sankarshanmukhopadhyay/cawg-trqp-verifier-refimpl/releases/tag/v0.19.1).

## [0.19.0] - 2026-08-14

### Added
- Added expected-assertion controls, explicit semantic proposition outcomes, deterministic assertion-conflict handling, and degraded/fail-closed downgrade semantics.
- Added RAHP Toolkit CAWG/C2PA finding-to-control/test/evidence traceability as non-normative external assurance evidence.

### Fixed
- Repaired the previously malformed machine-readable `conformance/risk-to-test-map.yaml`.

## [0.18.1] - 2026-08-06

### Added
- Ten cross-sector real-life walkthroughs and machine-readable assurance scenarios.
- Repository-local `PROJECT-STATUS.yaml` and walkthrough validation gate.

### Changed
- Refreshed README for current capability, governance, validation, and adoption state.

### Fixed
- Corrected unresolved GitHub Pages navigation parents and added repository validation to CI.

### Added — scalability and governed cache semantics

- Added scale architecture, cache/freshness and high-volume deployment guidance.
- Added machine-readable cache-policy and performance-evidence schemas.
- Added reproducible library and HTTP benchmark harnesses without asserting a fixed throughput.
- Added a thread-safe cache contract, metrics and a no-op live-only adapter.

### Fixed

- Reused long-lived verifier and cache instances across HTTP requests so the standard cache-first posture is implemented at the service boundary.

### Privacy and personal-information governance

- Added a GitHub Pages-ready privacy documentation section with Mermaid data-flow, evidence-lifecycle, rights, federation, and threat diagrams.
- Added machine-readable data inventory, processing-purpose, responsibility, privacy, context, retention, and redaction artifacts.
- Added minimal receipt, replay bundle, and regulated evidence profiles.
- Made the HTTP audit endpoint default to a redacted minimal receipt and require an explicit scope for raw replay exports.
- Added privacy-control conformance tests and repository validation gates.

## v0.17.0

- Completed the previously truncated MIT `LICENSE` file.
- Expanded CI to run the full documented validation gate: examples, feed descriptors, audit bundles, replay bundles, photography-contest walkthrough, conformance-pack export, release checksums, and tests.
- Added `CONTRIBUTING.md` with the release validation checklist and evidence expectations.
- Added `CODE_OF_CONDUCT.md`.
- Added minimal Docker packaging for the HTTP verifier service.
- Documented a GitHub Actions workflow for PyPI publication on GitHub Release publication (workflow file added in Unreleased above).
- Reframed documentation into role-based reading paths in the README.
- No schema, fixture, profile, conformance-matrix, or CLI behavior changes; downstream conformance consumers do not need to update fixtures or expected results.

## v0.16.0

- Restored full validation health across schemas, feed descriptors, audit bundles, replay bundles, the photography contest walkthrough, and tests.
- Added explicit descriptor policy controls with observe, warn, and fail semantics by feed type.
- Added external assurance-suite ingestion through `conformance/assurance-suite-manifest.json` and `scripts/export_conformance_pack.py`.
- Added parser adapter contract for future binary CAWG/C2PA extraction.
- Added structured HTTP audit events for verification and audit-bundle routes.
- Added release checksum tooling and `release-assets/checksums-v0.16.0.json`.
- Refreshed signed snapshot evidence, profile-bound fixture packages, expected results, audit bundles, and replay bundles.
- Rewrote README and roadmap content for the current assurance posture.

## v0.15.0

- Hardened HTTP request handling with content-type, request-size, typed-field, and safe profile-resolution checks.
- Added safe API profile loading so HTTP callers cannot resolve arbitrary local profile paths.
- Added high-assurance fail-closed behavior for missing or invalid policy and revocation feed descriptor evidence.
- Hardened feed descriptor validation for malformed descriptors, malformed timestamps, invalid base64, and invalid Ed25519 signature lengths.
- Extended audit bundles to preserve policy, revocation, descriptor, and trust-anchor source digests for deterministic replay.
- Hardened audit replay with trusted-root path boundaries and pinned feed digest validation before use.
- Added security regression tests covering unsafe API profile references, non-JSON requests, missing descriptors, malformed descriptors, replay path boundaries, and replay digest mismatch.
- Updated roadmap, compatibility matrix, README, release readiness notes, and version metadata for the v0.15.0 release.

## v0.14.0

- Added signed feed descriptor and feed attestation schemas.
- Added signed example descriptors for policy, revocation, snapshot, and gateway route feeds.
- Added runtime feed descriptor validation and evidence export.
- Added stable freshness and descriptor reason codes.
- Added audit/replay propagation for feed descriptor evidence.
- Added descriptor validation script and conformance tests.

## v0.13.0

- add transport controls to verification profiles
- add revocation freshness controls with warn/fail semantics and delta/live expectations
- evaluate transport and revocation posture during verification runtime
- extend audit bundle replay inputs with transport metadata, revocation status, and replay contract fields
- add canonical profile-bound fixture package for cross-implementation exchange
- refresh example bundles, reproducibility artifacts, and documentation
- add tests covering transport guardrails, revocation freshness behavior, and fixture completeness

## v0.12.0

- formalize verification profiles as schema-validated JSON artifacts
- add assurance overlays to tighten enforcement semantics without adding profile sprawl
- enforce fail-open and fail-closed behavior from profile controls
- embed resolved profile objects into audit bundles and replay workflows
- add profile tests covering overlay application and degraded-policy behavior
- `RELEASE_NOTES_v0.12.0.md`

## v0.11.0

- add optional Ed25519 bundle attestation
- pin external policy and revocation feeds in replay metadata
- add deterministic reproducibility fixture and comparison tooling

## Earlier releases

See the version-specific release notes in the repository root for historical milestones.
