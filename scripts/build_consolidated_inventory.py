"""Phase 1 reporting only. No scientific approval or live asset verification."""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "data/interim/corpus"
OUT = BASE / "consolidated_inventory_v0_1"
FILES = ("corpus_inventory.json", "findings_register.json")
HEAD = "6f631ba217e73ca0691642327a98f8c721e439e6"
LIT = "data/raw/literature/"
MANUAL = "21-Papers (Manual Downloads)"
ADDED = "8-Papers (Absents)"
FROZEN = "22-Papers (Stage20H)"
UNKNOWN = "NOT_ASSESSED"
NA = "NOT_APPLICABLE"
QC = "data/review/corpus/scientific_qc_review_v0_1/PSK_TMD_Scientific_QC_Review_Matrix_"
SOURCES = {
    "registry": "paper_document_registry_v0_1/registry_snapshot.json",
    "bibliography": "bibliographic_enrichment_v0_1/bibliographic_enrichment.json",
    "screening": "scientific_screening_v0_1/screening_snapshot.json",
    "corrections": "document_identity_corrections_v0_1/doi_corrections.json",
    "frozen": "stage20h_v0_1/stage20h_papers.json",
    "summary": "stage20h_v0_1/stage20h_summary.json",
}
ACCESS = "initial_access_records acquisition_decisions combined_policy_resolutions acquisition_blockers".split()
IDENTITIES = ("pilot", "batch02", "batch03", "batch04")
for group in IDENTITIES:
    SOURCES["identity_"+group] = f"document_identity_{group}_v0_1/document_identities.json"
for key in ACCESS:
    SOURCES[key] = f"access/pilot_v0_1/{key}.json"
TAGS = ["pilot", "validation"] + [f"batch{i:02}" for i in range(1, 8)]
for tag in TAGS:
    stem = "validation" if tag == "validation" else "extraction"
    SOURCES[tag] = f"scientific_extraction_{tag}_v0_1/{stem}_snapshot.json"


def read(key):
    return json.loads((BASE / SOURCES[key]).read_text(encoding="utf-8-sig"))


def pick(row, fields):
    return {k: row[k] for k in fields.split() if k in row}


def index(rows, field):
    result = {}
    for row in rows:
        key = row[field]
        if not key or key in result:
            raise ValueError(f"Missing or duplicate {field}: {key}")
        result[key] = row
    return result


# Transferred accepted T10/T11/T18 associations, never filesystem discovery.
LEGACY = {4: ("PPR-0002", "2019.Mao.pdf"), 5: ("PPR-0001", "2023.Qin.pdf"),
          6: ("PPR-0003", "2020.Jiang.pdf"), 9: ("PPR-0004", "2022.Rashki.pdf")}
HIST = dict(zip("07ce 81cc 7945 e5c3 47c0 fe43 f779 0e2e 8fd3 3b0a 9209 40d6 fb91 145e b52e 3ed4".split(),
                "2111.03139v1.pdf s41467-019-09339-y.pdf s41467-023-40591-5.pdf s42004-022-00707-2.pdf PMC10343622.html PMC13567041.xml PMC8953699.html".split() + [None]*9))
SI = "77e49d803e3f8a65 b1fed47b370d7bb0 40d679aa352a14ce fb915e834f86e90f NC01-0025 NC01-0026 e5c31c625454da8a".split()
# Explicit issue references from structured snapshots. No inference from counts.
SI_ISSUES = {2:4, 3:6, 4:7, 5:1, 8:3, 14:14, 15:15, 16:8, 17:2, 18:13, 20:12, 24:17, 26:17}
# T15 case -> original snapshot namespace and review number, including removed 47.
REVIEWS = """601 603 305 307 308 103 104 501 401 402 202 205 606 608 207 208 209 210 311 313
107 108 109 111 407 408 412 505 506 507 508 611 612 613 614 615 115 117 301 512
602 604 309 310 101 105 106 121 503 504 403 405 406 201 204 206 607 609 211 212 213 214
312 315 316 110 113 409 410 411 413 509 510 616 617 114 116 119 120 215 216 218 302 303 304 511 513 514
p08 p09 p10 p11 p12 p16 p17 p18 p19 p20 p02 p03 p04 p05 p06 p07 p13 p14 p15
v01 v02 v03 v04 v05 v06 v07 v08 v09 v10 p01 605 306 102 502 404 203 610 314 112 118 217 515""".split()
QUAL = {13:"Duplicate K14 reference XB06-MEASUREMENT-0022, retain one observation",
        25:"Approved unresolved_missing_SI composition", 47:"Removed invalid attribution, never reactivate",
        63:"Depends on Case62 attribution", 78:"Depends on Case46 attribution",
        88:"Later Case130 disposition, physical mixture uncertainty remains",
        90:"Q source verification follows earlier pending wording",
        111:"Finalization inferred from update request, CASES 110-111 - FINAL row 40",
        130:"Later disposition for Case88"}
