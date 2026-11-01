"""Synthetic contract checks; no PDFs, providers or corpus records are accessed."""

import pytest
from pydantic import ValidationError

from psk_tmd.common.models import PaperRecord
from psk_tmd.corpus.documents.document import DocumentTextResult
from psk_tmd.corpus.documents.identity import DocumentIdentity


def record(**changes):
    fields = dict(
        document_id="DOC-0001", local_path="data/raw/synthetic.pdf",
        sha256="a" * 64, source_version="publisher PDF",
        identity_evidence="Synthetic publisher wrapper, page 1",
        confirmed_doi="10.1234/example.1", doi_status="verified_from_document",
    )
    fields.update(changes)
    return DocumentIdentity(**fields)


def test_publisher_verified_and_roundtrip():
    doc = record(paper_id="PAP-0001")
    assert DocumentIdentity.model_validate_json(doc.model_dump_json()) == doc
    assert doc.confirmed_doi == "10.1234/example.1"


def test_ssrn_corroborated_has_same_contract():
    doc = record(source_version="SSRN manuscript copy; version as supplied",
                 doi_status="corroborated_by_local_metadata",
                 identity_evidence="Synthetic local bibliography: matching title and authors")
    assert doc.doi_status == "corroborated_by_local_metadata"
    assert "eligibility" not in doc.model_dump()


def test_unresolved_document_remains_valid_without_paper():
    doc = record(confirmed_doi=None, doi_status="unresolved",
                 notes="No authoritative DOI association established")
    assert doc.paper_id is None
    assert doc.confirmed_doi is None


def test_filename_never_supplies_doi():
    doc = record(local_path="data/raw/10.1234.part.one.two.pdf",
                 confirmed_doi=None, doi_status="unresolved")
    assert doc.confirmed_doi is None
    verified = record(local_path=doc.local_path, confirmed_doi="10.1234/part.one/two")
    assert verified.confirmed_doi == "10.1234/part.one/two"


def test_exact_doi_punctuation_and_case_preserved():
    doi = "10.1234/Ab-C.12/part(3);X"
    assert record(confirmed_doi=doi).confirmed_doi == doi


@pytest.mark.parametrize("value", ["", "a" * 63, "g" * 64, "a" * 65])
def test_invalid_hash(value):
    with pytest.raises(ValidationError):
        record(sha256=value)


@pytest.mark.parametrize("field", ["document_id", "local_path", "sha256", "source_version", "identity_evidence"])
def test_required_identity_fields(field):
    fields = record().model_dump()
    del fields[field]
    with pytest.raises(ValidationError):
        DocumentIdentity(**fields)


@pytest.mark.parametrize("field", ["document_id", "paper_id", "source_version", "identity_evidence"])
def test_blank_identity_fields(field):
    with pytest.raises(ValidationError):
        record(**{field: "  "})


@pytest.mark.parametrize("path", ["/absolute.pdf", "C:\\file.pdf", "C:file.pdf", "../file.pdf", "data/../file.pdf", ".", ""])
def test_reject_nonrelative_or_traversal_paths(path):
    with pytest.raises(ValidationError):
        record(local_path=path)


@pytest.mark.parametrize("changes", [
    {"confirmed_doi": None}, {"doi_status": "unresolved"},
    {"confirmed_doi": "10.1234.filename.only"},
    {"confirmed_doi": "https://doi.org/10.1234/test"},
    {"doi_status": "guessed_from_filename"},
])
def test_invalid_associations(changes):
    with pytest.raises(ValidationError):
        record(**changes)


def test_different_copies_of_same_paper_and_stable_id():
    first = record(paper_id="PAP-0001")
    second = record(document_id="DOC-0002", paper_id=first.paper_id,
                    local_path="data/raw/manuscript.pdf", sha256="b" * 64,
                    source_version="accepted manuscript")
    assert first.document_id != second.document_id
    assert first.confirmed_doi == second.confirmed_doi
    moved = first.model_dump()
    moved["local_path"] = "data/raw/renamed.pdf"
    assert DocumentIdentity(**moved).document_id == first.document_id


def test_existing_models_need_no_document_fields():
    paper = PaperRecord(paper_id="PAP-0001", title="Synthetic paper", year=2020)
    text = DocumentTextResult(full_text="", page_count=0, source_format="pdf",
                              extraction_method="synthetic")
    before = paper.model_dump()
    record(paper_id=paper.paper_id)
    assert paper.model_dump() == before
    assert paper.doi is None
    assert text.pages == []
