"""Native fragments and intentionally narrow, whole-assertion attribution."""
from collections import Counter
import re
from xml.etree import ElementTree as ET

import pymupdf

from ...documents.pdf_text import extract_pdf_text
from ...documents.xml_text import extract_xml_text
from ..passages import select_relevant_passages
from .contracts import LIMITS


def xml_nodes(node, path):
    if node.text:
        yield path, node.get("id"), "text", node.text
    counts = Counter()
    for child in node:
        counts[child.tag] += 1
        child_path = f"{path}/{child.tag}[{counts[child.tag]}]"
        yield from xml_nodes(child, child_path)
        if child.tail:
            yield child_path, child.get("id"), "tail", child.tail


def discover(path):
    """Return bounded native units. Passage hits are diagnostics, never filters."""
    units = []
    if path.suffix == ".pdf":
        with pymupdf.open(path) as doc:
            if not doc.is_pdf or doc.page_count > LIMITS["pages"]:
                raise ValueError("invalid PDF or page budget")
            for number, page in enumerate(doc, 1):
                blocks = [dict(page=number, block=i, bbox=list(b[:4]), raw=b[4])
                          for i, b in enumerate(page.get_text("blocks"), 1) if b[6] == 0]
                # Preserve independent paragraphs. Never join across columns.
                blocks.sort(key=lambda b: (b["bbox"][1], b["bbox"][0], b["block"]))
                units.append(dict(page=number, regions=blocks))
        reader = extract_pdf_text
    elif path.suffix == ".xml":
        raw = path.read_bytes()
        if b"<!DOCTYPE" in raw.upper() or b"\0" in raw:
            raise ValueError("unsupported XML encoding or DTD")
        root = ET.fromstring(raw)
        parts, offset = [], 0
        for key, node_id, selector, value in xml_nodes(root, f"/{root.tag}[1]"):
            parts.append(dict(path=key, node_id=node_id, selector=selector,
                              span=[offset, offset + len(value)], text=value))
            offset += len(value)
        units.append(dict(part="document", regions=[dict(
            nodes=parts, raw="".join(p["text"] for p in parts))] if parts else []))
        reader = extract_xml_text
    else:
        return [], {"unsupported": path.suffix}
    regions = [r for unit in units for r in unit["regions"]]
    if (len(regions) > LIMITS["regions"] or
            sum(len(r["raw"]) for r in regions) > LIMITS["characters"]):
        raise ValueError("native text budget")
    document = reader(path)
    return units, dict(method=document.extraction_method, sections=len(document.sections),
                       passages=len(select_relevant_passages(document)))


NUMBER = r"\d{1,8}(?:\.\d{1,8})?"
RATE = re.compile(
    rf"(?P<value>{NUMBER})(?:\s*±\s*(?P<error>{NUMBER})(?:\s+(?P<kind>SD|SE))?)?"
    r"\s+(?P<unit>[µa-zA-Z]+(?:/[a-zA-Z0-9]+)*)"
)
CLAIM = re.compile(
    r"Sample (?P<sample>[A-Za-z0-9-]+) \((?P<role>composite|control) "
    r"(?P<material>[A-Za-z0-9/]+)\), test (?P<test>[\w-]+), "
    r"condition (?P<condition>[\w-]+), assay (?P<assay>[\w-]+): "
    r"(?P<regime>photocatalytic) H2 evolution, "
    rf"reaction (?P<reaction_min>{NUMBER}) min, irradiation (?P<irradiation_min>{NUMBER}) min, "
    rf"(?P<spectrum>visible|UV) light (?P<irradiance_mW_cm2>{NUMBER}) mW/cm2, "
    rf"(?P<temperature_C>{NUMBER}) C, pH (?P<pH>{NUMBER}), solution (?P<liquid_mL>{NUMBER}) mL, "
    rf"catalyst (?P<catalyst_mg>{NUMBER}) mg, no additives\. "
    r"(?:(?P<basis>Absolute|Mass-normalized|Area-normalized) )?H2 production rate: "
    + RATE.pattern + r"\.?"
)


def read_text(region):
    raw = region["raw"]
    # Preserve exact raw spans. The reversible map includes collapsed whitespace.
    tokens = list(re.finditer(r"\S+|\s+", raw))
    text = "".join(" " if t.group().isspace() else t.group() for t in tokens)
    offsets = [(t.start(), t.end()) for t in tokens if t.group().isspace()]
    region.update(normalized=text, whitespace_spans=offsets)
    matches = list(RATE.finditer(text))
    # A reported duration or volume is context, not an H2 rate.
    candidates = [m for m in matches if "mol" in m["unit"] or
                  text[:m.start()].rstrip().endswith("rate:")]
    result = []
    for m in candidates:
        result.append(dict(**m.groupdict(), normalized_span=list(m.span()),
                           displayed=m.group(), sample_mentions=re.findall(
                               r"\b[Ss]ample ([\w-]+)", text)))
    if not result and re.search(r"\b(?:rate|mmol|µmol|sample|instead|incorrect|not)\b", text, re.I):
        result.append(dict(displayed=raw, value=None, unit=None, sample_mentions=[]))
    return result


def native_mentions(fragment):
    """Local, reversible token candidates. No sample ownership from proximity."""
    raw = fragment["raw"]
    tokens = []
    for role, pattern in (
        ("formula", r"\b(?:[A-Z][a-z]?\d*){2,}(?:/(?:[A-Z][a-z]?\d*)+)*\b"),
        ("sample", r"\b(?:[Ss]ample\s+[\w-]+|[A-Z]+-\d+)\b"),
        ("qualifier", r"\b(?:not|never|control|approximately|instead)\b"),
        ("reference", r"\b(?:Table|Fig\.?|Figure)\s+S?\d+[a-z]?\b"),
    ):
        for match in re.finditer(pattern, raw):
            tokens.append(dict(role=role, span=list(match.span()), raw=match.group()))
    fragment["mentions"] = tokens
    result = read_text(fragment)
    bounds = [0] + [m.end() for m in re.finditer(r"\s+|\S", raw)]
    for item in result:
        if "normalized_span" in item:
            a, b = item["normalized_span"]
            item.update(raw_span=[bounds[a], bounds[b]], original=raw[bounds[a]:bounds[b]])
            if (re.search(r"[.\d+-]$", fragment["normalized"][:a])
                    or re.match(r"[A-Za-z0-9/^⁻+-]", fragment["normalized"][b:])):
                item.update(value=None, unit=None, review=["ambiguous_expression"])
        if any(t["role"] == "qualifier" for t in tokens) or len(item["sample_mentions"]) > 1:
            item.setdefault("review", []).append("qualified_or_ambiguous_owner")
    return result


def bind_explicit(candidate, anchors):
    """Return only explicit fields from one closed grammar, never nearest mentions."""
    text = anchors["normalized"]
    match = CLAIM.fullmatch(text.strip())
    if not match:
        reason = "unsupported_or_incomplete_context"
        if re.search(r"\b(no improvement|not|never)\b", text, re.I):
            reason = "negated_assertion"
        elif len(candidate["sample_mentions"]) > 1:
            reason = "ambiguous_sample"
        elif not candidate["sample_mentions"]:
            reason = "missing_sample"
        return dict(status="ABSTAINED", reason=reason)
    if any(match[k] != candidate[k] for k in ("value", "unit", "error", "kind")):
        return dict(status="ABSTAINED", reason="candidate_mismatch")
    fields = match.groupdict()
    return dict(status="RESOLVED", fields=fields,
                spans={k: list(match.span(k)) for k, v in fields.items() if v is not None},
                coordinate_system="normalized.strip()")
