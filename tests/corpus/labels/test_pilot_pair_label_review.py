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
    review_pilot_labels,
)


# ---------------------------------------------------------------------------
# MAKE PILOT LABELS
# ---------------------------------------------------------------------------
def make_pilot_labels(
) -> list[
    PairMechanismLabel
]:
    return [
        PairMechanismLabel(
            pair_id="PAIR-0001",
            source_assessment_ids=[
                "MEA-0001",
            ],
            mechanism_normalized=(
                MechanismLabel.S_SCHEME
            ),
            charge_transfer_class=(
                ChargeTransferClass
                .MEDIATED_RECOMBINATION
            ),
        ),
        PairMechanismLabel(
            pair_id="PAIR-0002",
            source_assessment_ids=[
                "MEA-0002",
            ],
            mechanism_normalized=(
                MechanismLabel.TYPE_I
            ),
            charge_transfer_class=(
                ChargeTransferClass.TYPE_I
            ),
        ),
        PairMechanismLabel(
            pair_id="PAIR-0003",
            source_assessment_ids=[
                "MEA-0003",
            ],
            mechanism_normalized=(
                MechanismLabel.Z_SCHEME
            ),
            charge_transfer_class=(
                ChargeTransferClass
                .MEDIATED_RECOMBINATION
            ),
        ),
        PairMechanismLabel(
            pair_id="PAIR-0004",
            source_assessment_ids=[
                "MEA-0004",
            ],
            mechanism_normalized=(
                MechanismLabel.Z_SCHEME
            ),
            charge_transfer_class=(
                ChargeTransferClass
                .MEDIATED_RECOMBINATION
            ),
        ),
    ]


# ---------------------------------------------------------------------------
# REVIEW ALL PILOT LABELS
# ---------------------------------------------------------------------------
def test_review_all_pilot_labels():
    reviewed = review_pilot_labels(
        make_pilot_labels()
    )

    assert len(
        reviewed
    ) == 4

    for label in reviewed:
        assert (
            label.manual_review_status
            == ManualReviewStatus.REVIEWED
        )

        assert (
            label.label_status
            == LabelStatus.ACCEPTED
        )

        assert (
            label.reviewer_notes
            is not None
        )


# ---------------------------------------------------------------------------
# PILOT REVIEW PRESERVES LABEL VALUES
# ---------------------------------------------------------------------------
def test_pilot_review_preserves_label_values():
    reviewed = review_pilot_labels(
        make_pilot_labels()
    )

    lookup = {
        label.pair_id: label
        for label in reviewed
    }

    assert (
        lookup[
            "PAIR-0001"
        ].mechanism_normalized
        == MechanismLabel.S_SCHEME
    )

    assert (
        lookup[
            "PAIR-0002"
        ].charge_transfer_class
        == ChargeTransferClass.TYPE_I
    )

    assert (
        lookup[
            "PAIR-0003"
        ].charge_transfer_class
        == (
            ChargeTransferClass
            .MEDIATED_RECOMBINATION
        )
    )


# ---------------------------------------------------------------------------
# UNKNOWN PILOT PAIR FAILS
# ---------------------------------------------------------------------------
def test_unknown_pilot_pair_fails():
    labels = make_pilot_labels()

    labels.append(
        PairMechanismLabel(
            pair_id="PAIR-9999",
            mechanism_normalized=(
                MechanismLabel.TYPE_II
            ),
            charge_transfer_class=(
                ChargeTransferClass.TYPE_II
            ),
        )
    )

    with pytest.raises(
        ValueError,
        match=(
            "No explicit pilot review "
            "decision"
        ),
    ):
        review_pilot_labels(
            labels
        )


# ---------------------------------------------------------------------------
# MISSING PILOT PAIR FAILS
# ---------------------------------------------------------------------------
def test_missing_pilot_pair_fails():
    labels = (
        make_pilot_labels()[
            :-1
        ]
    )

    with pytest.raises(
        ValueError,
        match=(
            "missing from the input labels"
        ),
    ):
        review_pilot_labels(
            labels
        )