AMB = {45,46,48,62}
UNRES = set(range(93,99)) | set(range(105,118))
LIMITS = {5:(1,[4]),16:(1,[9,10,11,13,14,15,17,18,19,21,22,23,24,25,26,27,33,34]),
          12:(2,[2,12,14]),14:(2,[20,22,24,26,28,33,35,37,39,41]),
          4:(3,list(range(11,17))),15:(3,[20,22,24,25,28,29]),
          9:(16,[18]),17:(17,[33,35])}


def review_key(code):
    prefix = {"p":"XP16-PENDING_REVIEWS","v":"XP17-PENDING_REVIEWS"}.get(code[0], "XB0"+code[0]+"-REVIEW")
    return prefix+"-00"+code[1:]


def decision(case, issue, pointer):
    status = "EXACT_LINK"
    if case in AMB:
        status = "AMBIGUOUS_LINK"
    elif case in UNRES:
        status = "UNRESOLVED_LINK"
    result = dict(case=case, issue=issue["review_id"], source=pointer, linkage=status,
                  matrix_row=case+int(case<47), targets=issue.get("affected_record_ids") or issue.get("test_ids") or "UNRESOLVED",
                  provenance=issue.get("provenance_ids", []))
    if case in AMB:
        result["competing_rationale_doi"] = "10.1016/j.colsurfa.2023.133096" if case==62 else "10.1021/acsanm.9b00098"
    if case in QUAL:
        result["qualification"] = QUAL[case]
    return result


def restrictions(n, positions):
    batch, nums = LIMITS.get(n, (0, []))
    for i in nums:
        mid = (f"XP{batch}-MEASUREMENTS-" if batch>7 else f"XB{batch:02}-MEASUREMENT-")+f"{i:04}"
        kind = "earlier_withheld" if batch>7 else "author_AQE" if n==4 else "author_kinetic_fit"
        yield dict(measurement_id=mid, source=positions[mid], origin=kind, status="WITHHELD")


def attach_snapshots(papers):
    coverage = {}
    cases = {review_key(c):i for i,c in enumerate(REVIEWS,1)}
    for tag in TAGS:
        raw = read(tag)
        d = raw.get("complex_paper_extraction",raw)
        coverage[tag] = {k:len(d[k]) for k in ("samples","tests","measurements","pending_reviews","provenance")}
        root = tag+"#"+("/complex_paper_extraction" if tag=="validation" else "")
        for i,x in enumerate(d["papers"]):
            p = papers[x["paper_id"]]
            p["snapshots"].append(dict(source=f"{root}/papers/{i}", version=raw["schema_version"], document_id=x["document_id"]))
            n = int(p["paper_id"][-4:])
            positions = {m["measurement_id"]:f"{root}/measurements/{k}" for k,m in enumerate(d["measurements"]) if m["paper_id"]==p["paper_id"]}
            p["restrictions"] = list(restrictions(n,positions))
        for i,x in enumerate(d["pending_reviews"]):
            p = papers[x["paper_id"]]
            pointer = f"{root}/pending_reviews/{i}"
            rid = x["review_id"]
            if tag=="batch07":
                p["batch07"].append(dict(issue=rid, source=pointer, status=x.get("status","NOT_REPORTED")))
            elif cases[rid]==47:
                p["removed"].append(dict(case=47,issue=rid,source=pointer,sheet="REMOVED CASE 47 - AUDIT!A5:R5",status="REMOVED",qualification=QUAL[47]))
            else:
                p["qc"].append(decision(cases[rid],x,pointer))
            n = int(p["paper_id"][-4:])
            if SI_ISSUES.get(n)==int(rid[-4:]):
                si = p["si"]
                si["issue_reference"] = pointer
                si["historical_limitation"] = rid
                si["dependency"] = "EXPLICIT_DEPENDENCY"
                si["historical_access"] = "UNRESOLVED" if n==16 else "HISTORICAL_LIMITATION"
                if n in (2,3,4,5,8,14,15,17,18,20,24,26):
                    si["existence"] = "EXPLICITLY_REPORTED"
    return coverage

# Accepted T19 reverse mappings. Values are FND suffixes.
LINKS = {
 "GAP": ["2 4 11","12","15","15","16","13 16","17","4 5 6 17","13","14","18","19"],
 "SCH": ["2 11 19","13 17","19","15 19","13 15 16","11 15 16","15 19","14","14 17 18","16","4 5 11 12 17 18","19","3 18 19","12 18 19","11 14 15","16","13 16 17","13","11 12","12 13 14 18"],
 "CI": ["3","3","3 4","3 4","2 3","4","5","6","4 11","7","11 12","11 12","12","13","7 10","11 14","19"]}
