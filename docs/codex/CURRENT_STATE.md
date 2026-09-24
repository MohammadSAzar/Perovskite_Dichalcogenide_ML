# Current state — handoff snapshot (2026-09-24)

This is a **historical handoff snapshot**, not a substitute for inspecting the repository and current generated files. Update it only following a reviewed milestone; do not overwrite the underlying evidence to match this summary.

## Frozen discovery pilot
`pilot_v0_1`: 954 raw hits → 373 unique → 25 PASS, 5 REVIEW, 343 REJECT; 30 actionable. Discovery screening/association-QC pilot is frozen. Do not rerun discovery API calls without approval.

## Access and policy
30 initial access records; OpenAlex pilot: 30/30 successful calls, 55 access-evidence records initially. Nine OA/access candidates entered the review queue. One manually verified article-specific arXiv CC BY 4.0 license was added programmatically as `AEV-000056` for `ACC-000021` / `CND-000143` (arXiv `2111.03139`); augmented evidence count = 56. The license assessment was rebuilt to 8 assessments. Provider policy evidence count = 10; arXiv automated access for this pilot is recorded as **conditional**, not blanket TDM permission. Combined policy and OA eligibility were regenerated.

OA eligibility output, as reported by the researcher:
- 9 resolved; 6 marked eligible for OA acquisition; 2 verified PDFs.
- `automated`: **2** (`ACC-000021` arXiv repository, `ACC-000024` Springer Nature publisher OA).
- `manual_review`: **7**.
- Other sources, including MDPI URLs returning HTTP 403 to automated verification, remain unresolved for unattended acquisition. Do not bypass those 403 responses.

These classifications are **pilot decisions based on existing evidence**, not a promise that the URLs or permissions remain unchanged at download time.

## Elsevier and alternative platforms
Elsevier official Article Retrieval API was tested for `ACC-000003` / DOI `10.1016/j.aiepr.2025.11.005`. It returned HTTP 403 on a regular connection, university VPN, and on campus. Do not infer a definite cause or attempt to bypass; the institutional/entitlement route remains unresolved/restricted. No further Elsevier live API work without a new, approved rationale. Zendy and SCiNiTO are not required production acquisition dependencies.

## Current task boundary
**Next proposed unit**: safe OA PDF downloader with SHA-256 and provenance; **not yet authorized for live download**. Existing suggested code from previous chat is not proof that downloader files were created: inspect the real repo first. The first Codex task is a read-only context/repository audit. Only afterward propose a narrowly scoped implementation, run mocked tests, report the actual outputs, and stop before any live download. Verify raw full-text paths are Git-ignored without showing secret files.

## Reproducibility follow-up
Verify the real dependency manifest (do not guess its name) and ensure locally installed `python-dotenv` and `certifi` are captured appropriately if used by project code. `.env` is private; never read or display it.
