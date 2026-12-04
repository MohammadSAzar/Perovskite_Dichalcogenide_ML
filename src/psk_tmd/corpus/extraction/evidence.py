"""Additive source-evidence contract v0.1; never a scientific approval engine.

These objects are intermediate observations, not accepted Sample/Test/Measurement
records. No adapter publishes them to historical snapshots or assigns ML labels.
"""
from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator


class EvidenceModel(BaseModel):
    model_config = ConfigDict(extra="forbid", allow_inf_nan=False)


class SourceLocation(EvidenceModel):
    paper_id: str = Field(min_length=1)
    document_id: str = Field(min_length=1)
    document_version: str = Field(min_length=1)
    pdf_path: str = Field(min_length=1)
    pdf_sha256: str = Field(pattern=r"^[0-9a-f]{64}$")
    pdf_file_page: int = Field(strict=True, ge=1)
    section: str | None
    table_id: str | None
    figure_id: str | None
    panel_id: str | None
    caption_reference: str | None
    footnote_references: list[str]
    source_description: str = Field(min_length=1)


class CandidateLink(EvidenceModel):
    entity_type: Literal["sample", "test", "condition"]
    entity_id: str = Field(min_length=1)
    status: Literal["candidate", "source_supported", "conflicting"]
    evidence_reference: str = Field(min_length=1)
    # Candidate links are not foreign keys into a new scientific master.


class AxisCalibration(EvidenceModel):
    metric: str = Field(min_length=1)
    original_unit: str | None
    scale: Literal["linear", "logarithmic", "unknown"]
    # Pixel/image coordinates, not PDF points; image identity is stored below.
    pixel_reference_points: tuple[float, float] | None
    value_reference_points: tuple[float, float] | None
    displayed_limits: tuple[float, float] | None


class GraphReading(EvidenceModel):
    image_sha256: str = Field(pattern=r"^[0-9a-f]{64}$")
    render_description: str = Field(min_length=1)
    x_axis: AxisCalibration
    y_axis: AxisCalibration
    series_label: str | None
    series_identity_evidence: str | None
    point_pixels: tuple[float, float] | None
    error_bars: Literal["present", "absent", "not_assessable"]
    uncertainty_description: str = Field(min_length=1)


class EvidenceObservation(EvidenceModel):
    schema_version: Literal["scientific_evidence/0.1"] = "scientific_evidence/0.1"
    observation_id: str = Field(min_length=1)
    source: SourceLocation
    evidence_kind: Literal[
        "reported_numeric", "figure_label_numeric", "graph_digitized_estimate",
        "derived_calculation", "unresolved_source_assertion",
    ]
    modality: Literal["table", "text", "printed_figure_label", "plotted_point", "calculation"]
    # Null is missing; zero remains zero. Displayed strings are never normalized.
    original_displayed_value: str | None
    original_unit: str | None
    numeric_value: float | None = Field(strict=True)
    metric_type: str | None
    measurement_basis: str | None
    row_label: str | None
    column_header_path: list[str]
    original_sample_label: str | None
    candidate_links: list[CandidateLink]
    extraction_method: str = Field(min_length=1)
    precision_description: str | None
    uncertainty_description: str | None
    review_status: Literal["UNREVIEWED", "REVIEW_REQUIRED", "SOURCE_CHECKED"]
    missingness: list[str]
    conflicts: list[str]
    graph_reading: GraphReading | None
    parent_observation_ids: list[str]
    # Formula validation is a separate milestone. A string is not proof of a
    # scientifically valid derivation, so derived records remain review-required.
    derivation_reference: str | None

    @model_validator(mode="after")
    def preserve_evidence_distinctions(self):
        if self.modality == "table" and not self.source.table_id:
            raise ValueError("table evidence requires a table identifier")
        if self.modality in {"printed_figure_label", "plotted_point"} and not self.source.figure_id:
            raise ValueError("figure evidence requires a figure identifier")
        if self.evidence_kind == "figure_label_numeric" and self.modality != "printed_figure_label":
            raise ValueError("printed figure labels must retain their modality")
        if self.evidence_kind == "reported_numeric":
            if self.modality not in {"table", "text"} or self.original_displayed_value is None:
                raise ValueError("reported numbers require original table/text wording")
        if self.evidence_kind == "graph_digitized_estimate":
            if self.modality != "plotted_point" or self.graph_reading is None:
                raise ValueError("digitized estimates require graph-reading provenance")
            if self.original_displayed_value is not None:
                raise ValueError("a digitized number is not an originally printed value")
            if not self.precision_description or not self.uncertainty_description:
                raise ValueError("digitized estimates require precision and uncertainty")
            g = self.graph_reading
            incomplete = not g.series_identity_evidence or g.point_pixels is None
            for axis in (g.x_axis, g.y_axis):
                incomplete |= (axis.scale != "linear" or axis.original_unit is None
                               or axis.pixel_reference_points is None
                               or axis.value_reference_points is None
                               or axis.displayed_limits is None)
            if incomplete and self.review_status != "REVIEW_REQUIRED":
                raise ValueError("unassessable graph calibration requires review")
        if self.evidence_kind == "derived_calculation":
            if self.modality != "calculation" or not self.parent_observation_ids or not self.derivation_reference:
                raise ValueError("derivations require traceable parents and a method reference")
            if self.review_status != "REVIEW_REQUIRED":
                raise ValueError("derivation validation is not implemented by this contract")
        if self.numeric_value is None and "numeric_value" not in self.missingness:
            raise ValueError("missing numeric value needs an explicit missingness entry")
        if self.original_unit is None and "original_unit" not in self.missingness:
            raise ValueError("unreported units require explicit missingness")
        if self.conflicts and self.review_status != "REVIEW_REQUIRED":
            raise ValueError("source conflicts remain review-required")
        if self.evidence_kind == "unresolved_source_assertion" and self.review_status != "REVIEW_REQUIRED":
            raise ValueError("unresolved assertions remain review-required")
        return self


def validate_evidence_collection(observations: list[EvidenceObservation]) -> None:
    """Check identity/parent closure, not scientific validity or approval."""
    indexed = {o.observation_id: o for o in observations}
    if len(indexed) != len(observations):
        raise ValueError("duplicate observation IDs")
    visiting, visited = set(), set()

    def visit(key):
        if key in visiting:
            raise ValueError("cyclic derivation references")
        if key in visited:
            return
        visiting.add(key)
        child = indexed[key]
        for parent_key in child.parent_observation_ids:
            if parent_key not in indexed:
                raise ValueError("missing parent observation: " + parent_key)
            parent = indexed[parent_key]
            if parent.source.paper_id != child.source.paper_id:
                raise ValueError("cross-paper derivation requires separate scientific review")
            visit(parent_key)
        visiting.remove(key)
        visited.add(key)

    for key in indexed:
        visit(key)
