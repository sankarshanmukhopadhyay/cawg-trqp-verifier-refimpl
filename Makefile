.PHONY: validate flagship-check

# Authoritative repository completion gate. CI MUST invoke this target rather
# than maintain an independent validator list. Release-only checksum material
# is generated and verified by the release workflow after this gate passes.
validate:
	python scripts/validate_publication.py
	python scripts/validate_repository.py
	python scripts/validate_presentation_v4.py
	python scripts/validate_portfolio_contract.py
	python scripts/validate_api_contract.py
	python scripts/validate_examples.py
	python scripts/validate_walkthrough_examples.py
	python scripts/validate_walkthrough_diagrams.py
	python scripts/validate_walkthrough_quality.py
	python scripts/validate_agentic_assurance.py
	python scripts/validate_delegated_creator_traceability.py
	python scripts/validate_adoption_journeys.py
	python scripts/validate_learning_paths.py
	python scripts/validate_feed_descriptors.py
	python scripts/validate_adversarial_vectors.py
	python scripts/validate_audit_bundle.py examples/exported_audit_bundle.signed.json --trust-anchors data/trust_anchors.json
	# The signed v1.3.0 archive records a future-issued feed. Preserve the archive;
	# require the known freshness mismatch instead of claiming successful replay.
	python scripts/validate_legacy_replay_freshness.py
	python scripts/validate_photography_contest_example.py
	python scripts/export_conformance_pack.py --check
	pytest -q tests/test_experimental_delegated_creator.py tests/test_taskforce_five_worlds.py tests/test_experimental_assertion_order.py tests/test_taskforce_assurance_boundary.py tests/test_taskforce_demo_cli.py tests/test_experimental_delegation_signature.py tests/test_taskforce_report_schema.py
	pytest -q tests/test_taskforce_session2_scenarios.py tests/test_enterprise_binding_assurance.py
	pytest -q tests/test_experimental_consent_assurance.py tests/test_experimental_consent_temporal.py tests/test_taskforce_consent_scenarios.py
	pytest -q tests/test_taskforce_consent_traceability.py
	pytest -q tests/test_external_c2pa_validation.py
	pytest -q tests/test_experimental_two_party_delegation.py tests/test_taskforce_wave1_assessment.py tests/test_experimental_taskforce_source_evidence.py tests/test_taskforce_operation_report_schema.py tests/test_taskforce_wave1_demo_cli.py tests/test_taskforce_multi_recipient_isolation.py tests/test_taskforce_session5_6_traceability.py
	pytest -q tests/test_taskforce_two_edge_chain.py
	pytest -q

flagship-check:
	python scripts/validate_repository.py
	python scripts/validate_portfolio_contract.py