CHECKS = ["components","composition origin","loading denominator","experimental regimes","reported vs computed","formula and parents","SI provenance","conflicts","mechanism vs ML","QC lifecycle","missingness"]
CHECK_LINKS = ["11 15","15","15 16","16","13 16","13","4 5 17","12 18","14","11 12","18"]
# title | category | tasks | evidence | scope | fact | impact | safeguard | disposition | uncertainty | action | blocked | resolution
FINDINGS = """Repository baseline|reporting|01 02 03|T03 BL|repository|Historical receipt predates later work|Ignored assets outside Git status|Dated receipts|Retain chronology|MAP details unavailable|Record evidence dates when known|Live-state claims|Researcher checkpoint receipt
Canonical namespaces|prerequisite|04 05 06 10|registry|51 works|Four aliases and two corrections|Duplicate processing|Canonical crosswalk|Preserve namespaces|No new merges assessed|Keep original IDs|Unsupported merging|Unique referenced identities
Bibliographic qualifications|historical|05 06 07 18|registry bibliography corrections|0001 0002 0003 0015 0016 0018 0029|Year title author and DOI qualifications|Metadata replacement loses history|Parallel assertions|Retain differences|Version attribution unresolved|Preserve field sources|Unsupported replacement|Scoped bibliographic evidence
Document versions|restriction|07 10 11|registry frozen T07|all documents|No verified version equivalence|Evidence transfer risk|Per-document versions|Separate historical copies|Content equivalence unknown|Keep document provenance|Cross-version transfer|Version-specific verification
Supplementary coverage|restriction|08 09 10 11|T08 T18 snapshot references|SI-dependent claims|Seven filename associations|Incomplete evidence|Separate dependency and availability|Retain gaps|Individual mapping partial|Link supported references|Unsupported SI conclusions|Verified source and version
Eligibility and access|prerequisite|09|screening T09 access records|all works|17 historical pilot links reported|Possession cannot establish rights|Separate access policies|No new clearance|Current permissions unassessed|Retain failures and routes|Unauthorized automation or distribution|Applicable permission evidence
Physical integrity|historical|10 11|T11|78 instances|40 current baselines and four differing pairs|False corruption or identity claims|Exact paths|Preserve raw results|H15 difference unexplained|Reference receipts|Unsupported equivalence claims|Path-specific receipt
Protected assets|safeguard|12|T12 manifest|31 entries and Final|29 immutable matches|Unnoticed change|Immutable hashes and separate dynamic policy|Keep expectations|No fresh verification|Preserve separate monitors|Acceptance of unexplained immutable change|Researcher-reviewed integrity receipt
First34 unavailable|monitoring|12|T12 DR-017|historical workbook|Expected RuntimeWarning|Historical reproducibility limited|Exact monitoring exception|No substitution|Recovery unknown|Continue monitoring|Full historical reproduction claim|Exact approved recovery
Backup coverage|historical|13|T13|two archives|22 of 23 requested paths covered|Partial recovery|Scoped archive receipts|Preserve limits|Member crosswalk unavailable|Record coverage|Full recovery claim|Member-specific receipt
Granularity and attribution|restriction|14 15 16|frozen summary T15|families controls pairs and uncertain targets|Family and sample differ|Wrong target|Frozen field precedence|Isolate ambiguous identities|Target scope unresolved|Retain controls and unpaired records|Unsupported attribution|Source-supported mapping
QC authority|restriction|15 16|T15 Final|129 decisions and Batch07|P/Q govern scoped decisions|Incorrect application|Case dependencies and removal history|Integration not demonstrated|Four ambiguous and 19 unresolved|Protect lifecycle|Unqualified QC application|Reviewed application and isolation evidence
Derivation withholding|restriction|15 16 18|T15 T18 impact|restricted measurements|38 author fits and six author AQE|Incorrect quantitative release|Parent unit metric and context checks|Maintain withholding|Free text insufficient for machine checks|Separate author and machine origins|Unsupported quantitative reuse|Reviewed origin and operand evidence
Mechanism and ML|restriction|14 16|DR-006 frozen|sample family and pair labels|Four non-null ML records|False training assignments|Separate claims labels confidence and disagreement|Null remains unassigned|Training eligibility unassessed|Retain detailed labels and scope|Automatic Z/S or legacy class conversion|Explicit scoped scientific approval
Composition and preparation|development|14 15 16|models T15|components and synthesis|Site descriptions and steps exist|Loss of vacancies doping or sequence|Original formulas and procedures|Preserve denominator and origin|Multicomponent coverage partial|Retain nominal theoretical measured distinctions|Unsupported loading conversions|Source-backed preparation examples
Experimental context|development|15 16|models snapshots|tests and measurements|Reported groups differ from runs|Pseudoreplication and metric confusion|Conditions controls stimuli additives|Keep timepoints and original units|Independence unverified|Preserve basis and context|Unjustified pooling|Verified run and metric attribution
Multimodal attribution|development|15 16|evidence T15|tables figures series and SI|Review-assisted capabilities exist|Wrong point or series|Axis calibration and source locations|Keep uncertainty|Generalization unproven|Assess attribution and abstention|Unsupported numerical extraction claims|Independent held-out evidence
Missingness and conflict|development|14 15 16|models evidence T15|scientific statuses|Review may preserve uncertainty|False negatives|Conflict and missingness records|Separate zero unknown and withheld|Uniform enforcement incomplete|Retain competing assertions|Silent preference or imputation|Preserved scoped rationales
Contract compatibility|reporting|16 17 18 19|models T16 T19|pilot and snapshots|Contracts differ across generations|Lossy conversion|Versioned source references|Reporting only|Runtime migration and integration unverified|Document correspondence|Unsupported lossless migration claim|Reviewed compatibility evidence"""


