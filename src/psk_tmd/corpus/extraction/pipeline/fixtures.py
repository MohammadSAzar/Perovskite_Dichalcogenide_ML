"""Synthetic document drawings and assisted layouts. No observation inputs."""
from pathlib import Path

import pymupdf

from .contracts import Plan, demo, digest, fixture, pdf_bytes


def table_source(*, changed=False, conflict=False):
    x = [20, 85, 165, 225, 300, 385, 465, 550]
    y = [50, 75, 100, 125, 150]
    tasks = []
    with pymupdf.open() as pdf:
        for i in (1, 2):
            page = pdf.new_page()
            page.insert_text((25, 32), "Table 1" + (" (continued)" if i == 2 else ""))
            if i == 1:
                for j, a in enumerate(x):
                    page.draw_line((a, 75 if j == 6 else 50), (a, 150))
                for b in y:
                    page.draw_line((20, b), (550, b))
            rows = [
                ["Identity", "Solid", "Assay", "Setup", "Origin", "H2 (mmol/h)"],
                ["Sample", "Material", "Test", "Condition", "Reference", "Rate",
                 "Other" if changed and i == 2 else "Control"],
                ["A-" + str(i), "MoS2", "T1", "C1", "Present work",
                 "0.0 ± 0.1" if i == 1 else "2*", "-"],
                ["B", "ZnO", "T2", "C2", "[3]", "<5", ""]]
            for r, row in enumerate(rows):
                for c, value in enumerate(row):
                    if value:
                        page.insert_text((x[c]+5, y[r]+16), value, fontsize=9)
            page.insert_text((25, 170), "* " + ("mol/h" if conflict else "mmol/h"))
            tasks.append(dict(reader="table", table="Table 1", unit=i, x=x, y=y,
                              strategy="lines" if i == 1 else "text", headers=2,
                              caption=[20, 12, 300, 45], notes=[[20, 151, 300, 180]],
                              spans=[[0, 5, 1, 2]], confirmation="synthetic grid author"))
        return fixture("synthetic-grid.pdf", pdf.tobytes(no_new_id=True), expected_units=2,
                       acquisition=dict(role="main", tasks=tasks))


def panel_source(**options):
    with pymupdf.open() as pdf:
        p = pdf.new_page(width=450, height=340)
        p.draw_line((60, 20), (60, 100))
        p.draw_line((60, 100), (160, 100))
        p.draw_circle((110, 60), 3, fill=(0, 0, 0))
        p.draw_circle((175, 47), 3, fill=(0, 0, 0))
        for x, y, value in [
            (35, 23, "40"), (35, 103, "0"), (58, 117, "0"), (155, 117, "10"),
            (65, 138, "Time (min)"), (185, 25, "Removal (%)"),
            (185, 50, "Sample A-2"), (185, 75, "K = 0.12 min-1"),
            (20, 170, "Figure 2 (b) Sample A-2 test T1 condition C1 material MoS2"),
            (20, 195, "Figure 2 (b) shows a different value of 21 %."),
            (20, 220, "Peak 420 nm"), (20, 245, "Scale bar 5 nm"), (20, 270, "A -> B")]:
            p.insert_text((x, y), value, fontsize=9)
        raw = pdf.tobytes(no_new_id=True)
    with pymupdf.open(stream=raw, filetype="pdf") as pdf:
        image = digest(pdf[0].get_pixmap().tobytes("png"))
    common = dict(figure="Figure 2", panel="b", caption=[10, 151, 430, 180],
                  confirmation="synthetic panel author")
    tasks = [dict(common, reader=mode, box=box) for mode, box in [
        ("caption", common["caption"]), ("printed", [180, 60, 350, 85]),
        ("prose", [10, 181, 430, 203]), ("characterization", [10, 206, 300, 230]),
        ("characterization", [10, 231, 300, 255]), ("characterization", [10, 256, 300, 280])]]
    plot = dict(common, reader="plot", image=image, legend=[180, 35, 350, 58],
                series="Sample A-2", series_count=1, overlap=False, object="data_point",
                point=[110, 60], pixel_error=2, axes=[
                    dict(label=[60, 121, 160, 145], scale="linear", pixels=[60, 160],
                         ticks=[[50, 105, 70, 120], [150, 105, 175, 120]]),
                    dict(label=[180, 10, 350, 32], scale="linear", pixels=[100, 20],
                         ticks=[[25, 90, 50, 110], [25, 10, 50, 30]])])
    plot["swatch"] = [175, 47]
    for axis in plot["axes"]:
        axis["linear_confirmation"] = "fixture author confirms linear scale"
    plot.update(options)
    return fixture("synthetic-panel.pdf", raw, acquisition=dict(role="main", tasks=tasks+[plot]))


