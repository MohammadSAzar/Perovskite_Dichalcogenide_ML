"""Offline document identity, independent of bibliographic or scientific labels."""

from pathlib import PureWindowsPath
import re
from typing import Literal

from pydantic import BaseModel, ConfigDict, field_validator, model_validator


class DocumentIdentity(BaseModel):
    """A local copy with an explicitly supplied, persistent identifier.

    Allocate document_id once and retain it across path changes; never derive it
    from a DOI or filename. Different copies may reference the same paper_id.
    Registry-wide uniqueness, paper existence and byte/hash verification belong
    to ingestion, not this record validator. No file or network access occurs.

    source_version records the actual version/source (including SSRN copies);
    it does not establish publication, peer review, eligibility or confidence.
    An unresolved DOI does not prevent later screening or extraction.
    """

    model_config = ConfigDict(extra="forbid", frozen=True)

    document_id: str
    paper_id: str | None = None
    local_path: str
    sha256: str
    source_version: str
    confirmed_doi: str | None = None
    doi_status: Literal[
        "unresolved", "verified_from_document", "corroborated_by_local_metadata"
    ] = "unresolved"
    identity_evidence: str
    notes: str | None = None

    @field_validator(
        "document_id", "paper_id", "source_version", "identity_evidence", "notes"
    )
    @classmethod
    def nonblank(cls, value: str | None) -> str | None:
        if value is not None and not value.strip():
            raise ValueError("Identity fields must not be blank")
        return value

    @field_validator("local_path")
    @classmethod
    def relative_path(cls, value: str) -> str:
        # Check Windows as well as POSIX syntax irrespective of execution host.
        path = PureWindowsPath(value)
        if (
            not value.strip() or value.strip() == "." or path.drive or path.root
            or ".." in path.parts or ":" in value or "\x00" in value
        ):
            raise ValueError("local_path must be a relative document path without traversal")
        return value

    @field_validator("sha256")
    @classmethod
    def valid_hash(cls, value: str) -> str:
        if not re.fullmatch(r"[0-9a-fA-F]{64}", value):
            raise ValueError("sha256 must contain exactly 64 hexadecimal characters")
        return value

    @field_validator("confirmed_doi")
    @classmethod
    def valid_doi(cls, value: str | None) -> str | None:
        # Syntax only: no filename inference, resolution, or punctuation rewriting.
        if value is not None and not re.fullmatch(r"10\.\d{4,9}/\S+", value):
            raise ValueError("Supply the supported DOI itself, without URL prefix or whitespace")
        return value

    @model_validator(mode="after")
    def consistent_association(self) -> "DocumentIdentity":
        if (self.doi_status == "unresolved") != (self.confirmed_doi is None):
            raise ValueError("Unresolved associations require null DOI; supported statuses require DOI")
        return self