def fids(numbers):
    return [f"FND-{int(n):03}" for n in numbers.split()]


def register():
    reverse = {f"{k}-{i:02}":fids(v) for k, rows in LINKS.items() for i,v in enumerate(rows,1)}
    checks = {}
    for letter, name, links in zip("abcdefghijk", CHECKS, CHECK_LINKS):
        status = "SUPPORTED_WITH_CONDITIONS" if letter in "fi" else "NOT_REPRESENTABLE" if letter=="j" else "PARTIALLY_SUPPORTED"
        checks[letter] = dict(requirement=name, status=status, findings=fids(links))
    earlier = {1:[f"MAP-{i:02}" for i in range(1,9)]+[f"P1-T03-RB-{i:03}" for i in range(1,4)],
               2:["LA-07"],7:[f"R11-{i:02}" for i in range(1,7)]}
    rows = []
    fields = "title category tasks evidence scope accepted_fact impact safeguard disposition uncertainty proposed_action blocked_operation resolution_evidence".split()
    for i,line in enumerate(FINDINGS.splitlines(),1):
        x = dict(zip(fields,line.split("|"),strict=True))
        fid = f"FND-{i:03}"
        x.update(finding_id=fid, tasks=["P1-T"+t for t in x["tasks"].split()],
                 original_ids=[k for k,v in reverse.items() if fid in v]+earlier.get(i,[]),
                 unrelated_work_may_proceed=True, proposed_priority="P0" if 11<=i<=14 else "P3" if i==9 else "P2" if i in (1,3,7,8,10,19) else "P1",
                 earliest_phase=1 if i<=10 or i==19 else 3 if i==17 else 2)
        rows.append(x)
    return dict(version="0.1",baseline=HEAD,origin="Transferred accepted P1-T19. Priorities and actions proposed only. MAP descriptions unavailable.",
                evidence_key={"Tnn":"Transferred task receipt", "BL":"docs/codex/history/PHASE1_REPOSITORY_BASELINE_RECEIPT.md",
                              "models":"src/psk_tmd/common/models.py","evidence":"src/psk_tmd/corpus/extraction/evidence.py",
                              "DR":"docs/codex/DECISION_REGISTER.md","other":"corpus_inventory.json sources, transferred_receipts and paper source pointers"},
                findings=rows, reverse=reverse, representability=checks, project_wide_blocker="NOT_ESTABLISHED")


def attach_access(by_doi):
    for name in ACCESS:
        for i,x in enumerate(read(name)):
            p = by_doi.get((x.get("doi") or "").lower())
            if p:
                item = pick(x,"access_id candidate_id provider_key access_status acquisition_route source_version full_text_available license decision route proposed_route automated_access_status tdm_status local_copy_status redistribution_status ai_use_status is_blocked url_verification_success")
                p["historical_access"].append(dict(item,source=f"{name}#/{i}"))


