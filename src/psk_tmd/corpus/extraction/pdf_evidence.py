"""Review-assisted PDF evidence, not an automatic measurement publisher.

Table bands and figure calibration are explicit caller-supplied metadata. Raw
text, geometry and unresolved cases are returned alongside the unchanged v0.1
EvidenceObservation contract. No DOI-specific values or layouts live here.
"""
from __future__ import annotations

import hashlib
import math
import re
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path

import pymupdf

from .evidence import EvidenceObservation, GraphReading, SourceLocation


@dataclass
class ExtractionResult:
    observations: list[EvidenceObservation] = field(default_factory=list)
    regions: list[dict] = field(default_factory=list)
    reviews: list[str] = field(default_factory=list)

    def as_dict(self):
        needs_review=self.reviews or any(o.review_status=='REVIEW_REQUIRED' for o in self.observations)
        return dict(status="REVIEW_REQUIRED" if needs_review else "CANDIDATES_EXTRACTED",
                    observations=[x.model_dump(mode="json") for x in self.observations],
                    regions=self.regions, reviews=self.reviews,
                    scientific_approval=False, publishes_measurements=False)


def normalized(text):
    """For matching only: never replace the saved source text."""
    return " ".join(unicodedata.normalize("NFKC", text).split())


def parse_number(displayed):
    """One complete number; no guessing lists, decimal commas or unknown signs."""
    if not isinstance(displayed, str):
        return None
    text = normalized(displayed).replace("−", "-")
    scalar = r"[+-]?(?:\d+(?:\.\d*)?|\.\d+)"
    if re.fullmatch(scalar + r"(?:[eE][+-]?\d+)?", text):
        value = float(text)
    else:
        m = re.fullmatch(rf"({scalar})\s*[×x]\s*10\s*\^?\s*([+-]?\d+)", text)
        if not m:
            return None
        try:
            value = float(m[1]) * 10.0 ** int(m[2])
        except OverflowError:
            return None
    return value if math.isfinite(value) else None


def verified_pdf(source: SourceLocation):
    path = Path(source.pdf_path)
    if hashlib.sha256(path.read_bytes()).hexdigest() != source.pdf_sha256:
        raise ValueError("PDF hash mismatch")
    doc = pymupdf.open(path)
    if source.pdf_file_page > len(doc):
        doc.close()
        raise ValueError("PDF page does not exist")
    return doc


def region_text(page, box):
    """Assign words by center with boundary guards; retain exact word strings.

    Typographic bounding boxes overlap vertically even on separate lines.
    Center assignment is explicit; words near a boundary or crossing a column
    boundary cause review, not a guessed value or column shift.
    """
    rect = pymupdf.Rect(box)
    if rect.is_empty or not page.rect.contains(rect):
        raise ValueError("Invalid/out-of-page region")
    words, issues = [], []
    for word in page.get_text("words"):
        x0, y0, x1, y1, text, block, line, index = word
        cx, cy = (x0+x1)/2, (y0+y1)/2
        if rect.x0 <= cx < rect.x1 and rect.y0 <= cy < rect.y1:
            words.append(word)
            if min(cx-rect.x0, rect.x1-cx, cy-rect.y0, rect.y1-cy) < .35:
                issues.append("word center touches cell boundary")
            if x0 < rect.x0-.5 or x1 > rect.x1+.5:
                issues.append("word crosses column boundary")
    # Preserve PDF text line order, not a global y-sort that splits superscripts.
    lines = {}
    for w in words:
        lines.setdefault((w[5], w[6]), []).append(w)
    ordered = sorted(lines.values(), key=lambda ws: (min(w[1] for w in ws), min(w[0] for w in ws)))
    text = "\n".join(" ".join(w[4] for w in sorted(ws, key=lambda w: w[0])) for ws in ordered)
    return dict(bbox=list(box), text=text, words=[list(w[:5]) for w in words],
                issues=sorted(set(issues)), coordinates="PDF points, unrotated page")


def discover_tables(source, strategy="lines"):
    """Candidate inventory only. PyMuPDF detection is not semantic validation."""
    with verified_pdf(source) as doc:
        page = doc[source.pdf_file_page-1]
        tables = page.find_tables(strategy=strategy).tables
        result = []
        for t in tables:
            box = t.bbox
            nearby = region_text(page, (max(0,box[0]-5), max(0,box[1]-65),
                                       min(page.rect.width,box[2]+5),box[1]))
            ids = re.findall(r"Table\s+\d+", nearby['text'])
            result.append(dict(page=source.pdf_file_page,bbox=list(box),rows=t.row_count,
                columns=t.col_count,cells=t.extract(),cell_bboxes=t.cells,
                table_id_candidate=ids[-1] if len(ids)==1 else None,
                preceding_text=nearby['text'],status="REVIEW_REQUIRED",
                reason="Detection does not establish headers, merged cells or current-study attribution"))
        return dict(candidates=result, status="REVIEW_REQUIRED",
                    reason=None if result else "No table detected; supply verified layout or review manually")


