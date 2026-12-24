"""Only closed, source-supported PDF assertions can request technical conversion."""
import pymupdf

from ..evidence import CandidateLink, EvidenceObservation, SourceLocation
from .. import scientific_rules
from .contracts import digest, register
from .store import encode
from .text import bind_explicit, read_text


def abstain(reason):
    return dict(technical_compatibility="RESTRICTED", reasons=[dict(code=reason)],
                quantitative_use="NO_RELEASE_GRANTED", ml_eligible=False, publication=False)


def request_operation(op, refs, purpose):
    slot, doc, region, candidate, binding = refs
    if (op, purpose) != ("convert", "development"):
        return abstain("unsupported_request")
    if "nodes" in region:
        return abstain("native_xml_companion_only")
    revision = digest(encode(doc.model_dump(mode="json")))
    if (register(slot) != doc or not doc.local_path.endswith(".pdf")
            or not region["id"].startswith(f"{revision}:{region['page']}:")
            or candidate["id"] != region["id"] + ":1"):
        return abstain("foreign_evidence")
    with pymupdf.open(stream=slot.data, filetype="pdf") as source_pdf:
        page = region["page"]
        if not 1 <= page <= source_pdf.page_count:
            return abstain("page_mismatch")
        blocks = source_pdf[page - 1].get_text("blocks")
        index = region["block"] - 1
        if not 0 <= index < len(blocks):
            return abstain("block_mismatch")
        block = blocks[index]
        if block[4] != region["raw"] or list(block[:4]) != region["bbox"]:
            return abstain("fragment_mismatch")
    if read_text(dict(raw=region["raw"])) != [
            {k: v for k, v in candidate.items() if k != "id"}]:
        return abstain("candidate_mismatch")
    if binding != bind_explicit(candidate, region) or binding["status"] != "RESOLVED":
        return abstain(binding.get("reason", "binding_mismatch"))
    fields = binding["fields"]
    subject = region["id"]
    key = candidate["id"]
    links = [CandidateLink(entity_type=k, entity_id=fields[k],
                           status="source_supported", evidence_reference=subject)
             for k in ("sample", "test", "condition")]
    source = SourceLocation(
        paper_id=doc.paper_id, document_id=doc.document_id,
        document_version=doc.source_version, pdf_path=doc.local_path,
        pdf_sha256=doc.sha256, pdf_file_page=region["page"], section=None,
        table_id=None, figure_id=None, panel_id=None, caption_reference=None,
        footnote_references=[], source_description=subject)
    basis = {"Absolute": "absolute", "Mass-normalized": "mass",
             "Area-normalized": "area"}.get(fields["basis"])
    error = fields["error"]
    evidence = EvidenceObservation(
        observation_id=key, source=source, evidence_kind="reported_numeric", modality="text",
        original_displayed_value=fields["value"], numeric_value=float(fields["value"]),
        original_unit=fields["unit"], metric_type="H2_evolution_rate",
        measurement_basis=fields["basis"], row_label=None, column_header_path=[],
        original_sample_label=fields["sample"], candidate_links=links,
        extraction_method="synthetic_native_block", precision_description=fields["value"],
        uncertainty_description=candidate["displayed"] if error else None,
        review_status="UNREVIEWED", missingness=[] if basis else ["normalization_basis"],
        conflicts=[], graph_reading=None, parent_observation_ids=[], derivation_reference=None)
    # Technical replay of the exact printed tokens only. No scientific approval.
    start, end = candidate["normalized_span"]
    if (region["normalized"][start:end] != candidate["displayed"]
            or " ".join(region["raw"].split()) != region["normalized"].strip()):
        return abstain("fragment_mismatch")
    evidence = evidence.model_copy(update={"review_status": "SOURCE_CHECKED"})
    conditions = {k: float(fields[k]) for k in (
        "reaction_min", "irradiation_min", "irradiance_mW_cm2", "temperature_C",
        "pH", "liquid_mL", "catalyst_mg")}
    conditions.update(regime=fields["regime"], spectrum=fields["spectrum"],
                      objective="hydrogen_evolution", product="H2", analyte="H2", additives=[])
    context = dict(material_id=fields["material"], assay_id=fields["assay"],
                   provenance_ids=[subject], sample_role=fields["role"],
                   attribution="explicit", scope="sample", normalization_basis=basis,
                   conditions=conditions, status="reported", value_origin="source_text")
    if error:
        context["uncertainty"] = dict(type=fields["kind"], plus_minus=float(error),
                                      unit=fields["unit"])
    if slot.withheld:
        context["quantitative_use"] = "WITHHELD"
    return scientific_rules.evaluate_evidence(
        op, [evidence], {key: context}, target_unit="µmol/h")
