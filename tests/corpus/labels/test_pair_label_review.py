import pytest

from psk_tmd.common.constants import (
    ChargeTransferClass,
    LabelStatus,
    ManualReviewStatus,
    MechanismLabel,
)
from psk_tmd.common.models import (
    PairMechanismLabel,
)
from psk_tmd.corpus.labels.pair_label_review import (
    accept_pair_mechanism_label,
    exclude_pair_mechanism_label,
    mark_pair_mechanism_label_uncertain,
)


# ---------------------------------------------------------------------------
# MAKE PENDING LABEL
# ---------------------------------------------------------------------------
def make_pending_label(
) -> PairMechanismLabel:
    return PairMechanismLabel(
        pair_id="PAIR-0001",
        source_assessment_ids=[
            "MEA-0001",
        ],
        mechanism_normalized=(
            MechanismLabel.Z_SCHEME
        ),
        charge_transfer_class=(
            ChargeTransferClass
            .MEDIATED_RECOMBINATION
        ),
        has_disagreement=False,
    )


# ---------------------------------------------------------------------------
# ACCEPT PAIR LABEL
# ---------------------------------------------------------------------------
def test_accept_pair_label():
    label = accept_pair_mechanism_label(
        make_pending_label(),
        reviewer_notes=(
            "Mechanism and ML class "
            "confirmed."
        ),
    )

    assert (
        label.manual_review_status
        == ManualReviewStatus.REVIEWED
    )

    assert (
        label.label_status
        == LabelStatus.ACCEPTED
    )

    assert (
        label.mechanism_normalized
        == MechanismLabel.Z_SCHEME
    )

    assert (
        label.charge_transfer_class
        == (
            ChargeTransferClass
            .MEDIATED_RECOMBINATION
        )
    )


# ---------------------------------------------------------------------------
# ACCEPT LABEL WITH CURATOR OVERRIDE
# ---------------------------------------------------------------------------
def test_accept_pair_label_with_override():
    label = PairMechanismLabel(
        pair_id="PAIR-0001",
        source_assessment_ids=[
            "MEA-0001",
            "MEA-0002",
        ],
        mechanism_normalized=None,
        charge_transfer_class=None,
        has_disagreement=True,
    )

    reviewed = accept_pair_mechanism_label(
        label=label,
        mechanism_normalized=(
            MechanismLabel.TYPE_II
        ),
        charge_transfer_class=(
            ChargeTransferClass.TYPE_II
        ),
        reviewer_notes=(
            "Conflicting reports reviewed; "
            "Type-II retained."
        ),
    )

    assert (
        reviewed.mechanism_normalized
        == MechanismLabel.TYPE_II
    )

    assert (
        reviewed.charge_transfer_class
        == ChargeTransferClass.TYPE_II
    )

    assert (
        reviewed.has_disagreement
        is True
    )

    assert (
        reviewed.label_status
        == LabelStatus.ACCEPTED
    )


# ---------------------------------------------------------------------------
# CANNOT ACCEPT UNRESOLVED MECHANISM
# ---------------------------------------------------------------------------
def test_cannot_accept_unresolved_mechanism():
    label = PairMechanismLabel(
        pair_id="PAIR-0001",
        mechanism_normalized=None,
        charge_transfer_class=(
            ChargeTransferClass.TYPE_II
        ),
    )

    with pytest.raises(
        ValueError,
        match="resolved mechanism",
    ):
        accept_pair_mechanism_label(
            label
        )


# ---------------------------------------------------------------------------
# CANNOT ACCEPT WITHOUT ML CLASS
# ---------------------------------------------------------------------------
def test_cannot_accept_without_ml_class():
    label = PairMechanismLabel(
        pair_id="PAIR-0001",
        mechanism_normalized=(
            MechanismLabel.Z_SCHEME
        ),
        charge_transfer_class=None,
    )

    with pytest.raises(
        ValueError,
        match="charge-transfer class",
    ):
        accept_pair_mechanism_label(
            label
        )


# ---------------------------------------------------------------------------
# MARK PAIR LABEL UNCERTAIN
# ---------------------------------------------------------------------------
def test_mark_pair_label_uncertain():
    label = (
        mark_pair_mechanism_label_uncertain(
            make_pending_label(),
            reviewer_notes=(
                "Evidence is insufficient "
                "for final acceptance."
            ),
        )
    )

    assert (
        label.manual_review_status
        == ManualReviewStatus.REVIEWED
    )

    assert (
        label.label_status
        == LabelStatus.UNCERTAIN
    )


