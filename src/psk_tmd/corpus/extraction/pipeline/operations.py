"""Guard closed PDF assertions and explicitly scoped development operations."""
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


def _operand(work, key):
    link, obs = work["links"][key], work["observations"][key]
    sid, tid = link["sample"]["target"], link["test"]["target"]
    test = work["facts"]["test"][tid]
    sample = work["samples"][sid]
    independent = link["independence"] == "EXPLICIT"
    return dict(paper_id=work["document"]["paper_id"], document_id=work["document"]["document_id"],
                document_version=work["revision"], provenance_ids=[work["anchors"][k]["region"]
                    for k in link["dependencies"]], sample_id=sid, sample_role=sample["role"],
                material_id=sample["formula"], test_id=tid, assay_id=test["assay"],
                condition_id=test["condition"], conditions=work["contexts"][tid]["fields"],
                measurement_id=key, observation_key=link["event_key"], physical_run_id=link["run"],
                independent_replicate=independent, independence_evidence=link["run"] if independent else None,
                time=link["minute"], cycle=link["cycle"], quantity_type=obs["metric"],
                signal=obs["signal"], measurement_basis=obs["basis"], normalization_basis=obs["basis"],
                value=obs["numeric"], original_displayed_value=obs["value"], original_unit=obs["unit"],
                value_origin="source_text", scope="sample", attribution="explicit", status="reported")


def _assess(work, key, spec, refs):
    action = spec.get("action")
    if action not in {"convert", "assess", "compare", "aggregate", "derive"} or not refs:
        return abstain("unsupported_request")
    rows = [_operand(work, ref) for ref in refs]
    if len({r["signal"] for r in rows}) != 1:
        return abstain("signal_mismatch")
    if action in {"aggregate", "compare"} and len({(r["test_id"], r["condition_id"]) for r in rows}) != 1:
        return abstain("incompatible_test_scope")
    if action in {"aggregate", "compare"} and (len(rows) < 2 or
            len({r["physical_run_id"] for r in rows}) != len(rows)):
        return abstain("unverified_distinct_runs")
    if action == "derive":
        parent = rows[0]
        if (len(rows) != 1 or spec.get("formula") != "concentration_removal"
                or parent["quantity_type"] not in {"concentration_ratio", "C/C0"}
                or parent["original_unit"] not in {"1", "dimensionless", "C/C0"}
                or not spec.get("assumption") or not 0 <= parent["value"] <= 1):
            return abstain("unsupported_derivation")
        check = scientific_rules.evaluate("assess", parent)
        if check["technical_compatibility"] != "SUPPORTED":
            return check
        proposal = dict(parent, measurement_id=key, quantity_type="removal_percentage",
                        original_unit="%", original_displayed_value=None, derived=True,
                        value_origin="machine", value=round(100*(1-parent["value"]), 2),
                        parent_observation_ids=refs, derivation=dict(formula_id=spec["formula"],
                        version="1", decimal_places=2, assumptions=[spec["assumption"]],
                        review_status="conditional", parent_ids=refs))
        rows.insert(0, proposal)
    return scientific_rules.evaluate(action, *rows, target_unit=spec.get("target"))


def guarded_requests(work):
    """Internal D route. Only local source IDs may enter. No cache or caller row overrides."""
    from .context import names
    from .resolution import identity

    requests = work["facts"].get("operation", {})
    results = {}
    for key, spec in requests.items():
        closure, errors, visiting, inspected = {}, [], set(), set()

        def trace(ref):
            if ref in visiting:
                errors.append("dependency_cycle")
                return
            if ref in inspected:
                return
            inspected.add(ref)
            visiting.add(ref)
            if ref in requests:
                closure[ref] = work["anchors"][ref]
                if ref != key:
                    errors.append("unvalidated_intermediate")
                for parent in names(requests[ref].get("inputs")):
                    trace(parent)
            elif ref in work["links"]:
                link = work["links"][ref]
                errors.extend(link["errors"])
                for dep in link["dependencies"]:
                    if dep not in work["anchors"]:
                        errors.append("missing_dependency")
                    else:
                        closure[dep] = work["anchors"][dep]
                if link.get("event_key"):
                    event = work["events"][link["event_key"]]
                    for member in event["members"]:
                        closure[member] = work["anchors"][member]
                    if event["relation"] in {"CONFLICTING", "INCOMPATIBLE", "UNRESOLVED"}:
                        errors.append("unresolved_event")
                obs = work["observations"][ref]
                if (obs["modality"] != "reading" or obs.get("origin") != "direct"
                        or obs["numeric"] is None):
                    errors.append("preservation_only")
            else:
                errors.append("missing_dependency")
            visiting.remove(ref)

        trace(key)
        for ref, reference in work["facts"].get("reference", {}).items():
            if reference.get("reading") in closure and ref not in work["links"]:
                closure[ref] = work["anchors"][ref]
                errors.append("unverified_reference")
        for ref, hold in work["facts"].get("hold", {}).items():
            if hold.get("target") in closure:
                closure[ref] = hold["anchor"]
        if work["problems"]:
            errors.append("unverified_document")
        if work["withheld"] or set(work["holds"]).intersection(closure):
            errors.append("existing_restriction")
        refs = names(spec.get("inputs"))
        if errors:
            guard = abstain(errors[0])
            guard["reasons"] = [dict(code=e) for e in sorted(set(errors))]
        else:
            guard = _assess(work, key, spec, refs)
        results[key] = dict(ordered_inputs=refs, closure=closure, guard=guard,
                            revision=identity(work["revision"], spec, closure, guard),
                            purpose="development", release=False)
    return results
