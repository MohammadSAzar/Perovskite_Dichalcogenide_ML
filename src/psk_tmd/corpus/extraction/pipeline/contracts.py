"""Versioned development inputs. No arbitrary filesystem or corpus selectors."""
from dataclasses import dataclass
from hashlib import sha256
from pathlib import Path
import re

import pymupdf

from ...documents.identity import DocumentIdentity

VERSION = "synthetic-slice/0.1"
LIMITS = dict(sources=8, source_bytes=262144, pages=4, characters=24000,
              regions=32, workers=1, retries=0)
EXAMPLE = (
    "Sample A-2 (composite SrTiO3/MoS2), test T1, condition C1, assay GC1: "
    "photocatalytic H2 evolution, reaction 60 min, irradiation 60 min, "
    "visible light 100 mW/cm2, 20 C, pH 7, solution 90 mL, catalyst 20 mg, "
    "no additives. Absolute H2 production rate: 2 mmol/h."
)


@dataclass(frozen=True)
class Slot:
    name: str
    data: bytes
    digest: str
    expected_units: int = 1
    withheld: bool = False
    # None selects the original whole-paragraph development path.
    acquisition: dict | None = None


@dataclass(frozen=True)
class Plan:
    output: Path
    slots: tuple[Slot, ...]
    profile: str = "development"


def digest(data):
    return sha256(data).hexdigest()


def fixture(name, data, **options):
    return Slot(name, data, digest(data), **options)


def register(slot):
    if not re.fullmatch(r"synthetic-[a-z0-9-]{1,48}\.[a-z]+", slot.name):
        raise ValueError("synthetic basename required")
    if len(slot.data) > LIMITS["source_bytes"] or not 1 <= slot.expected_units <= LIMITS["pages"]:
        raise ValueError("source budget exceeded")
    if digest(slot.data) != slot.digest:
        raise ValueError("source digest mismatch")
    return DocumentIdentity(document_id=slot.name, paper_id="synthetic-work-" + slot.name,
                            local_path=slot.name, sha256=slot.digest,
                            source_version="synthetic-v1",
                            identity_evidence="Development fixture with pinned byte digest")


def pdf_bytes(paragraph, *, blank_page=False):
    with pymupdf.open() as doc:
        page = doc.new_page()
        page.insert_text((40, 45), "Synthetic results", fontsize=14)
        if page.insert_textbox((40, 80, 550, 700), paragraph, fontsize=11) < 0:
            raise ValueError("fixture overflow")
        if blank_page:
            doc.new_page()
        return doc.tobytes(no_new_id=True)


def demo(output):
    xml = ("<article><sec><p id='p1'>" +
           EXAMPLE.replace("MoS2", "MoS<sub>2</sub>") + "</p></sec></article>")
    return Plan(Path(output), (
        fixture("synthetic-rate.pdf", pdf_bytes(EXAMPLE)),
        fixture("synthetic-native.xml", xml.encode()),
        fixture("synthetic-unbound.pdf", pdf_bytes(
            EXAMPLE.replace("Absolute ", "").replace("mmol/h", "mmol/g/h"))),
    ))