# ---------------------------------------------------------------------------
# EXCLUDE PAIR LABEL
# ---------------------------------------------------------------------------
def test_exclude_pair_label():
    label = exclude_pair_mechanism_label(
        make_pending_label(),
        reviewer_notes=(
            "Pair is outside the "
            "curated training scope."
        ),
    )

    assert (
        label.manual_review_status
        == ManualReviewStatus.REVIEWED
    )

    assert (
        label.label_status
        == LabelStatus.EXCLUDED
    )


# ---------------------------------------------------------------------------
# EXCLUSION REQUIRES NOTES
# ---------------------------------------------------------------------------
def test_exclusion_requires_notes():
    with pytest.raises(
        ValueError,
        match="requires reviewer notes",
    ):
        exclude_pair_mechanism_label(
            make_pending_label(),
            reviewer_notes="",
        )


# Policy characterization: expected violations remain ordinary test failures.
@pytest.mark.parametrize("mechanism", [MechanismLabel.UNKNOWN, None])
def test_accept_does_not_promote_unknown_or_none(mechanism):
    label = make_pending_label().model_copy(
        update={"mechanism_normalized": mechanism}
    )
    before = label.model_dump()
    try:
        reviewed = accept_pair_mechanism_label(label)
    except ValueError:
        # Refusing unresolved input is also consistent with non-promotion.
        pass
    else:
        assert reviewed.mechanism_normalized is mechanism
        assert reviewed.charge_transfer_class == label.charge_transfer_class
    finally:
        assert label.model_dump() == before


def test_accept_preserves_disagreement_without_explicit_resolution():
    label = make_pending_label().model_copy(
        update={"has_disagreement": True}
    )
    before = label.model_dump()
    reviewed = accept_pair_mechanism_label(
        label, reviewer_notes="Reviewed; evidential disagreement remains."
    )
    assert label.model_dump() == before
    # Expected policy failure: acceptance currently clears this flag.
    assert reviewed.has_disagreement is True


@pytest.mark.parametrize(
    "operation, expected_status",
    [
        (accept_pair_mechanism_label, LabelStatus.ACCEPTED),
        (mark_pair_mechanism_label_uncertain, LabelStatus.UNCERTAIN),
        (exclude_pair_mechanism_label, LabelStatus.EXCLUDED),
    ],
)
def test_review_preserves_identity_provenance_and_unrelated_fields(
    operation, expected_status
):
    label = make_pending_label().model_copy(
        update={
            "pair_id": "PAIR-0042",
            "source_assessment_ids": ["MEA-0042", "MEA-0043"],
            "reviewer_notes": "Previous review note.",
            "has_disagreement": operation is not accept_pair_mechanism_label,
        }
    )
    before = label.model_dump()
    reviewed = operation(label, reviewer_notes="Replacement review note.")
    assert reviewed is not label
    assert label.model_dump() == before
    assert reviewed.pair_id == before["pair_id"]
    assert reviewed.source_assessment_ids == before["source_assessment_ids"]
    expected = dict(before)
    expected.update(
        manual_review_status=ManualReviewStatus.REVIEWED,
        label_status=expected_status,
        reviewer_notes="Replacement review note.",
    )
    # Compare every field, including fields unrelated to the review operation.
    assert reviewed.model_dump() == expected


@pytest.mark.parametrize(
    "operation",
    [mark_pair_mechanism_label_uncertain, exclude_pair_mechanism_label],
)
@pytest.mark.parametrize("mechanism", [MechanismLabel.UNKNOWN, None])
def test_uncertain_and_excluded_preserve_unresolved_evidence(
    operation, mechanism
):
    label = make_pending_label().model_copy(
        update={
            "mechanism_normalized": mechanism,
            "charge_transfer_class": None,
            "has_disagreement": True,
        }
    )
    before = label.model_dump()
    reviewed = operation(label, reviewer_notes="Evidence remains unresolved.")
    assert label.model_dump() == before
    assert reviewed.mechanism_normalized is mechanism
    assert reviewed.charge_transfer_class is None
    assert reviewed.has_disagreement is True
    assert reviewed.pair_id == before["pair_id"]
    assert reviewed.source_assessment_ids == before["source_assessment_ids"]


@pytest.mark.parametrize(
    "operation",
    [accept_pair_mechanism_label, mark_pair_mechanism_label_uncertain],
)
def test_omitted_review_notes_replace_existing_notes_with_none(operation):
    label = make_pending_label().model_copy(
        update={"reviewer_notes": "Previous review note."}
    )
    before = label.model_dump()
    reviewed = operation(label)
    assert reviewed.reviewer_notes is None
    assert label.model_dump() == before