def _observation(source, key, text, unit, numeric, metric, modality="table", kind=None,
                 headers=(), row=None, links=(), conflicts=(), graph=None, basis=None):
    missing = []
    if numeric is None: missing.append("numeric_value")
    if unit is None: missing.append("original_unit")
    return EvidenceObservation(observation_id=key,source=source,
        evidence_kind=kind or ("reported_numeric" if numeric is not None else "unresolved_source_assertion"),
        modality=modality,original_displayed_value=text,original_unit=unit,numeric_value=numeric,
        metric_type=metric,measurement_basis=basis,row_label=row,column_header_path=list(headers),
        original_sample_label=row,candidate_links=list(links),extraction_method="pymupdf_confirmed_regions",
        precision_description="Source spelling retained; no conversion",
        uncertainty_description=graph.uncertainty_description if graph else None,
        review_status="REVIEW_REQUIRED" if conflicts or numeric is None else "UNREVIEWED",
        missingness=missing,conflicts=list(conflicts),graph_reading=graph,
        parent_observation_ids=[],derivation_reference=None)


def _fields(text, mode, unit):
    """Extract bounded cell grammars, not arbitrary nearby numbers."""
    if mode == "text": return [("text",text,None,None)]
    if mode == "number": return [("number",text,unit,parse_number(text))]
    number = r"[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?"
    if mode == "stacked_performance":
        # Units may wrap after R2. Keep the entire trailing source unit string.
        pattern = rf"\s*(?P<p>{number})\s*%\s+K\s*=\s*(?P<k>{number})\s+(?P<u>.*?)\s+R[2²]\s*=\s*(?P<r>{number})(?P<ru>.*?)\s*"
        match = re.fullmatch(pattern,text,re.S)
        if match:
            return [("removal",match['p'],"%",float(match['p'])),
                    ("k",match['k'],match['u'].strip(),float(match['k'])),
                    ("R2",match['r'],match['ru'].strip() or None,float(match['r']))]
        return []
    if mode == "percent_time":
        m = re.fullmatch(rf"\s*({number})\s*%\s*(?:[−-]\s*({number})\s*(min|h))?\s*",text)
        if m:
            result=[("removal",m[1],"%",float(m[1]))]
            if m[2]:result.append(("time",m[2],m[3],float(m[2])))
            return result
        return []
    raise ValueError("Unsupported cell grammar")