def assemble():
    corrections = read("corrections")
    reg = read("registry")
    bib = index(read("bibliography")["records"],"paper_id")
    screen = index(read("screening")["records"],"paper_id")
    findings = register()
    identities = {}
    for group in IDENTITIES:
        key = "identity_"+group
        for j,record in enumerate(read(key)):
            identities[f"data/interim/corpus/{SOURCES[key]}#/{j}"] = pick(
                record, "paper_id document_id local_path confirmed_doi doi_status source_version")
    papers = {}
    for key, rows in [("registry",reg["canonical_papers"]),("frozen",read("frozen"))]:
        for i,x in enumerate(rows):
            pid = x["paper_id"]
            old = key=="frozen"
            n = 0 if old else int(pid[-4:])
            doi = x["DOI" if old else "effective_doi"]
            directory = FROZEN if old else screen[pid]["registered_pdf_path"].replace("\\","/").split("/")[-2]
            filename = doi.replace("/",".")+".pdf"
            path = LIT+directory+"/"+filename if old else screen[pid]["registered_pdf_path"].replace("\\","/")
            b = bib[pid]
            doc = None if old else x["document_ids"][0]
            suffix = pid[4:]
            si = dict(existence=UNKNOWN,dependency=UNKNOWN,local_asset=UNKNOWN,content="NOT_PERFORMED",compatibility="NOT_VERIFIED")
            if suffix in SI:
                ext = "docx" if suffix==SI[0] else "pdf"
                si.update(presence="OBSERVED_PRESENT T10",integrity="T11 stable read",related_principal_document_id=doc or NA,local_asset=LIT+"SIs/"+filename[:-4]+"-SI."+ext,dependency="EXPLICIT_DEPENDENCY",association="T09-T11 filename only",registered_document_id="NOT_REPORTED")
            if n==25:
                si.update(existence="EXPLICITLY_REPORTED",issue_reference="batch01#/provenance/28")
            history = []
            if old and suffix in OLD_IDS and suffix[:4] in HIST:
                k = list(HIST).index(suffix[:4])+1
                stage = "a" if k<=7 else "f" if k<=11 else "g"
                other = HIST[suffix[:4]] or filename
                history.append(dict(path=f"data/interim/corpus/stage20{stage}_v0_1/documents/{other}",asset=f"H{k:02}",format=other.split(".")[-1],comparison="DIFFERENT_BYTES" if k in (5,6,7,15) else "BYTE_EQUIVALENT",source="T11/T18 C3"))
            if n in LEGACY:
                history.append(dict(path=LIT+LEGACY[n][1],comparison="BYTE_EQUIVALENT",source="T11/T18 C4",registered_document_id="NOT_REPORTED",related_principal_document_id=doc))
            version = x["source_version"] if old else x["document_versions"][0]["source_version"]
            kind = "PREPRINT" if "SSRN" in version or "arXiv" in version else "ACCEPTED_MANUSCRIPT" if "accepted" in version.lower() else "PROVISIONAL_VOR" if "publisher" in version.lower() and "pdf" in version.lower() else "UNKNOWN"
            p = dict(version_class=kind,paper_id=pid,doi=doi,title=x["title"],cohort=directory,
                     source=f"frozen#/{i}" if old else f"registry#/canonical_papers/{i}",
                     bibliography=dict(source=f"bibliography#/records/{list(bib).index(pid)}",historical_year=x.get("publication_year" if old else "primary_year"),
                        proposed_year=b["proposed_fields"]["proposed_primary_year"],proposed_title=b["proposed_fields"]["title"],conflicts=b["conflicts"],
                        prior=b["preserved_prior_discrepancies"],registry_flags=x.get("discrepancy_flags",NA)),
                     document_id=doc or NA,principal=path,format="PDF",presence="OBSERVED_PRESENT T10",
                     integrity="T11 stable read, historical comparison NOT_ASSESSED per path",
                     historical_instances=history,version=x["source_version"] if old else x["document_versions"][0]["source_version"],
                     version_equivalence="NOT_VERIFIED",si=si,current_clearance=UNKNOWN,historical_access=[],
                     aliases=[pick(a,"legacy_paper_id canonical_paper_id legacy_doi_preserved effective_doi status counts_as_additional_work") for a in reg["legacy_pilot_aliases"] if a["canonical_paper_id"]==pid],
                     corrections=[pick(a,"correction_id document_id previous_confirmed_doi previous_doi_status new_confirmed_doi evidence_type") for a in corrections if a["document_id"]==doc],
                     screening=NA if old else pick(screen[pid],"scientific_eligibility document_id study_application"),
                     frozen=pick(x,"priority_class P_level full_text_available provenance") if old else NA,
                     frozen_items=[],snapshots=[],qc=[],removed=[],batch07=[],restrictions=[],ml_eligibility=UNKNOWN)
            if not old:
                d = x["provenance"][0]
                p["screening_source"] = f"screening#/records/{list(screen).index(pid)}"
                p["identity_source"] = d["path"]+"#"+d["json_pointer"]
                p["original_document"] = identities[p["identity_source"]]
            if pid in papers:
                raise ValueError(f"Duplicate paper {pid}")
            papers[pid] = p
    by_doi = {p["doi"].lower():p for p in papers.values()}
    attach_access(by_doi)
    summary = read("summary")
    for i,x in enumerate(summary["human_adjudication_items"]):
        item = pick(x,"item_id kind resolution_status resolved_sample_id resolved_pair_ids")
        item["source"] = f"summary#/human_adjudication_items/{i}"
        item["disposition"] = "RESOLVED" if x["item_id"] in summary["resolved_blocking_human_adjudication_items"] else "NONBLOCKING" if x["item_id"] in summary["nonblocking_human_adjudication_items"] else "UNRESOLVED"
        by_doi[x["DOI"].lower()]["frozen_items"].append(item)
    coverage = attach_snapshots(papers)
    for p in papers.values():
        refs = set(fids("2 3 4 5 6 7 11 17 18 19"))
        if p["frozen"]!=NA:
            refs.update(fids("14 15"))
        if p["snapshots"]:
            refs.update(fids("12 15 16"))
        if p["restrictions"]:
            refs.update(fids("13"))
        p["findings"] = sorted(refs)
        p["gaps"] = [k for k,v in findings["reverse"].items() if k.startswith("GAP") and refs.intersection(v)]
        if not p["historical_access"]:
            p["historical_access"] = UNKNOWN
    for finding in findings["findings"]:
        finding["paper_scope_refs"] = sorted(p["paper_id"] for p in papers.values() if finding["finding_id"] in p["findings"])
    projected = dict(snapshot_counts=coverage, frozen_summary=pick(summary,"papers_total samples_total pair_records_total ChargeTransferClass_counts detailed_mechanism_positive_count"),
                     historical_access_papers=sum(p["historical_access"]!=UNKNOWN for p in papers.values()),
                     partial_si={k:sum(p["si"][k]!=UNKNOWN for p in papers.values()) for k in ("dependency","existence","local_asset")})
    return dict(version="0.1",baseline=HEAD,source_projection=projected,sources={k:"data/interim/corpus/"+v for k,v in SOURCES.items()},
                policy=POLICY,transferred_receipts=RECEIPTS,papers=list(papers.values())), findings

