"""Use local structured inputs read-only. Mutations stay in memory or tmp_path."""
import builtins
import copy
import io

import pytest

from scripts import build_consolidated_inventory as report


@pytest.fixture(scope="module")
def expected():
    return report.assemble()


def test_deterministic_generation(tmp_path):
    report.generate(tmp_path)
    original = [(tmp_path / name).read_bytes() for name in report.FILES]
    report.generate(tmp_path)
    assert original == [(tmp_path / name).read_bytes() for name in report.FILES]
    assert report.verify(tmp_path) == []
    path = tmp_path / report.FILES[0]
    path.write_bytes(original[0] + b" ")
    assert "noncanonical serialization" in report.verify(tmp_path)


def test_verify_read_only(tmp_path, monkeypatch):
    report.generate(tmp_path)

    def guarded(opener):
        def read_only(file, mode="r", *args, **kwargs):
            assert not set("wax+").intersection(mode), file
            return opener(file, mode, *args, **kwargs)
        return read_only

    with monkeypatch.context() as patch:
        for module in (builtins, io):
            patch.setattr(module, "open", guarded(module.open))
        assert report.verify(tmp_path) == []


@pytest.mark.parametrize("error,change", [
    ("canonical identity", lambda r,p,f: r.append(r[0])),
    ("canonical identity", lambda r,p,f: r.pop()),
    ("alias target", lambda r,p,f: p[4]["aliases"][0].update(canonical_paper_id=p[5]["paper_id"])),
    ("version equivalence", lambda r,p,f: p[1].update(version_equivalence="VERIFIED")),
    ("SI evidence", lambda r,p,f: p[1]["si"].update(dependency="EXPLICIT_DEPENDENCY")),
    ("finding reference", lambda r,p,f: p[1]["findings"].append("FND-099")),
    ("QC scope", lambda r,p,f: p[2]["qc"].pop()),
    ("QC scope", lambda r,p,f: p[2]["qc"][0].update(targets=["unsupported"])),
    ("Case47", lambda r,p,f: p[5]["qc"][0].update(case=47)),
    ("restriction ownership", lambda r,p,f: p[4]["restrictions"].pop()),
    ("restriction ownership", lambda r,p,f: p[5]["restrictions"].append(p[4]["restrictions"].pop())),
    ("unsupported approval", lambda r,p,f: r[-1].update(ml_eligibility="type_i")),
    ("ML population", lambda r,p,f: f["source_projection"]["frozen_summary"]["ChargeTransferClass_counts"].update(type_i=3,null=31)),
    ("accepted receipts", lambda r,p,f: f["transferred_receipts"]["T12"]["first34"].update(policy="replace")),
    ("registered source", lambda r,p,f: p[2]["original_document"].update(document_id=p[1]["document_id"])),
])
def test_reject_mutations(expected, error, change):
    inventory, register = copy.deepcopy(expected)
    rows = inventory["papers"]
    papers = {int(x["paper_id"][-4:]): x for x in rows if x["paper_id"].startswith("PAP-NC01-")}
    change(rows, papers, inventory)
    assert error in report.validate((inventory, register), expected)


def test_reverse_reference(expected):
    inventory, register = copy.deepcopy(expected)
    register["reverse"].pop("SCH-19")
    assert "reverse links" in report.validate((inventory, register), expected)