def extract_table(source, layout):
    """Extract a confirmed rectangular layout, retaining all geometry.

    layout: caption_box, table_id, confirmation; rows with label_box and cells;
    each cell: box, header_box, header_contains, header_path, mode, metric,
    optional shared unit (must occur in header), links. Rows may have a
    reference_box: bracketed citation -> cited_literature, Present work ->
    current_study. No row-order-to-sample-ID inference is performed.
    """
    result=ExtractionResult()
    if not layout.get('confirmation'):
        result.reviews.append("Layout has not been confirmed")
        return result
    with verified_pdf(source) as doc:
        page=doc[source.pdf_file_page-1]
        caption=region_text(page,layout['caption_box'])
        result.regions.append(dict(role="caption",**caption))
        if not re.search(r"\b"+re.escape(layout['table_id'])+r"\b",caption['text']):
            result.reviews.append("Table identifier not supported by caption region")
            return result
        src=source.model_copy(update=dict(table_id=layout['table_id'],caption_reference=caption['text']))
        for box in layout.get('footnote_boxes',[]):
            foot=region_text(page,box);result.regions.append(dict(role="footnote",**foot))
            src=src.model_copy(update=dict(footnote_references=src.footnote_references+[foot['text']]))
        occupied=[]
        for ri,row in enumerate(layout['rows']):
            label=region_text(page,row['label_box'])
            result.regions.append(dict(role="row_label",**label))
            scope="not_assessed"
            if row.get('reference_box'):
                ref=region_text(page,row['reference_box']);result.regions.append(dict(role="reference",**ref))
                value=normalized(ref['text'])
                scope="current_study" if value.casefold()=="present work" else ("cited_literature" if re.fullmatch(r"\[\d+(?:[,–-]\d+)*\]",value) else "unknown")
            for ci,cell in enumerate(row['cells']):
                key=f"{layout['id_prefix']}-R{ri+1}-C{ci+1}"
                raw=region_text(page,cell['box']);header=region_text(page,cell['header_box'])
                problems=raw['issues']+header['issues']+label['issues']
                if not normalized(label['text']):problems.append("Missing row label")
                if not cell['header_contains'] or normalized(cell['header_contains']) not in normalized(header['text']):
                    problems.append("Header association not supported")
                compact=lambda t:re.sub(r'[^a-z0-9]', '',normalized(t).casefold())
                if not cell['header_path']:
                    problems.append("Missing column header path")
                elif compact(cell['header_path'][0]) not in compact(header['text']) and not cell.get('header_alias_evidence'):
                    problems.append("Logical header differs from source; explicit alias evidence required")
                if cell.get('unit') and cell['unit'] not in header['text']:
                    problems.append("Shared unit absent from header")
                # Reused regions are allowed only with explicit shared-cell evidence.
                bbox=pymupdf.Rect(cell['box'])
                if any((bbox & b).get_area()>0 for b in occupied) and not cell.get('shared_evidence'):
                    problems.append("Overlapping cells require explicit shared evidence")
                occupied.append(bbox)
                fields=_fields(raw['text'],cell['mode'],cell.get('unit')) if not problems else []
                if not fields:problems.append("Ambiguous/unsupported cell; no numeric attribution")
                result.regions.append(dict(region_id=key,role="cell",row_label=label['text'],
                    header=header,scope=scope,shared_evidence=cell.get('shared_evidence'),**raw))
                if problems:
                    result.reviews.append(key+": "+"; ".join(sorted(set(problems))))
                    continue
                for suffix,display,unit,num in fields:
                    conflicts=list(cell.get('conflicts',[]))
                    if suffix=='R2' and unit: conflicts.append("Source prints a dimensional unit beside R2; retain, do not treat as k")
                    if scope in {'cited_literature','unknown'}:conflicts.append("Not established as current-study experimental evidence: "+scope)
                    metric={'removal':'removal_percentage','k':'apparent_rate_constant','R2':'fit_R2','time':'irradiation_time'}.get(suffix,cell['metric'])
                    obs=_observation(src,key+'-'+suffix,display,unit,num,metric,
                        headers=cell['header_path']+[suffix],row=normalized(label['text']),
                        links=cell.get('links',[]),conflicts=conflicts,basis="Source table assertion; "+scope)
                    # A pollutant row is not a material sample. No label-role
                    # inference from row position or chemical-looking strings.
                    sample_label=normalized(label['text']) if row.get('label_role')=='sample' else None
                    obs=obs.model_copy(update=dict(original_sample_label=sample_label))
                    result.observations.append(obs)
                    if conflicts:result.reviews.append(obs.observation_id+": "+"; ".join(conflicts))
    return result


def figure_annotation(source, box, key, *, confirmed_transcription=None, confirmation=None):
    """R2/k labels only. Raster fallback requires explicit human transcription."""
    result=ExtractionResult()
    with verified_pdf(source) as doc:
        page=doc[source.pdf_file_page-1]
        raw=region_text(page,box)
        png=page.get_pixmap(clip=pymupdf.Rect(box),matrix=pymupdf.Matrix(2,2)).tobytes('png')
        raw.update(image_sha256=hashlib.sha256(png).hexdigest(),render="PyMuPDF clip, scale2, PNG")
    text=raw['text'];method="embedded_pdf_text"
    if confirmed_transcription is not None:
        if not confirmation:
            result.reviews.append("Raster transcription lacks human confirmation")
            return result
        text=confirmed_transcription;method="human_confirmed_printed_label"
    result.regions.append(dict(role="figure_annotation",confirmation=confirmation,**raw))
    m=re.fullmatch(r"\s*(R[²2]|r[²2]|[kK])\s*=\s*([0-9]+(?:\.[0-9]+)?)(?:\s+(.*?))?\s*",text)
    if not m or raw['issues']:
        result.reviews.append("Annotation unreadable or ambiguous; no OCR or curve assignment")
        return result
    metric="fit_R2" if m[1].lower().startswith('r') else "apparent_rate_constant"
    conflicts=["Dimensional unit printed beside R2"] if metric=='fit_R2' and m[3] else []
    obs=_observation(source,key,m[2],m[3],float(m[2]),metric,modality="printed_figure_label",
                     kind="figure_label_numeric",conflicts=conflicts)
    result.observations.append(obs.model_copy(update=dict(extraction_method=method)))
    return result