POLICY = {
 "scope":"Phase 1 reporting only. No scientific release, permission, training or publication approval.",
 "bibliography":"Registry effective DOI and frozen DOI retained. Corrections by document_id. Proposed enrichment year never replaces historical year. Null source fields retained.",
 "access":"Historical exact DOI links only. No matching projected record means NOT_ASSESSED, never denial or permission.",
 "si":"T08 totals aggregate only. Explicit snapshot issue links and T09 filename associations partial. No association implies no absence. Historical access failures remain.",
 "qc":"Transferred T15/T18 Case to review mapping. Final REVIEW MATRIX P/Q govern within scope. O historical. Exact links never authorize release. Removed audit separate.",
 "restrictions":"T15/T18 C5 IDs joined to snapshot owners. Shared provenance or test is not a direct QC decision. Never sum overlapping issue groups.",
 "missingness":"UNKNOWN fact unknown, NOT_REPORTED absent from source, NOT_AVAILABLE unavailable evidence, NOT_APPLICABLE outside scope, NOT_ASSESSED no assessment, UNRESOLVED disputed link, WITHHELD restricted use.",
 "frozen":"Keep sample/family, pair, controls, author claims, reviewed labels, ML classes, confidence, disagreement and eligibility separate. No automatic mapping.",
 "precedence":"Snapshot membership and screening by paper_id. Historical document assertions remain independent of later T10 availability.",
}
RECEIPTS = {
 "origin":"Transferred accepted conversation evidence P1-T01–T19 and T20 brief, not fresh verification",
 "T04-T09":dict(works=51,stage20h=22,manual=21,additions=8,aliases=4,corrections=2,registered=29,include=24,exclude=5,access_pilot=17,
                si_aggregate_only=dict(explicit=21,unknown=30,dependencies=22,filename_links=7,without_new_filename=15)),
 "T10-T11":dict(principal=51,historical=16,legacy=4,si=7,stable=78,bytes=474943704,matches=38,baselines=40,mismatches=0,
                 unique_digests=62,matching_groups=16,equal_pairs=16,different_pairs=4,H15="Historical hash matched. Different PDF bytes from P46. Cause not assessed."),
 "T12":dict(manifest="docs/codex/scientific_extraction_reliability/v0_1/source_manifest.json",entries=31,immutable_matches=29,
            evolving="scripts/validate_scientific_extraction.py DYNAMIC_BASELINE",
            final=dict(path=QC+"Final.xlsx",size_bytes=390879,sha256="187141de937b07254bff0c7cee8609b00604fd4b6f23ca959434355aae5448e1",status="CURRENT_QC_VERIFIED"),
            first34=dict(path=QC+"First34_Adjudicated.xlsx",size_bytes=70471,sha256="f8ac96e9d1ea1b397ead0a3c97474767219e9da768d910fd4f68e081b694edf1",status="HISTORICAL_ARTIFACT_UNAVAILABLE",policy="Monitoring only. RuntimeWarning. No substitution.")),
 "T13":dict(archives=["psk-tmd-ml_task27_24paper_checkpoint.zip","corpus_identity_checkpoint_v0_1.zip"],crc_entries=51,size_matches=49,sha256_matches=23,distinct_matches=22,requested=23,missing="First34",member_mapping="NOT_ASSESSED",scope="Partial recovery only"),
 "T14":{"papers":22,"full_text":21,"metadata_only":1,"samples_or_reviewed_families":36,"pairs":28,
        "Non-unknown reviewed detailed mechanism labels":8,"unknown_detailed":28,"non_null_ml":4,"ml_classes":{"type_i":2,"type_ii":1,"schottky":1},"null_ml":32,"resolved":5,"caveats":12},
 "T15":dict(snapshots=9,papers=24,samples=201,tests=748,measurements=477,issues=148,provenance=167,
            qc=129,qc_papers=21,exact=106,ambiguous=4,unresolved=19,removed=47,batch07=18,author_fits=38,author_aqe=6,earlier_withheld=3,
            integration="NOT_DEMONSTRATED",publication="NOT_READY",historical_coverage="46 works, heterogeneous records, no independence or completeness claim",
            impact="docs/codex/scientific_extraction_reliability/task30_closure_v0_1/final_validator_impact.csv",
            direct_overlap={"66":"XB01 0027","24":"XB01 0033–0034","43":"XB03 0011–0016","63":"XB03 0020 0022 0024 0025 0028 0029"},
            contextual_only="T15 test links include 55,15,17,62,126. Earlier withheld XP16 0018 shares provenance with 89/93/96/98, XP17 0033 with 109 and 0035 with 110/111."),
}