def graph_source(case="comparison"):
    """Assisted coordinates for independently drawn development panels."""
    names = {
        "loading": ["Sample H loading 1%", "Sample H loading 5%"],
        "conditions": ["Sample H condition UV", "Sample H condition VIS"],
    }.get(case, ["Sample ZnO control", "Sample H heterostructure"])
    colors = [(1, 0, 0), (0, 0, 1)]
    points = [(90, 100, 0), (150, 60, 1), (180, 90, 0)]
    if case == "overlap":
        points.append((90, 100, 1))
    logarithmic = case == "log"
    bars = case in {"grouped", "stacked", "truncated"}
    with pymupdf.open() as pdf:
        page = pdf.new_page(width=420, height=230)

        def label(x, y, value):
            page.insert_text((x, y), value, fontsize=9)

        page.draw_line((60, 40), (60, 140))
        if case != "truncated":
            page.draw_line((60, 140), (210, 140))
        label(22, 18, "Response (%)")
        label(95, 180, "Time (min)" if not bars else "Group")
        label(20, 210, "Figure 3 (a) Synthetic comparison")
        label(230, 120, "log10" if logarithmic else "linear")
        ticks = ["1", "100", "10"] if logarithmic else ["0", "50", "30" if case == "conflict" else "25"]
        if case == "truncated":
            ticks = ["10", "50", "30"]
        for y, value in zip([140, 40, 90], ticks):
            label(25, y+3, value)
            page.draw_line((55, y), (60, y))
        legends = []
        for i, name in enumerate(names):
            y = 40 + i*30
            page.draw_circle((240, y), 3, color=colors[i], fill=colors[i])
            label(250, y+3, name)
            legends.append(dict(label=[247, y-10, 410, y+10], swatch=[240, y]))
        rectangles = []
        if bars:
            label(75, 156, "Group A")
            boxes = [[80, 95, 100, 140], [110, 75, 130, 140]]
            if case == "stacked":
                boxes[1] = [80, 55, 100, 95]
            for i, box in enumerate(boxes):
                page.draw_rect(box, color=colors[i], fill=colors[i])
                rectangles.append(dict(box=box, orientation="vertical", label=legends[i]["label"],
                                       group=[70, 145, 145, 162], baseline=[60, 140, 210, 140]))
        else:
            label(58, 156, "0")
            label(205, 156, "10")
            for x, y, i in points:
                page.draw_circle((x, y), 3, color=colors[i], fill=colors[i])
        if case == "raster":
            image = page.get_pixmap().tobytes("png")
            with pymupdf.open() as flat:
                target = flat.new_page(width=420, height=230)
                target.insert_image(target.rect, stream=image)
                return fixture("synthetic-raster.pdf", flat.tobytes(no_new_id=True, deflate=True),
                               acquisition=dict(role="main"))
        raw = pdf.tobytes(no_new_id=True)
    with pymupdf.open(stream=raw, filetype="pdf") as pdf:
        image = digest(pdf[0].get_pixmap().tobytes("png"))
    axes = [dict(label=[75, 165, 190, 188], scale="linear", pixels=[60, 210],
                 linear_confirmation="synthetic author, uniform time axis",
                 ticks=[[50, 145, 70, 165], [195, 145, 225, 165]]),
            dict(label=[10, 5, 120, 25], scale="logarithmic" if logarithmic else "linear",
                 pixels=[140, 40, 90], scale_box=[220, 105, 300, 130],
                 ticks=[[15, y-10, 49, y+10] for y in (140, 40, 90)])]
    common = dict(reader="plot", figure="Figure 3", panel="a", caption=[10, 193, 400, 220],
                  confirmation="synthetic panel author", image=image, axes=axes, legends=legends,
                  series_count=2, pixel_error=2)
    if bars:
        axes[0] = dict(label=[75, 165, 190, 188], scale="categorical")
        tasks = [dict(common, object="bar", bars=rectangles)]
    else:
        tasks = [dict(common, object="data_point", point=[x, y], series=names[i], overlap=False)
                 for x, y, i in points[:3]]
    return fixture("synthetic-graph.pdf", raw, acquisition=dict(role="main", tasks=tasks))