def text_figure_assertion(source, box, key, *, figure_mention, number_text, metric, unit, conflicts=()):
    """Caller identifies one explicit narrative assertion; no nearby-number guessing."""
    result=ExtractionResult()
    with verified_pdf(source) as doc:raw=region_text(doc[source.pdf_file_page-1],box)
    result.regions.append(dict(role="text_figure_reference",**raw))
    text=normalized(raw['text'])
    matches=re.findall(r'(?<![\d.])'+re.escape(number_text)+r'(?!\d|\.\d)',text)
    if not figure_mention or normalized(figure_mention) not in text or len(matches)!=1 or (unit and normalized(unit) not in text):
        result.reviews.append("Unique numeric assertion/explicit figure reference not established")
        return result
    result.observations.append(_observation(source,key,number_text,unit,parse_number(number_text),
        metric,modality="text",conflicts=conflicts,basis="Explicit narrative reference; not graph-derived"))
    return result


def linear_coordinate(axis, pixel):
    if axis.scale!='linear':raise ValueError("Only linear axes supported; logarithmic/unknown axes require review")
    if not axis.original_unit or axis.pixel_reference_points is None or axis.value_reference_points is None or axis.displayed_limits is None:
        raise ValueError("Missing axis calibration, metric unit or displayed limits")
    p0,p1=axis.pixel_reference_points;v0,v1=axis.value_reference_points
    lo,hi=axis.displayed_limits
    if not all(math.isfinite(x) for x in [pixel,p0,p1,v0,v1,lo,hi]) or p0==p1 or v0==v1 or lo>=hi:
        raise ValueError("Invalid/degenerate calibration")
    if not lo<=v0<=hi or not lo<=v1<=hi:raise ValueError("Calibration values outside displayed limits")
    value=v0+(pixel-p0)*(v1-v0)/(p1-p0)
    if not lo-1e-10<=value<=hi+1e-10:raise ValueError("Point outside displayed axis limits")
    return value


def digitize_point(source, key, reading: GraphReading, *, pixel_uncertainty, plotted_object="unknown", links=(), render_scale=2):
    """Human-confirmed point/calibration, deterministic linear math, no curve detection."""
    result=ExtractionResult()
    if not math.isfinite(render_scale) or render_scale<=0 or render_scale>8:
        result.reviews.append("Invalid render scale");return result
    with verified_pdf(source) as doc:
        image=doc[source.pdf_file_page-1].get_pixmap(matrix=pymupdf.Matrix(render_scale,render_scale)).tobytes('png')
    if hashlib.sha256(image).hexdigest()!=reading.image_sha256:
        result.reviews.append("Calibration image does not match original PDF page render")
        return result
    if plotted_object!='data_point' or not reading.series_label or not reading.series_identity_evidence or reading.point_pixels is None:
        result.reviews.append("Data point versus fitted line or series identity is unconfirmed")
        return result
    if not math.isfinite(pixel_uncertainty) or pixel_uncertainty<=0:
        result.reviews.append("Positive finite coordinate-reading uncertainty required")
        return result
    try:
        x=linear_coordinate(reading.x_axis,reading.point_pixels[0])
        y=linear_coordinate(reading.y_axis,reading.point_pixels[1])
    except ValueError as e:
        result.reviews.append(str(e));return result
    def uncertainty(axis):
        return abs((axis.value_reference_points[1]-axis.value_reference_points[0]) /
                   (axis.pixel_reference_points[1]-axis.pixel_reference_points[0]))*pixel_uncertainty
    ux,uy=uncertainty(reading.x_axis),uncertainty(reading.y_axis)
    digits=max(0,-math.floor(math.log10(uy)))
    # Retain coordinates/errors separately; do not manufacture a removal percent.
    result.regions.append(dict(role="calibrated_point",x=x,y=y,x_uncertainty=ux,y_uncertainty=uy,
                               plotted_object=plotted_object,series=reading.series_label))
    obs=_observation(source,key,None,reading.y_axis.original_unit,round(y,digits),reading.y_axis.metric,
        modality="plotted_point",kind="graph_digitized_estimate",graph=reading,links=links,
        basis="Graph estimate; x="+str(x)+" "+str(reading.x_axis.original_unit))
    # Construct through validation because estimates have mandatory uncertainty.
    data=obs.model_dump();data.update(extraction_method="human_calibrated_linear_point",
        precision_description=f"Rounded to {digits} decimal places from coordinate uncertainty",
        uncertainty_description=f"Coordinate reading ±{pixel_uncertainty}px; y ±{uy}; calibration/reference uncertainty not independently measured",
        review_status="REVIEW_REQUIRED")
    result.observations.append(EvidenceObservation.model_validate(data))
    result.reviews.append("Graph estimate requires researcher review; not exact instrument data")
    return result
