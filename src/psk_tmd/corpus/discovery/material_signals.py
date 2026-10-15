import re

from dataclasses import (
    dataclass,
)


# ---------------------------------------------------------------------------
# MATERIAL SIGNAL RESULT
# ---------------------------------------------------------------------------
@dataclass(frozen=True)
class MaterialSignalResult:
    has_perovskite_signal: bool

    has_tmd_signal: bool

    matched_perovskite_terms: tuple[
        str,
        ...
    ]

    matched_abo3_formulas: tuple[
        str,
        ...
    ]

    matched_known_perovskite_formulas: tuple[
        str,
        ...
    ]

    matched_tmd_terms: tuple[
        str,
        ...
    ]

    # Formula signals are discovery vocabulary, not phase identification.
    requires_tmd_identity_review: bool = False

    @property
    def matched_perovskite_formulas(
        self,
    ) -> tuple[
        str,
        ...
    ]:
        """
        Compatibility alias.

        Only known oxide-perovskite formulas are returned here.
        Generic ABO3-like matches must not be interpreted as
        confirmed perovskite structures.
        """
        return (
            self.matched_known_perovskite_formulas
        )


# ---------------------------------------------------------------------------
# PEROVSKITE TERMS
# ---------------------------------------------------------------------------
PEROVSKITE_TERMS = (
    "perovskite",
    "perovskites",
    "perovskite-type",
    "perovskite type",
    "perovskite-like",
    "perovskite like",
)


# ---------------------------------------------------------------------------
# KNOWN OXIDE PEROVSKITE FORMULAS
# ---------------------------------------------------------------------------
KNOWN_OXIDE_PEROVSKITE_FORMULAS = (
    "BaTiO3",
    "BiFeO3",
    "CaTiO3",
    "LaCoO3",
    "LaFeO3",
    "LaNiO3",
    "PbTiO3",
    "SrTiO3",
)


# ---------------------------------------------------------------------------
# TMD TERMS
# ---------------------------------------------------------------------------
LEGACY_TMD_FORMULAS = (
    "MoS2", "WS2", "MoSe2", "WSe2", "MoTe2", "WTe2", "MoSSe", "WSSe",
)
GENERIC_TMD_TERMS = (
    "transition metal dichalcogenide",
    "transition metal dichalcogenides",
)
TMD_TERMS = tuple(formula.lower() for formula in LEGACY_TMD_FORMULAS) + GENERIC_TMD_TERMS

APPROVED_TMD_METALS = (
    "Ti", "Zr", "Hf", "V", "Nb", "Ta", "Cr", "Mo", "W",
    "Mn", "Tc", "Re", "Fe", "Ru", "Os", "Co", "Rh", "Ir",
    "Ni", "Pd", "Pt",
)
APPROVED_TMD_FORMULAS = tuple(
    f"{metal}{chalcogen}2"
    for metal in APPROVED_TMD_METALS
    for chalcogen in ("S", "Se", "Te")
)
_TMD_FORMULAS = tuple(dict.fromkeys((*LEGACY_TMD_FORMULAS, *APPROVED_TMD_FORMULAS)))
_SUBSCRIPT_DIGITS = str.maketrans("₀₁₂₃₄₅₆₇₈₉", "0123456789")


def _find_tmd_signals(text: str) -> tuple[tuple[str, ...], bool]:
    """Match bounded formulas; mis-cased new formulas are only possible signals.

    Keep legacy case-insensitive Mo/W aliases. New canonical element casing
    is distinguished from ambiguous text; neither establishes a TMD phase.
    """
    matches = []
    needs_review = False
    for formula in _TMD_FORMULAS:
        pattern = rf"(?<!\w){re.escape(formula)}(?!\w|\.[0-9])"
        exact = re.search(pattern, text)
        folded = re.search(pattern, text, re.IGNORECASE)
        if folded:
            term = (
                formula.lower()
                if exact or formula in LEGACY_TMD_FORMULAS
                else f"possible:{folded.group()}"
            )
            matches.append(term)
            if formula not in LEGACY_TMD_FORMULAS:
                needs_review = True
    matches.extend(find_matched_terms(text, GENERIC_TMD_TERMS))
    return tuple(matches), needs_review


# ---------------------------------------------------------------------------
# ABO3-LIKE FORMULA PATTERN
# ---------------------------------------------------------------------------
ABO3_FORMULA_PATTERN = re.compile(
    r"(?<![A-Za-z0-9])"
    r"([A-Z][a-z]?"
    r"[A-Z][a-z]?"
    r"O3)"
    r"(?![A-Za-z0-9])"
)


# ---------------------------------------------------------------------------
# NORMALIZE MATERIAL TEXT
# ---------------------------------------------------------------------------
def normalize_material_text(
    value: str,
) -> str:
    normalized = (
        value.translate(_SUBSCRIPT_DIGITS)
        .replace(
            "–",
            "-",
        )
        .replace(
            "—",
            "-",
        )
    )

    return " ".join(
        normalized.split()
    )


# ---------------------------------------------------------------------------
# FIND MATCHED TERMS
# ---------------------------------------------------------------------------
def find_matched_terms(
    text: str,
    terms: tuple[
        str,
        ...
    ],
) -> tuple[
    str,
    ...
]:
    normalized_text = (
        text.lower()
    )

    return tuple(
        term
        for term in terms
        if term in normalized_text
    )


# ---------------------------------------------------------------------------
# FIND ABO3-LIKE FORMULAS
# ---------------------------------------------------------------------------
def find_abo3_formulas(
    text: str,
) -> tuple[
    str,
    ...
]:
    matches = {
        match.group(
            1
        )
        for match in (
            ABO3_FORMULA_PATTERN
            .finditer(
                text
            )
        )
    }

    return tuple(
        sorted(
            matches
        )
    )


# ---------------------------------------------------------------------------
# FIND KNOWN PEROVSKITE FORMULAS
# ---------------------------------------------------------------------------
def find_known_perovskite_formulas(
    formulas: tuple[
        str,
        ...
    ],
) -> tuple[
    str,
    ...
]:
    known_formulas = set(
        KNOWN_OXIDE_PEROVSKITE_FORMULAS
    )

    return tuple(
        formula
        for formula in formulas
        if formula in known_formulas
    )


# ---------------------------------------------------------------------------
# DETECT MATERIAL SIGNALS
# ---------------------------------------------------------------------------
def detect_material_signals(
    value: str,
) -> MaterialSignalResult:
    text = (
        normalize_material_text(
            value
        )
    )

    matched_perovskite_terms = (
        find_matched_terms(
            text,
            PEROVSKITE_TERMS,
        )
    )

    matched_abo3_formulas = (
        find_abo3_formulas(
            text
        )
    )

    matched_known_perovskite_formulas = (
        find_known_perovskite_formulas(
            matched_abo3_formulas
        )
    )

    matched_tmd_terms, requires_tmd_identity_review = _find_tmd_signals(text)

    has_perovskite_signal = bool(
        matched_perovskite_terms
        or matched_abo3_formulas
    )

    has_tmd_signal = bool(
        matched_tmd_terms
    )

    return MaterialSignalResult(
        has_perovskite_signal=(
            has_perovskite_signal
        ),
        has_tmd_signal=(
            has_tmd_signal
        ),
        matched_perovskite_terms=(
            matched_perovskite_terms
        ),
        matched_abo3_formulas=(
            matched_abo3_formulas
        ),
        matched_known_perovskite_formulas=(
            matched_known_perovskite_formulas
        ),
        matched_tmd_terms=(
            matched_tmd_terms
        ),
        requires_tmd_identity_review=requires_tmd_identity_review,
    )

