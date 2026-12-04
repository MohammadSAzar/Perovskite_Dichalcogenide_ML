"""Artifact lifecycle tests; no private scientific files needed."""
import hashlib
import importlib.util
from pathlib import Path
import pytest

spec = importlib.util.spec_from_file_location('reference_integrity', Path(__file__).with_name('milestone2_reference.py'))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


def test_missing_historical_monitor_is_explicit_and_current_is_separate(tmp_path):
    current = tmp_path / m.CURRENT_QC
    current.parent.mkdir(parents=True)
    current.write_bytes(b'current decisions')
    original = {m.HISTORICAL_QC: m.HISTORICAL_QC_SHA256}
    with pytest.warns(RuntimeWarning, match='incomplete'):
        active, report = m.prepare_integrity(tmp_path, original)
    assert original == {m.HISTORICAL_QC: m.HISTORICAL_QC_SHA256}
    assert not report['historical_integrity_complete']
    assert report['unavailable_historical_artifacts'][0]['expected_sha256'] == m.HISTORICAL_QC_SHA256
    assert report['current_qc']['status'] == 'CURRENT_RUN_BASELINE_ONLY'
    m.verify_run_integrity(tmp_path, active)
    current.write_bytes(b'changed')
    with pytest.raises(AssertionError, match='Within-run'):
        m.verify_run_integrity(tmp_path, active)


def test_missing_required_artifact_fails(tmp_path):
    with pytest.raises(FileNotFoundError):
        m.prepare_integrity(tmp_path, {'required.pdf': 'a'*64})


def test_mismatch_and_historical_substitution_fail(tmp_path):
    path = tmp_path / m.HISTORICAL_QC
    path.parent.mkdir(parents=True)
    path.write_bytes(b'not historical workbook')
    with pytest.raises(AssertionError, match='Protected hash mismatch'):
        m.prepare_integrity(tmp_path, {m.HISTORICAL_QC: m.HISTORICAL_QC_SHA256})


def test_required_artifact_verified_and_mutation_detected(tmp_path):
    path = tmp_path / 'fixture.json'
    path.write_bytes(b'original')
    active, report = m.prepare_integrity(tmp_path, {'fixture.json': hashlib.sha256(b'original').hexdigest()})
    assert report['historical_integrity_complete']
    path.write_bytes(b'changed')
    with pytest.raises(AssertionError):
        m.verify_run_integrity(tmp_path, active)


def test_wrong_historical_identity_not_exempt(tmp_path):
    with pytest.raises(FileNotFoundError):
        m.prepare_integrity(tmp_path, {m.HISTORICAL_QC: 'a'*64})
