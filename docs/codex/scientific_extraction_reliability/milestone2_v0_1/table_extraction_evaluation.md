# Table extraction evaluation

Original Paper0024 PDF10–11; source SHA256 `654ae1efc888a7438b670a9e25468725acf37ef6162e03508e078329d124d64d`. Compared with unchanged Milestone1 source-backed benchmark. Layout regions were independently reviewed against page geometry/source renders, not obtained by looking up expected values.

## Detection versus supported extraction

PyMuPDF line detection:0candidates onp10;1candidate onp11(Table4), with fragmented header/merged cells. Text strategy produces a false page-spanning candidate on each page, merging columns. Neither automatic result is accepted as a scientific table. Confirmed layouts are therefore supplied for all three tables. These results are **review-assisted extraction**, not fully automatic table recognition.

|Source|Items attempted|Correct values|Correct row/column|Correct source-unit association|Correct metric association|Unresolved/missing output|
|---|---:|---:|---:|---:|---:|---:|
|Table2|45|45/45|45/45|45/45|45/45|0|
|Table3 present work|12|9/12|9/12|9/12|9/12|3|
|Table4|24|24/24|24/24|24/24|24/24|0|
|Total|81|78/81|78/81|78/81|78/81|3|

Counts include qualitative cells.66numeric and12qualitative table candidates are recovered. No success percentage is necessary beyond these numerators/denominators.

Table2 retains five named sample rows, three pollutant groups and percentage/K/R² in every group. Seven R² entries have inverse-time units printed beside them; their raw units are preserved and flagged. Correct source transcription is not scientific dimensional approval. LM-1/CV0.072min−1 remains as printed; no replacement from endpoint degradation.

Table4 retains eight pH values, eight TOC values with shared ppm headers and all eight colour cells. Embedded font encoding damages “Initial”; source header text is retained and visual alias confirmation recorded. Pollutant row labels are not turned into catalyst sample identities. No ppm conversion or derived TOC reduction.

Table3 recovers four percentages, the explicitly paired effluent60min, and four shared Sunlight assertions under a human-confirmed merged present-work block. The three45min assignments require review: the brace layout is ambiguous and the parser deliberately leaves them absent. No duration is copied from another row or inferred from narrative. Selected cell geometry remains available; the excluded brace region requires inspection in the original PDF.

Eight separately evaluated comparison rows yield16numeric evidence candidates(percent/time), all marked cited_literature with explicit conflicts/review status. None is classified as a current-study experimental measurement. These16 are outside the81-item current-study benchmark denominator.

## Before/after interpretation

Before: accepted JSON had73/81 table-item destinations (all45Table2, all12Table3,16Table4); eight colour cells were absent. After:78/81 candidates from the review-assisted parser, including the eight missing colours, while three shared times are withheld. Historical73/81 is corpus coverage, not automated extraction accuracy. The old PDF text function has no structured-cell API; do not report a fictitious0%→100% automation improvement.

Incorrect row/column assignments among emitted candidates:0/78. Sample/test IDs assigned:0; therefore no sample-ID accuracy percentage is claimed. Labels are retained only when their role is explicit, and identities remain unlinked until separately supported. The three unresolved items are visible, not silently shifted or set to zero.

No source omissions were corrected in accepted snapshots. The new evidence is a benchmark result only.