def columns():
    with pymupdf.open() as pdf:
        p = pdf.new_page()
        p.insert_text((40, 35), "Synthetic sample results")
        p.insert_text((300, 80), "Control not improved")
        p.insert_text((40, 80), "A-2 gave 0.0 ± 0.1 mmol/h")
        task = dict(reader="columns", confirmation="synthetic reading order",
                    boxes=[[10, 10, 570, 50], [10, 50, 280, 150], [280, 50, 570, 150]])
        return fixture("synthetic-columns.pdf", pdf.tobytes(no_new_id=True),
                       acquisition=dict(role="main", tasks=[task]))


def attachments():
    primary = b"<article><p>See Table S2, Figure S1 and Table S3.</p></article>"
    principal = digest(primary)
    slots, refs = [], []
    for label, ext, raw in [
        ("Table S2", "csv", b'Sample,Test,Condition,Rate (mmol/h),Reference\r\n"A,\r\n2",T1,C1,0,Table S2\r\n'),
        ("Figure S1", "pdf", pdf_bytes("Figure S1 Sample X gave 1 mmol/h.")),
        ("Table S3", "xml", b"<supp><p>Table S3 MoS<sub>2</sub> gave 3 mmol/h</p></supp>")]:
        slot = fixture("synthetic-attachment."+ext, raw,
                       acquisition=dict(role="supplement", principal=principal))
        slots.append(slot)
        refs.append(dict(label=label, name=slot.name, digest=slot.digest,
                         principal=principal, version="synthetic-v1"))
    return (fixture("synthetic-main.xml", primary, acquisition=dict(role="main", references=refs)),
            *slots)


def multimodal(output):
    return Plan(Path(output), (demo(output).slots[0], columns(), table_source(), panel_source(),
                               *attachments()))


