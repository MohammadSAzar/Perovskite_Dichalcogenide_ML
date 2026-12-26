"""Assisted panel reading. All boxes use unrotated PDF points."""
import re

import pymupdf

from ..evidence import AxisCalibration, GraphReading
from ..pdf_evidence import digitize_point, figure_annotation, parse_number, region_text
from .contracts import digest


def raster_regions(page):
    return [dict(bbox=list(img["bbox"]), width=img["width"], height=img["height"],
                 transform=list(img["transform"])) for img in page.get_image_info()]


def capture_axis(page, axis):
    label = (region_text(page, axis["label"]) if axis.get("label") else
             dict(text="", bbox=None, words=[], issues=["missing_axis_label"]))
    ticks = [region_text(page, box) for box in axis.get("ticks", [])]
    # Check only the supplied tick strip. An omitted number needs review.
    unbound = []
    if ticks:
        strip = pymupdf.Rect(ticks[0]["bbox"])
        for tick in ticks[1:]:
            strip.include_rect(pymupdf.Rect(tick["bbox"]))
        assigned = [word for tick in ticks for word in tick["words"]]
        unbound = [w for w in region_text(page, list(strip))["words"]
                   if w not in assigned and parse_number(w[4]) is not None]
    scale = region_text(page, axis["scale_box"]) if axis.get("scale_box") else None
    match = re.fullmatch(r"(.+) \(([^()]+)\)", label["text"])
    return dict(label=label, ticks=ticks, unbound_numbers=unbound, pixels=axis.get("pixels") or [],
                metric=match[1] if match else None, unit=match[2] if match else None,
                declared_scale=axis.get("scale"), source_scale=scale,
                assisted_basis=axis.get("linear_confirmation"), residuals=[])


def calibration(axis, dim, limit):
    ticks, pixels = axis["ticks"], axis["pixels"]
    values = [parse_number(t["text"]) for t in ticks]
    scale = axis["source_scale"]
    if axis["unbound_numbers"]:
        return None, "unbound_tick"
    if scale and (scale["issues"] or scale["text"].lower() != "linear"):
        return None, "unverified_scale"
    confirmed = isinstance(axis["assisted_basis"], str) and axis["assisted_basis"].strip()
    if not scale and not confirmed:
        return None, "missing_scale_basis"
    if (not axis["unit"] or axis["label"]["issues"] or len(values) < 2
            or len(values) != len(pixels) or None in values or len(set(pixels)) != len(pixels)
            or min(pixels) < 0 or max(pixels) >= limit or values[0] == values[1]
            or any(t["issues"] or not t["bbox"][dim] <= p <= t["bbox"][dim+2]
                   for p, t in zip(pixels, ticks))):
        return None, "unverified_calibration"
    p0, p1 = pixels[:2]
    v0, v1 = values[:2]
    for p, v in zip(pixels[2:], values[2:]):
        residual = p - (p0 + (v-v0)*(p1-p0)/(v1-v0))
        axis["residuals"].append(dict(pixel=p, residual_pixels=residual))
        if not min(p0, p1) < p < max(p0, p1) or not abs(residual) <= .5:
            return None, "contradictory_tick"
    axis["basis"] = "printed_scale" if scale else "assisted"
    return AxisCalibration(metric=axis["metric"], original_unit=axis["unit"], scale="linear",
                           pixel_reference_points=(p0, p1), value_reference_points=(v0, v1),
                           displayed_limits=sorted([v0, v1])), None


def markers_at(drawings, point):
    markers = []
    for d in drawings:
        if d.get("fill") is None or not d["rect"].contains(pymupdf.Point(*point)):
            continue
        box = d["rect"]
        circle = (sum(item[0] == "c" for item in d["items"]) == 4
                  and all(item[0] in {"c", "l"} for item in d["items"])
                  and abs(box.width-box.height) <= .5
                  and abs(box.x0+box.x1-2*point[0]) <= 1
                  and abs(box.y0+box.y1-2*point[1]) <= 1)
        markers.append(dict(bbox=list(box), fill=list(d["fill"]), circle=circle))
    return markers


def visible(marker, pix, point):
    x, y = map(int, point)
    if not (0 <= x < pix.width and 0 <= y < pix.height):
        return False
    rgb = pix.pixel(x, y)
    return (marker["circle"] and len(marker["fill"]) == 3 and min(rgb) <= 230
            and all(abs(a*255-b) <= 3 for a, b in zip(marker["fill"], rgb)))