# Independent T18 identity and membership receipts used only in validation.
OLD_IDS = """145e49df49989879 77e49d803e3f8a65 b1fed47b370d7bb0 9a53860da6901989 caf9f46fc1277429 8fd3f78ce093fd78 3b0ae7ded6b9ddc7 3ed4c3d2539eb687 0e2e277600e3fa45 07ce0f9e5122e5ed 9209264edd99b40c 40d679aa352a14ce fb915e834f86e90f 81cc5e330f0f7213 79459020edec4054 e5c31c625454da8a b52e472575c22f6a 82188223f1dfb683 47c058b191808bee fe434283811af200 f779eb5b1a2e625a 81ddc60b034d88b8""".split()
MEMBERS = [[27,11,9],[17],[5,16,25],[12,14,26],[28,4,15],[8,18],[6,19,29],[2,13,24],[3,20,21]]
CASE_OWNERS = {
 2:"1 2 41 42 119",4:"3 4 5 43 44 120",5:"6 7 45 46 48 121",6:"8 49 50 122",8:"9 10 51 52 53 123",
 9:"89 90 91 92 93 94 95 96 97 98",11:"99 100 101 102 103 104 105 106 107",12:"11 12 54 55 56 124",
 13:"13 14 57 58 125",14:"15 16 17 18 59 60 61 62",15:"19 20 63 64 65 126",16:"21 22 23 24 66 67 127",
 17:"108 109 110 111 112 113 114 115 116 117",18:"25 26 27 68 69 70 71",19:"28 29 30 31 72 73",
 24:"32 33 34 35 36 74 75",25:"37 38 76 77 78 79 128",26:"80 81 82 129",27:"118",28:"39 83 84 85",29:"40 86 87 88 130"}


def encode(obj):
    return (json.dumps(obj,ensure_ascii=False,sort_keys=True,indent=2,allow_nan=False)+"\n").encode("utf-8")