# Expected values are independent of the production note dictionary.
EXPECTED_PILOT_REVIEW = {
    "PAIR-0001": (
        MechanismLabel.S_SCHEME,
        ChargeTransferClass.MEDIATED_RECOMBINATION,
        "Curated pilot review confirms S-scheme mechanism and "
        "mediated-recombination ML class.",
    ),
    "PAIR-0002": (
        MechanismLabel.TYPE_I,
        ChargeTransferClass.TYPE_I,
        "Curated pilot review confirms Type-I mechanism and Type-I ML class.",
    ),
    "PAIR-0003": (
        MechanismLabel.Z_SCHEME,
        ChargeTransferClass.MEDIATED_RECOMBINATION,
        "Curated pilot review confirms Z-scheme mechanism and "
        "mediated-recombination ML class.",
    ),
    "PAIR-0004": (
        MechanismLabel.Z_SCHEME,
        ChargeTransferClass.MEDIATED_RECOMBINATION,
        "Curated pilot review confirms Z-scheme mechanism and "
        "mediated-recombination ML class.",
    ),
}


def test_pilot_review_preserves_all_four_records_and_replaces_notes():
    labels = [
        label.model_copy(update={"reviewer_notes": "Previous review note."})
        for label in make_pilot_labels()
    ]
    before = [label.model_dump() for label in labels]
    reviewed = review_pilot_labels(labels)
    assert [label.model_dump() for label in labels] == before
    assert [label.pair_id for label in reviewed] == list(EXPECTED_PILOT_REVIEW)
    for original, snapshot, result in zip(labels, before, reviewed):
        mechanism, charge_class, notes = EXPECTED_PILOT_REVIEW[result.pair_id]
        assert result is not original
        assert result.mechanism_normalized == mechanism
        assert result.charge_transfer_class == charge_class
        expected = dict(snapshot)
        expected.update(
            manual_review_status=ManualReviewStatus.REVIEWED,
            label_status=LabelStatus.ACCEPTED,
            reviewer_notes=notes,
        )
        assert result.model_dump() == expected


@pytest.mark.parametrize("index", [0, 2, 3], ids=["s-scheme", "z-scheme-3", "z-scheme-4"])
@pytest.mark.parametrize("field", ["mechanism_normalized", "charge_transfer_class"])
def test_pilot_mismatch_cannot_receive_fixed_confirmation(index, field):
    labels = make_pilot_labels()
    replacement = (
        MechanismLabel.TYPE_II
        if field == "mechanism_normalized"
        else ChargeTransferClass.TYPE_II
    )
    labels[index] = labels[index].model_copy(update={field: replacement})
    before = [label.model_dump() for label in labels]
    try:
        reviewed = review_pilot_labels(labels)
    except ValueError:
        # Rejecting inconsistent input is permitted; no new repair is prescribed.
        pass
    else:
        result = next(
            label for label in reviewed if label.pair_id == labels[index].pair_id
        )
        assert result.mechanism_normalized == labels[index].mechanism_normalized
        assert result.charge_transfer_class == labels[index].charge_transfer_class
        # Expected policy failure: current code attaches the contradictory note.
        assert result.reviewer_notes != EXPECTED_PILOT_REVIEW[result.pair_id][2]
    finally:
        assert [label.model_dump() for label in labels] == before


@pytest.mark.parametrize("mechanism", [MechanismLabel.UNKNOWN, None])
def test_pilot_unresolved_mechanism_cannot_receive_s_scheme_confirmation(mechanism):
    labels = make_pilot_labels()
    labels[0] = labels[0].model_copy(update={"mechanism_normalized": mechanism})
    before = [label.model_dump() for label in labels]
    try:
        reviewed = review_pilot_labels(labels)
    except ValueError:
        pass
    else:
        result = next(label for label in reviewed if label.pair_id == "PAIR-0001")
        assert result.mechanism_normalized is mechanism
        assert result.charge_transfer_class == labels[0].charge_transfer_class
        # UNKNOWN currently reaches acceptance and receives an S-scheme note.
        assert result.reviewer_notes != EXPECTED_PILOT_REVIEW["PAIR-0001"][2]
    finally:
        assert [label.model_dump() for label in labels] == before


def test_pilot_review_preserves_unresolved_disagreement():
    labels = make_pilot_labels()
    labels[0] = labels[0].model_copy(update={"has_disagreement": True})
    before = [label.model_dump() for label in labels]
    reviewed = review_pilot_labels(labels)
    assert [label.model_dump() for label in labels] == before
    result = next(label for label in reviewed if label.pair_id == "PAIR-0001")
    # A fixed pair-ID note is not an explicit resolution of this disagreement.
    assert result.has_disagreement is True
