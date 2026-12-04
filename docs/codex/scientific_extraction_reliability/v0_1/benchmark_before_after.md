# Baseline inventory; improvement results not yet available

|Metric|Baseline|After Milestone1|
|---|---:|---:|
|Reference source items|91|91|
|Numeric source assertions in reference|79|79|
|Explicit review cases (not numeric ground truth)|5|5|
|Reference items with existing JSON destination|81/91|81/91|
|Numeric items with existing JSON destination|77/79|77/79|
|Missing qualitative colour cells|8|8|
|Missing printed R² annotations|2|2|
|New corpus measurements|0|0|

These are accepted-snapshot coverage counts, not automated extraction success rates. All45 Table2 numbers already have accepted destinations; this task has not recovered missing cells into the corpus. The existing PDF text function returns blocks/pages, not structured table values. No comparable automated extractor baseline exists; reporting0%→100% would be misleading.

Improved table extraction, figure-label detection, calibrated point estimates, metric/unit precision and derived pass/fail statistics are **not measured yet**. No claim of correct automatic sample links is made. Figure11 has researcher-estimated endpoints, not exact numeric ground truth. Report tolerances and calibration separately in Milestone2.

Baseline focused tests:112 passed. Contract-focused tests are recorded in the final handoff after execution. Passing tests validate software representation, not scientific conclusions.