def capture_bars(page, drawings, spec, data):
    """Retain physical rectangles. No numerical endpoint or inferred origin."""
    data["bars"] = []
    bases = [list(d["rect"]) for d in drawings if len(d["items"]) == 1
             and d["items"][0][0] == "l" and d["rect"].height == 0]
    for hint in spec.get("bars", []):
        label = region_text(page, hint["label"])
        group = region_text(page, hint["group"]) if hint.get("group") else None
        box = pymupdf.Rect(hint["box"])
        matches = [d for d in drawings if d.get("fill") is not None
                   and len(d["items"]) == 1 and d["items"][0][0] == "re"
                   and box.contains(d["rect"])]
        bar = dict(label=label, group=group, ownership="unresolved", stacking="unknown",
                   baseline=None, tip=None, orientation=None,
                   alternatives=[list(d["rect"]) for d in matches])
        data["bars"].append(bar)
        if len(matches) != 1:
            bar["issue"] = "ambiguous_rectangle"
            continue
        rect = matches[0]["rect"]
        bar.update(geometry=list(rect), fill=list(matches[0]["fill"]))
        bar["label_candidates"] = [
            option["label"] for option in data["series_options"]
            if option["verified"] and option["swatches"][0]["fill"] == bar["fill"]
            and option["label"]["bbox"] == label["bbox"]]
        if not bar["label_candidates"]:
            bar["issue"] = "unverified_bar_label"
        if hint.get("orientation") == "vertical":
            bar["orientation"] = "assisted_vertical"
            verified = [b for b in bases if b == hint.get("baseline")
                        and b[0] <= rect.x0 and b[2] >= rect.x1 and b[1] == rect.y1]
            if len(verified) == 1:
                bar.update(baseline=verified[0], tip=[rect.x0, rect.y0, rect.x1, rect.y0])
    for bar in data["bars"]:
        if "geometry" not in bar:
            continue
        a = bar["geometry"]
        if any(a[0] == b[0] and a[2] == b[2] and (a[1] == b[3] or a[3] == b[1])
               for other in data["bars"] if (b := other.get("geometry"))):
            bar.update(stacking="possible_stack", tip=None)


def calibrated(page, source, spec, key, data):
    if page.rotation or page.rect.get_area() > 2000000:
        return [], ["unsupported_transform"]
    pix = page.get_pixmap()
    image = digest(pix.tobytes("png"))
    data.update(render=image, transform="full page, 1 pixel/point, origin upper left",
                dimensions=[pix.width, pix.height], raster_regions=raster_regions(page),
                panel=[source.figure_id, source.panel_id], axes=[], series_options=[])
    if image != spec.get("image"):
        return [], ["changed_render"]
    drawings = page.get_drawings()
    for axis in spec.get("axes") or []:
        data["axes"].append(capture_axis(page, axis))
    entries = spec.get("legends", [])
    if not entries and "legend" in spec:
        entries = [dict(label=spec["legend"], swatch=spec.get("swatch"))]
    for entry in entries:
        label = region_text(page, entry["label"])
        at = entry.get("swatch")
        swatches = markers_at(drawings, at) if at else []
        # Require a single visible symbol aligned directly left of its label.
        words = label["words"]
        linked = (len(swatches) == 1 and visible(swatches[0], pix, at)
                  and words and not label["issues"] and 0 < words[0][0]-at[0] <= 24
                  and words[0][1] <= at[1] <= words[0][3])
        data["series_options"].append(dict(label=label, swatches=swatches,
                                           verified=bool(linked)))
    point = spec.get("point") or []
    markers = data["point_markers"] = markers_at(drawings, point) if len(point) == 2 else []
    issues = []
    if spec.get("object") == "bar":
        capture_bars(page, drawings, spec, data)
        issues.append("unsupported_bar_numerics")
    elif spec.get("object") != "data_point":
        issues.append("unsupported_plot")
    for axis in data["axes"]:
        printed = (axis["source_scale"] or {}).get("text", "") + " " + axis["label"]["text"]
        if axis["declared_scale"] == "logarithmic" or re.search(r"\blog", printed, re.I):
            issues.append("unsupported_logarithmic_scale")
        elif axis["declared_scale"] != "linear":
            issues.append("unsupported_scale")
    if issues:
        return [], issues
    if len(data["axes"]) != 2:
        return [], ["unverified_axes"]
    axes = []
    for i, axis in enumerate(data["axes"]):
        result, reason = calibration(axis, i, data["dimensions"][i])
        if reason:
            return [], [reason]
        axes.append(result)
    if len(point) != 2 or not (0 <= point[0] < pix.width and 0 <= point[1] < pix.height):
        return [], ["outside_render"]
    if any(not min(a.pixel_reference_points) <= p <= max(a.pixel_reference_points)
           for a, p in zip(axes, point)):
        return [], ["outside_calibration"]
    options = data["series_options"]
    names = [entry["label"]["text"] for entry in options]
    if (len(options) != spec.get("series_count") or not all(o["verified"] for o in options)
            or not all(names) or len(set(names)) != len(names) or spec.get("series") not in names):
        return [], ["unverified_series"]
    if spec.get("overlap") is not False or len(markers) > 1:
        return [], ["ambiguous_overlap"]
    if not markers or not visible(markers[0], pix, point):
        return [], ["unsupported_marker"]
    index = names.index(spec["series"])
    styles = [tuple(o["swatches"][0]["fill"]) for o in options]
    if (len(set(styles)) != len(styles) or tuple(markers[0]["fill"]) != styles[index]
            or any(markers[0]["bbox"] == o["swatches"][0]["bbox"] for o in options)):
        return [], ["series_marker_mismatch"]
    legend = data["legend"] = options[index]["label"]
    data["marker"] = markers[0]["bbox"]
    reading = GraphReading(image_sha256=image, render_description=data["transform"],
                           x_axis=axes[0], y_axis=axes[1], series_label=legend["text"],
                           series_identity_evidence=f"{key}:series_options:{index}", point_pixels=point,
                           error_bars="not_assessable", uncertainty_description="coordinate only")
    result = digitize_point(source, key, reading, pixel_uncertainty=spec["pixel_error"],
                            plotted_object=spec["object"], render_scale=1)
    data["coordinates"] = result.regions
    candidates = re.findall(r"\b(Sample|condition|loading) ([\w.%/-]+)", legend["text"])
    return [dict(kind="estimate", observation=o, approximate=True, series=legend["text"],
                 relationship_candidates=[dict(role=k, label=v) for k, v in candidates],
                 independence="NOT_ASSESSED", experimental_uncertainty=None)
            for o in result.observations], result.reviews