def experiment(extra=(), *, table="60", withheld=False, caption=None):
    """Synthetic XML methods, source statements and one quoted supplemental table."""
    from xml.etree import ElementTree as ET

    article = ET.Element("experiment")

    def add(tag, key, text):
        ET.SubElement(article, tag, id=key).text = text

    for key, text in [
            ("wash", "method=wash"), ("oxide", "method=precipitate after=wash"),
            ("sulfide", "method=hydrothermal after=wash"),
            ("mix", "method=mix after=oxide,sulfide"),
            ("low", "method=anneal temperature_C=400 after=mix"),
            ("high", "method=anneal temperature_C=600 after=mix")]:
        add("step", key, text)
    add("sample", "C", "formula=ZnO role=control terminal=oxide")
    add("sample", "H", "formula=ZnO/MoS2 role=composite terminal=low aliases=A")
    add("sample", "J", "formula=ZnO/MoS2 role=composite terminal=high aliases=A")
    for key, sample, stage, value in [("feed", "H", "feed", 5), ("nom", "H", "nominal", 5),
                                       ("theory", "H", "theoretical", 4), ("meas", "H", "measured", 3),
                                       ("other", "J", "measured", 7)]:
        add("composition", key, f"sample={sample} stage={stage} value={value} unit=wt% denominator=total")
    for key, sample in [("T", "H"), ("B", "J")]:
        add("test", key, f"sample={sample} assay=UVVis condition=lamp-{key} aliases=trial")
    for field, value in dict(regime="photocatalytic", objective="removal", analyte="dye",
                             reaction_min=60, irradiation_min=60, temperature_C=25, pH=7,
                             liquid_mL=100, initial_mg_L=8, dark_min=20, catalyst_mg=20,
                             irradiance_mW_cm2=75, spectrum="visible", additives="none").items():
        add("setting", "shared-"+field, f"tests=T,B field={field} value={value}")
    add("setting", "acid", "tests=B field=pH value=5 except=shared-pH")
    for key, test in [("R1", "T"), ("R2", "T"), ("R3", "B")]:
        add("run", key, f"test={test} vessel=flask-{key} independent=yes")
    sentence = ("event=end sample=H test=T run=R1 minute=60 metric=removal_percentage "
                "unit=% basis=light-on signal=absorbance value=60 origin=direct")
    add("reading", "first", sentence)
    add("reading", "second", sentence.replace("R1", "R2"))
    add("reading", "ratio", "event=ratio sample=H test=T run=R1 minute=60 metric=C/C0 "
        "unit=dimensionless basis=light-on signal=absorbance value=0.28 origin=direct")
    add("reference", "quote", 'label="Table S2" reading=first')
    if caption is not None:
        add("reference", "printed", 'label="Figure S1" reading=first')
    add("claim", "path", 'sample=H test=T text="The authors propose an S-scheme mechanism"')
    add("evidence", "pl", 'claim=path sample=H test=T method=PL relation=support text="PL quenching"')
    add("evidence", "diagram", 'claim=path sample=H test=T method=schematic relation=support text="arrow"')
    add("operation", "pool", "action=aggregate inputs=first,second")
    add("operation", "compare", "action=compare inputs=first,second")
    add("operation", "calculate", 'action=derive inputs=ratio formula=concentration_removal '
        'assumption="C0 measured after adsorption"')
    for args in extra:
        add(*args)
    raw = ET.tostring(article, encoding="utf-8")
    csv = ("Sample,Test,Condition,removal_percentage (%),Reference\n"
           f"H,T,lamp-T,{table},Table S2\n").encode()
    supplement = fixture("synthetic-repeat.csv", csv, withheld=withheld,
                         acquisition=dict(role="supplement", principal=digest(raw)))
    reference = dict(label="Table S2", name=supplement.name, digest=supplement.digest,
                     principal=digest(raw), version="synthetic-v1")
    refs, sources = [reference], [supplement]
    if caption is not None:
        with pymupdf.open() as pdf:
            page = pdf.new_page()
            page.insert_text((20, 40), "Figure S1 (a) Sample H test T condition lamp-T "
                             f"removal_percentage {caption} %", fontsize=10)
            box = [10, 15, 540, 55]
            task = dict(reader="caption", figure="Figure S1", panel="a", caption=box,
                        box=box, confirmation="synthetic author")
            figure = fixture("synthetic-caption.pdf", pdf.tobytes(no_new_id=True),
                             acquisition=dict(role="supplement", principal=digest(raw), tasks=[task]))
        refs.append(dict(reference, label="Figure S1", name=figure.name, digest=figure.digest))
        sources.append(figure)
    return (fixture("synthetic-study.xml", raw, acquisition=dict(role="main", references=refs)),
            *sources)


def resolution_plan(output):
    return Plan(Path(output), (*experiment(caption="60"), demo(output).slots[0],
                               table_source(), panel_source()))