def validate(objects, expected):
    inv, reg = objects
    rows = inv["papers"]
    errors = []
    def check(ok, label):
        if not ok and label not in errors:
            errors.append(label)
    ids = {"PAP-"+s for s in OLD_IDS} | {f"PAP-NC01-{n:04}" for n in range(1,30)}
    check(len(rows)==51 and {p["paper_id"] for p in rows}==ids,"canonical identity")
    check(len({p["doi"].lower() for p in rows})==51,"DOI uniqueness")
    targets = index(expected[0]["papers"],"paper_id")
    projection = inv["source_projection"]
    counts = projection["snapshot_counts"]
    check(set(counts)==set(TAGS) and [sum(d[k] for d in counts.values()) for k in
          ("samples","tests","measurements","pending_reviews","provenance")]==[201,748,477,148,167],"snapshot units")
    frozen = projection["frozen_summary"]
    check([frozen[k] for k in ("papers_total","samples_total","pair_records_total","detailed_mechanism_positive_count")]==[22,36,28,8],"frozen units")
    check({k:v for k,v in frozen["ChargeTransferClass_counts"].items() if v}=={"type_i":2,"type_ii":1,"schottky":1,"null":32},"ML population")
    check(inv["transferred_receipts"]==RECEIPTS,"accepted receipts")
    check(projection["partial_si"]["dependency"]<=22 and projection["partial_si"]["existence"]<=21,"SI aggregate boundary")
    fset = {f"FND-{i:03}" for i in range(1,20)}
    check(len(reg["findings"])==19 and {x["finding_id"] for x in reg["findings"]}==fset,"finding IDs")
    check(reg["reverse"]==expected[1]["reverse"] and reg["representability"]==expected[1]["representability"],"crosswalk")
    paths, docs, issues, items = [], [], [], []
    for p in rows:
        pid = p["paper_id"]
        if pid not in targets:
            continue
        ref = targets[pid]
        n = int(pid[-4:]) if pid.startswith("PAP-NC01-") else 0
        check(p["cohort"]==(FROZEN if not n else ADDED if 4<=n<=11 else MANUAL),"cohort")
        check(p["principal"].lower()==(LIT+p["cohort"]+"/"+p["doi"].replace("/",".")+".pdf").lower(),"principal association")
        check(p["bibliography"]==ref["bibliography"],"bibliography")
        check(p["version_equivalence"]=="NOT_VERIFIED","version equivalence")
        check(p["si"]==ref["si"] and (p["si"]["local_asset"]!=UNKNOWN)==(pid[4:] in SI),"SI evidence")
        check(set(p["findings"])<=fset and set(p["gaps"])<=reg["reverse"].keys(),"finding reference")
        check(p["ml_eligibility"]==UNKNOWN and p["current_clearance"]==UNKNOWN,"unsupported approval")
        check(p["aliases"]==ref["aliases"] and [a["legacy_paper_id"] for a in p["aliases"]]==([LEGACY[n][0]] if n in LEGACY else []),"alias")
        check(all(a["canonical_paper_id"]==pid and a["effective_doi"].lower()==p["doi"].lower() and a["counts_as_additional_work"] is False for a in p["aliases"]),"alias target")
        check([c["correction_id"] for c in p["corrections"]]=={3:["DOI-CORR01-0002"],18:["DOI-CORR01-0001"]}.get(n,[]) and all(c["new_confirmed_doi"]==p["doi"] and c["previous_confirmed_doi"] is None for c in p["corrections"]),"correction")
        if n:
            docs.append(p["document_id"])
            original = p["original_document"]
            check(original["document_id"]==p["document_id"] and original["paper_id"] in (None,pid)
                  and original["local_path"].replace("\\","/").lower()==p["principal"].lower(),"registered source")
            group, seq = ("PILOT01",n) if n<=3 else ("BATCH02",n-3) if n<=8 else ("BATCH03",n-8) if n<=16 else ("BATCH04",n-16)
            check(p["document_id"]==f"DOC-{group}-{seq:04}","document ownership")
            check(p["screening"]["document_id"]==p["document_id"] and p["screening"]["scientific_eligibility"]==("EXCLUDE" if n in (1,7,10,22,23) else "INCLUDE"),"screening")
        else:
            check(p["screening"]==NA and p["frozen"]["full_text_available"]==(pid!="PAP-81ddc60b034d88b8"),"frozen scope")
        check([x["source"].split("#")[0] for x in p["snapshots"]]==[t for t,ns in zip(TAGS,MEMBERS) if n in ns] and all(x["document_id"]==p["document_id"] for x in p["snapshots"]),"snapshot membership")
        check(p["qc"]==ref["qc"] and sorted(x["case"] for x in p["qc"])==sorted(map(int,CASE_OWNERS.get(n,"").split())),"QC scope")
        check([x["case"] for x in p["removed"]]==([47] if n==5 else []) and all(x["case"]!=47 for x in p["qc"]),"Case47")
        check(p["restrictions"]==ref["restrictions"] and len(p["restrictions"])==len(LIMITS.get(n,(0,[]))[1]),"restriction ownership")
        check(not p["batch07"] or n in (3,20,21),"Batch07 scope")
        issues.extend(x["issue"] for k in ("qc","removed","batch07") for x in p[k])
        items.extend(p["frozen_items"])
        paths.extend([p["principal"]]+[a["path"] for a in p["historical_instances"]])
        if p["si"]["local_asset"]!=UNKNOWN:
            paths.append(p["si"]["local_asset"])
    check(len(set(paths))==len(paths)==78 and len(set(docs))==29,"asset identities")
    check({x["case"] for p in rows for x in p["qc"]}==set(range(1,131))-{47}
          and sum(bool(p["qc"]) for p in rows)==21,"active decisions")
    check(set(reg["reverse"])=={f"{prefix}-{i:02}" for prefix,last in (("GAP",12),("CI",17),("SCH",20))
          for i in range(1,last+1)} and all(v and set(v)<=fset for v in reg["reverse"].values()),"reverse links")
    check(sum(len(p["historical_instances"]) for p in rows if p["frozen"]!=NA)==16 and
          sum(len(p["historical_instances"]) for p in rows if p["frozen"]==NA)==4,"historical categories")
    check([sum(x["linkage"]==s for p in rows for x in p["qc"]) for s in ("EXACT_LINK","AMBIGUOUS_LINK","UNRESOLVED_LINK")]==[106,4,19],"QC linkage")
    check([sum(x["origin"]==s for p in rows for x in p["restrictions"]) for s in ("author_kinetic_fit","author_AQE","earlier_withheld")]==[38,6,3],"restriction types")
    check(len(issues)==len(set(issues))==148 and sum(len(p["batch07"]) for p in rows)==18,"review population")
    check(len({x["item_id"] for x in items})==17 and [sum(x["disposition"]==s for x in items) for s in ("RESOLVED","NONBLOCKING")]==[5,12],"frozen adjudication")
    check(encode(objects)==encode(expected),"source or receipt difference")
    return errors


def generate(directory=OUT):
    objects = assemble()
    directory.mkdir(parents=True,exist_ok=True)
    if directory.resolve()!=directory.absolute():
        raise ValueError("Redirected output directory")
    for name in FILES:
        path = directory/name
        if path.is_symlink() or (path.exists() and (not path.is_file() or path.stat().st_nlink!=1)):
            raise ValueError("Unsafe output path")
    for name,obj in zip(FILES,objects):
        (directory/name).write_bytes(encode(obj))


def verify(directory=OUT):
    raw = [(directory/name).read_bytes() for name in FILES]
    objects = tuple(json.loads(data) for data in raw)
    errors = validate(objects,assemble())
    if raw != [encode(x) for x in objects]:
        errors.append("noncanonical serialization")
    return errors


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode",choices=["generate","validate"])
    mode = parser.parse_args().mode
    try:
        if mode=="generate":
            generate()
            errors = []
        else:
            errors = verify()
    except (ValueError,TypeError,KeyError,IndexError,AttributeError,OSError) as exc:
        errors = [str(exc)]
    print(json.dumps(dict(mode=mode,scope="reporting only",files=FILES,issues=errors)))
    raise SystemExit(int(bool(errors)))
