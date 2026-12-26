"""Local native SI records and provisional, explicitly pinned references."""
import csv
import io
import re

from .contracts import LIMITS
from ..pdf_evidence import parse_number


def csv_units(path):
    raw = path.read_bytes().decode("utf-8-sig")
    if len(raw) > LIMITS["characters"] or "\0" in raw:
        raise ValueError("CSV budget or encoding")
    lines = io.StringIO(raw, newline="").readlines()
    reader = csv.reader(lines, strict=True)
    rows, start = [], 0
    try:
        for i, fields in enumerate(reader, 1):
            if i > LIMITS["regions"] or len(fields) > 64:
                raise ValueError("CSV dimensions")
            rows.append(dict(row=i, lines=[start + 1, reader.line_num],
                             raw="".join(lines[start:reader.line_num]), fields=fields))
            start = reader.line_num
    except csv.Error as exc:
        raise ValueError("malformed CSV") from exc
    return [dict(part="sheet", regions=rows)], dict(method="csv/excel-strict", encoding="utf-8-sig")


def cells(rows):
    if not rows:
        return [], ["empty_sheet"]
    headers = rows[0]["fields"]
    if not all(headers) or len(set(headers)) != len(headers) or not headers:
        return [], ["ambiguous_headers"]
    result, issues = [], []
    for row in rows[1:]:
        fields = row["fields"]
        if len(fields) != len(headers):
            issues.append(f"ragged_row_{row['row']}")
            continue
        labels = {h: v for h, v in zip(headers, fields)
                  if h in {"Sample", "Material", "Test", "Condition", "Reference"}}
        for column, (header, value) in enumerate(zip(headers, fields), 1):
            if header in labels:
                continue
            unit = re.search(r"\(([^()]+)\)$", header)
            numeric = parse_number(value)
            if numeric is None or not unit:
                issues.append(f"review_cell_{row['row']}_{column}")
            result.append(dict(kind="csv_cell", row_ref=row["id"], column=column,
                               header_ref=rows[0]["id"], header=header, labels=labels,
                               displayed=value, numeric_value=numeric,
                               missing=value.strip() in {"", "-", "NA"},
                               unit=unit[1] if unit else None))
    return result, issues


def anchors(record, label):
    pattern = r"(?<!\w)" + re.escape(label) + r"(?!\w)"
    return [dict(region=f["id"], span=list(m.span()))
            for unit in record["units"] for f in unit["regions"]
            for m in re.finditer(pattern, f["raw"])]


def attach_supplement(reference, revisions):
    """Both the callout and the object must exist, even for a pinned attachment."""
    label = reference["label"]
    options = []
    for other in revisions:
        if other.get("role") != "supplement":
            continue
        hits = anchors(other, label)
        if hits:
            options.append(dict(revision=other["revision"], anchors=hits,
                                digest=other["supplied_digest"], name=other["name"],
                                version=other["identity"]["source_version"],
                                principal=other["request"].get("principal"),
                                status=other["status"]))
    result = dict(alternatives=options, version_equivalence="NOT_ASSESSED",
                  independence="NOT_ASSESSED", status="ABSTAINED")
    if not options:
        return dict(result, reason="supplement_or_object_unavailable", availability="NOT_AVAILABLE")
    if len(options) != 1 or len(options[0]["anchors"]) != 1:
        return dict(result, reason="ambiguous_object")
    item = options[0]
    if (item["status"] != "complete" or
            any(not reference.get(k) or reference[k] != item[k]
                for k in ("digest", "name", "version", "principal"))):
        return dict(result, reason="unverified_revision_or_owner")
    return dict(result, status="PROVISIONAL", target=item["revision"])


def link(records, attempts):
    for record in records:
        for i, ref in enumerate(record.get("request", {}).get("references", [])):
            key = f"{record['revision']}:reference:{i}"
            hits = anchors(record, ref["label"])
            if (record["role"] != "main" or len(hits) != 1 or
                    ref.get("principal") != record["supplied_digest"]):
                edge = dict(status="ABSTAINED", reason="unverified_callout")
            else:
                edge = attach_supplement(ref, records)
            ok = edge["status"] == "PROVISIONAL"
            record["tasks"].append(dict(key=key, reader="reference", callout=hits,
                                        reference=ref, edge=edge,
                                        detection="candidates_present" if ok else "unknown",
                                        review_required=not ok,
                                        terminal="complete" if ok else "abstained"))
            attempts.append(dict(stage="reference", key=key, action=edge["status"]))
            if not ok and record["status"] == "complete":
                record["status"] = "partial"