def read(page, source, spec, key):
    caption = region_text(page, spec["caption"])
    data = dict(caption=caption)
    tag = spec["figure"] + " (" + spec["panel"] + ")"
    if (not spec.get("confirmation") or caption["issues"]
            or not caption["text"].startswith(tag + " ")
            or len(re.findall(r"\([a-z]\)", caption["text"])) != 1):
        return data, [], ["ambiguous_panel"]
    source = source.model_copy(update=dict(figure_id=spec["figure"], panel_id=spec["panel"],
                                          caption_reference=caption["text"]))
    mode = spec["reader"]
    if mode == "plot":
        results, reviews = calibrated(page, source, spec, key, data)
        return data, results, reviews
    if mode == "printed":
        result = figure_annotation(source, spec["box"], key)
        data["label"] = result.regions
        return data, [dict(kind=mode, observation=o) for o in result.observations], (
            result.reviews + [c for o in result.observations for c in o.conflicts])
    raw = data["fragment"] = region_text(page, spec["box"])
    if raw["issues"] or not raw["text"]:
        return data, [], ["unreadable_fragment"]
    content = raw["text"]
    if mode in {"caption", "prose"} and tag not in content:
        return data, [], ["missing_figure_reference"]
    item = dict(kind=mode, displayed=content, panel=tag,
                mentions=re.findall(r"\b(?:Sample|test|condition|material) [\w/-]+", content))
    if mode in {"caption", "prose"}:
        item["numbers"] = [dict(displayed=m.group(), span=list(m.span()), unit=m[2],
                                value=parse_number(m[1])) for m in re.finditer(
            r"(?<![\w.-])(\d+(?:\.\d+)?)\s+(%|[µm]?mol/h|min-1)(?!\w)", content)]
    if mode == "characterization":
        match = re.fullmatch(r"(Peak|Scale bar) ([\d.]+) ([\w/-]+)", content)
        if match and parse_number(match[2]) is not None:
            item.update(feature=match[1], value=parse_number(match[2]), unit=match[3])
        elif "->" in content:
            item.update(feature="schematic", interpretation=None, ml_class=None)
        else:
            return data, [item], ["unclassified_characterization"]
    return data, [item], []
