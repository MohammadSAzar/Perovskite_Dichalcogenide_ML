"""Independent contract fixtures; no scientific snapshot mutation or inference."""
import copy
import hashlib
import json
from pathlib import Path

import pytest
from pydantic import ValidationError

from psk_tmd.corpus.extraction.evidence import (
    EvidenceObservation, validate_evidence_collection,
)


def observation():
    return dict(
        observation_id="OBS-1",
        source=dict(paper_id="P1", document_id="D1", document_version="publisher",
                    pdf_path="source.pdf", pdf_sha256="a" * 64, pdf_file_page=10,
                    section=None, table_id="Table 2", figure_id=None, panel_id=None,
                    caption_reference="Table 2 caption", footnote_references=[],
                    source_description="LM-3 / MB / K row"),
        evidence_kind="reported_numeric", modality="table",
        original_displayed_value="0.0281", original_unit="min−1", numeric_value=.0281,
        metric_type="apparent_rate_constant", measurement_basis="author fitted k",
        row_label="LM-3", column_header_path=["MB", "K"], original_sample_label="LM-3",
        candidate_links=[], extraction_method="manual_source_check",
        precision_description="4 decimal places as printed", uncertainty_description=None,
        review_status="SOURCE_CHECKED", missingness=[], conflicts=[], graph_reading=None,
        parent_observation_ids=[], derivation_reference=None,
    )


def test_roundtrip_preserves_original_strings_and_grouped_headers():
    raw = observation()
    before = copy.deepcopy(raw)
    model = EvidenceObservation.model_validate(raw)
    restored = EvidenceObservation.model_validate_json(model.model_dump_json())
    assert restored == model
    assert raw == before
    assert restored.original_unit == "min−1"
    assert restored.column_header_path == ["MB", "K"]


@pytest.mark.parametrize("value", [float("nan"), float("inf"), True, "0.2"])
def test_numeric_parser_does_not_silently_accept_non_numbers(value):
    raw = observation(); raw["numeric_value"] = value
    with pytest.raises(ValidationError):
        EvidenceObservation.model_validate(raw)


def test_missing_is_not_zero():
    raw = observation(); raw["numeric_value"] = 0.0
    assert EvidenceObservation.model_validate(raw).numeric_value == 0.0
    raw["numeric_value"] = None
    with pytest.raises(ValidationError):
        EvidenceObservation.model_validate(raw)
    raw["missingness"] = ["numeric_value"]
    assert EvidenceObservation.model_validate(raw).numeric_value is None


@pytest.mark.parametrize("change", [
    {"conflicts": ["table versus text"]},
    {"evidence_kind": "figure_label_numeric"},
    {"evidence_kind": "unresolved_source_assertion"},
    {"ChargeTransferClass": "type_ii"},
])
def test_conflict_modality_and_label_safeguards(change):
    raw = observation(); raw.update(change)
    with pytest.raises(ValidationError):
        EvidenceObservation.model_validate(raw)


def test_collection_duplicate_missing_parent_and_cycle():
    one = EvidenceObservation.model_validate(observation())
    with pytest.raises(ValueError, match="duplicate"):
        validate_evidence_collection([one, one])
    raw = observation()
    raw.update(observation_id="OBS-2", evidence_kind="derived_calculation",
               modality="calculation", review_status="REVIEW_REQUIRED",
               parent_observation_ids=["OBS-1"], derivation_reference="future formula registry")
    two = EvidenceObservation.model_validate(raw)
    validate_evidence_collection([one, two])
    with pytest.raises(ValueError, match="missing parent"):
        validate_evidence_collection([two])
    raw["parent_observation_ids"] = ["OBS-2"]
    with pytest.raises(ValueError, match="cyclic"):
        validate_evidence_collection([EvidenceObservation.model_validate(raw)])


def test_contract_does_not_approve_derivations():
    raw = observation()
    raw.update(evidence_kind="derived_calculation", modality="calculation",
               parent_observation_ids=["parent"], derivation_reference="1-ratio")
    with pytest.raises(ValidationError, match="not implemented"):
        EvidenceObservation.model_validate(raw)


def test_contract_schema_is_machine_readable():
    schema = EvidenceObservation.model_json_schema()
    assert "SourceLocation" in schema["$defs"]
    assert schema["additionalProperties"] is False
    assert schema["properties"]["schema_version"]["const"] == "scientific_evidence/0.1"


ROOT = Path(__file__).parents[3]
BENCH = ROOT / 'docs/codex/scientific_extraction_reliability/v0_1'


def test_committed_schema_matches_contract():
    assert json.loads((BENCH / 'evidence.schema.json').read_text(encoding='utf8')) == EvidenceObservation.model_json_schema()


def test_benchmark_independent_table_values_and_unresolved_items():
    b = json.loads((BENCH / 'benchmark_cases.json').read_text(encoding='utf8'))
    ids = [x['case_id'] for x in b['cases'] + b['review_cases']]
    assert len(ids) == len(set(ids)) == 96
    table2 = [x for x in b['cases'] if x['source_location'] == 'Table 2']
    assert len(table2) == 45
    # Independent source-page transcription, not an extractor-generated oracle.
    lm3 = [x['expected_numeric_value'] for x in table2 if x['row_label'].startswith('LM-3')]
    assert lm3 == [96, .0281, .9959, 95, .0258, .9914, 99, .0361, .9982]
    toc = [x['expected_numeric_value'] for x in b['cases']
           if x['source_location'] == 'Table 4' and x['column_label'] in {'Initial TOC', 'Final TOC'}]
    assert toc == [15.53, .071, 26.01, .121, 19.07, .180, 2593, 2053]
    assert sum(x['accepted_json_path_resolves'] for x in b['cases']) == 81
    assert all(not x['permits_automatic_measurement_creation'] for x in b['cases'])
    assert all(x['expected_result'] == 'REVIEW_REQUIRED' for x in b['review_cases'])
    assert not any(x['column_label'] == 'Derived TOC reduction feasibility' for x in b['cases'])


def test_benchmark_json_references_and_protected_sources_when_available():
    manifest = json.loads((BENCH / 'source_manifest.json').read_text(encoding='utf8'))
    missing = [p for p in manifest['protected_sha256'] if not (ROOT / p).is_file()]
    if missing:
        pytest.skip('Local protected scientific sources are not distributed with code')
    for name, expected in manifest['protected_sha256'].items():
        # Historical code provenance is retained in the manifest. Only this
        # explicitly authorized evolving implementation is exempt from equality.
        if name == 'scripts/validate_scientific_extraction.py':
            continue
        assert hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == expected, name
    b = json.loads((BENCH / 'benchmark_cases.json').read_text(encoding='utf8'))
    for item in b['cases']:
        if not item['accepted_json_path_resolves']:
            continue
        name, pointer = item['accepted_json_path'].split('#', 1)
        value = json.loads((ROOT / name).read_text(encoding='utf8'))
        for part in pointer.strip('/').split('/'):
            part = part.replace('~1', '/').replace('~0', '~')
            value = value[int(part)] if isinstance(value, list) else value[part]
