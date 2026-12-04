# Offline Sandbox dependency plan — Stage 8

**COMPLETE planning report. Bundle NOT ACQUIRED / NOT VERIFIED; installation and test execution NOT READY.**
Date: 2026-09-29. Only this report is authorized for creation. No acquisition, copying, environment provisioning, Python/pip, test, build, Sandbox launch, research-data access or refactoring was performed.

## A. Baseline and approved alternative continuity

Repository: D:\PhD\Implement\psk-tmd-ml.
Branch: main.
HEAD: 9f2544bdeea65eb1907b227adf7eca12e53fe5f9.
Full status initially: ahead of local origin/main by one commit; no staged or unstaged tracked changes; reports 01–07 are the seven untracked files. No fetch occurred.

The researcher explicitly approved comparison against local Git HEAD in place of the unavailable historical per-file SHA-256 manifest. The exact C001–C206 current-path rows of the completed Stage 4 map were reused, not reinventoried as a new audit. Those rows consolidate Stages 1–3. Current src/tests/scripts Python paths, including hidden/untracked paths through a Force filesystem enumeration, equal that saved path set: **79 source + 77 test + 50 script = 206**. No extra/missing Python path. Each exact HEAD:path resolved to a tracked blob.

Results of full-content comparison:

| Check | Count |
|---|---:|
| Raw byte-for-byte matches to HEAD | 11 |
| Git check-in-filtered matches to HEAD | 206 |
| Raw mismatches explained exclusively by CRLF-to-LF conversion | 195 |
| Unexplained differences / filtered mismatches | 0 |

For each exact path, git hash-object --path=<path> -- <path> was compared to git rev-parse HEAD:<path>, with no -w. Independently, git cat-file blob HEAD:<path> output was captured through a binary stream, and the working file was read as bytes. Raw arrays were compared through lossless Base64 equality. For each raw mismatch, only a CR byte immediately followed by LF was removed in memory; the complete resulting byte array equaled the unmodified HEAD blob. No decoding, whitespace stripping, encoding/BOM conversion, normalized copy, Git configuration change or file write was used. This proves more than a clean Git status.

Root .gitattributes contains * text=auto and explicit *.py text eol=lf (also lf rules for md/txt/toml/yml/yaml). No nested .gitattributes was returned under src/tests/scripts; the scoped .git/info/attributes read had no contents returned. Effective git check-attr for all 206 exact paths reports text=set and eol=lf; filter, working-tree-encoding and ident are unspecified for every path. check-attr --all returned only text/eol. System Git configuration declares core.autocrlf=true. No explicit core.eol, core.safecrlf or core.attributesfile appeared in the selected effective-settings query. LFS clean/smudge/process/required settings exist in system Git configuration but **no selected Python path has filter=lfs**, and no LFS process was invoked by these comparisons.

One preliminary PowerShell pipeline to check-attr --stdin appended CR characters to the input path names. Its output was also truncated. It was rejected as evidence and replaced by argument-list check-attr over all exact paths, including --all. The corrected attributes were checked before invoking any path filter. This was an inspection transport issue, not a repository discrepancy.

**Current code is equivalent to local HEAD under verified Git line-ending normalization. The original historical raw SHA-256 manifest remains unavailable. Ignored research data is not verified by Git.** No claim is made that old raw hashes were recovered or that research artifacts were unchanged.

Reports 01–07 independently match their documented hashes:

| Report | SHA-256 |
|---|---|
| 01_repository_baseline.md | B04617CB0215E8379EAC82322FF1FABBB701D8D3C5630F60C71AF63AFD58D5D1 |
| 02_source_test_dependencies.md | 7FFE64884E93516810A777496A1D9F6C4B1DB6E107AB0A73B417F7833D608A1A |
| 03_script_dependencies.md | 510CE12EC3D1DC59BC60615F68BF7A50DC91048C814609F31C05820DBEB5ED37 |
| 04_migration_plan.md | F82EBFFC746275BAF06F340D041D032594768B77DD2A291C5E7EF0045DBD51B7 |
| 05_validation_preflight.md | 8FD8A6E355AAB98743C6C858631403D91C2834FEEFAB56133070AF6313C81B8E |
| 06_disposable_isolation_feasibility.md | 57E00361BA570BBEC033EF82F2BA6C42543E85D09C35271FEDEA17D8D6E02E85 |
| 07_canary_trial_design.md | E5A804B4DE13A93AE3A30A0AC0C05A163F7BF4753B362588185584A1A36387AF |

Guidance read: AGENTS.md and docs/codex/PROJECT_CONTEXT.md, SCIENTIFIC_RULES.md, CURRENT_STATE.md, WORKFLOW_PROTOCOL.md, REFACTORING_RULES.md. Reused completed reports 04–07, especially 04 C/F, 05 sections 2–3, 06 D/E and 07 evidence/outcome/approval requirements. The Stage 2 saved ledger was consulted only for missing dependency/import context. Historical inventories, migration plans and reports were not rewritten.

### A1. Researcher-supplied new Sandbox evidence

The researcher reports a restricted Windows Sandbox launch with networking/clipboard disabled, no original repository mapped, a PSF-signed Python 3.10.11 AMD64 installer transferred through a dedicated read-only mapping with equal SHA-256, and Python 3.10.11/pip 23.0.1 running in Sandbox. Accept this as supplied evidence; this task did not reproduce it or inspect an installer.

This updates the earlier reports' lack of established Sandbox availability; it does not retroactively change their observations or complete Stage 7's AppContainer trial. AppContainer is not a prerequisite automatically imposed on the selected Sandbox plan. Neither the supplied observations nor this plan establishes comprehensive isolation, absence of every host channel, or readiness for V0-B. Exact installer digest/signature evidence, Sandbox configuration and runtime evidence must be attached to the future bundle record; no digest is invented here.

## B. Declarations versus observed installation metadata

pyproject.toml declares project psk-tmd-ml==0.1.0, requires-python >=3.10, setuptools.build_meta backend, build requirements setuptools>=68 and wheel, src package discovery, and pytest testpaths=[tests], pythonpath=[src]. It declares **no project dependencies or test extra**. A successful project installation or pip check therefore cannot establish all imports required by this code.

requirements.txt pins the 16 third-party distributions in C and contains one editable VCS requirement:
commit 413ff22abdb1a2430c599a2e3faba095b211e001, egg psk_tmd_ml, in the project's GitHub repository. This differs from current HEAD 9f2544bdeea65eb1907b227adf7eca12e53fe5f9. Difference is not proof of ancestry. Preserve requirements as reference only; do not install it, resolve its URL or invoke Git/VCS during provisioning.

Stage 5's static METADATA observations match these 16 pins and psk-tmd-ml==0.1.0. They describe the old host venv's metadata, not a solver result, artifact provenance, wheel ABI verification or Sandbox-installed state. Host pip metadata was 23.0.1, setuptools 65.5.0, and wheel distribution metadata absent. The editable .pth pointed at the original checkout's src; it must not be copied.

**Build discrepancy:** setuptools 65.5.0 does not satisfy >=68; no wheel package was observed. Do not “repair” the original environment or silently choose latest build tools. Exact acceptable setuptools/wheel pins and their dependencies remain unresolved for the optional editable route. Source-only pytest does not need to build/install this project.

## C. Proposed version-pinned candidate closure

Target: CPython 3.10.11, Windows 10 X64 / win_amd64. No Linux, ARM64, 32-bit Windows or other Python-minor wheel substitution. Existing native runtime compatibility still needs validation.

All 16 rows below are exact **candidate pins**, taken unchanged from requirements and saved Stage 5 metadata. They are the proposed dependency closure to resolve, **not a proven complete/satisfiable artifact lock**. Stage 5 did not save every Requires-Dist/Requires-Python/marker or WHEEL tag. Calling them a verified closure would invent evidence. Separate metadata resolution must either close this exact set or report the exact additional/conflicting requirement before any installation approval.

| Distribution pin | Proposed category/use | Target artifact review |
|---|---|---|
| pydantic==2.13.4 | Direct runtime: schemas/validation | Inspect wheel metadata and exact pydantic-core constraint |
| pymupdf==1.28.2 | Direct runtime/test PDF processing | Native Windows AMD64 wheel and DLL/runtime compatibility required |
| python-dotenv==1.2.3 | Direct runtime credential-loader import; loading suppressed in future tests | Pure-Python candidate; review hooks/metadata |
| certifi==2026.7.22 | Direct runtime SSL trust resource | Wheel must include its CA resource; metadata/hash review |
| pytest==9.1.1 | Direct test/development runner | Python >=3.10 observed in Stage 5; exact dependency markers unresolved |
| annotated-types==0.8.0 | Candidate Pydantic transitive dependency | Resolve exact Requires-Dist edges |
| pydantic_core==2.46.4 | Candidate Pydantic transitive native engine | CPython 3.10-compatible Windows AMD64 native wheel |
| typing-inspection==0.4.2 | Candidate Pydantic transitive dependency | Verify marker and typing-extensions requirement |
| typing_extensions==4.16.0 | Shared candidate typing/backport transitive dependency | Verify all constraints under Python 3.10 |
| colorama==0.4.6 | Candidate pytest Windows dependency | Evaluate Windows marker |
| exceptiongroup==1.3.1 | Candidate pytest Python <3.11 backport | Evaluate 3.10 marker and its dependencies |
| iniconfig==2.3.0 | Candidate pytest transitive dependency | Verify metadata |
| packaging==26.3 | Candidate pytest/shared tooling dependency | Verify Python floor and constraints |
| pluggy==1.6.0 | Candidate pytest transitive dependency | Verify version bounds |
| Pygments==2.20.0 | Candidate pytest reporting dependency | Verify metadata |
| tomli==2.4.1 | Candidate pytest Python <3.11 TOML backport | Verify marker/artifact tags; do not assume every wheel is universal |

For **every row**: artifact state **NOT ACQUIRED / NOT VERIFIED**; exact wheel filename UNKNOWN, build tag UNKNOWN, full compatibility tags UNKNOWN, byte size UNKNOWN, SHA-256 UNKNOWN, source publication/provenance UNKNOWN. Version numbers observed in local metadata do not prove those releases/wheels are obtainable from an approved source. No wheel filenames or hashes are fabricated.

Expected compatibility criteria, not claimed artifacts:
- A cp310-cp310-win_amd64 native wheel is a candidate for CPython 3.10; an abi3 Windows AMD64 wheel is acceptable only if its minimum interpreter tag is compatible and all metadata/OS requirements are met.
- Reject cp311-only, newer-minimum abi3, win32, win_arm64, manylinux and macOS wheels.
- py3-none-any is an acceptable pure-Python tag only when actual metadata permits Python 3.10.11. Inspect actual tags; do not infer a filename from distribution name.
- Pydantic Core and PyMuPDF require native DLL/extension review. PyMuPDF may have artifact-specific auxiliary distribution/native-runtime dependencies; resolve actual METADATA and loader prerequisites rather than inventing or excluding them.
- No source distributions, source compilation, Rust/C/C++ toolchains or fallback builds in the minimal runtime bundle. If an exact compatible wheel is absent, stop and request a version/artifact decision.
- No optional Pydantic extras, ML stacks, provider SDKs, requests, notebook/coverage tools or speculative future dependencies are added without actual metadata/import evidence.

Provisioning/tool layer: retain researcher-observed pip 23.0.1 as the candidate installer baseline; verify its support for selected metadata/tags later. Do not silently upgrade. Any fresh venv's bundled setuptools state must be recorded and its startup hooks reviewed even in source-only mode. pip/setuptools bootstrapping is distinct from the 16-package test closure. Optional editable builds require a separately pinned, verified build-tool lock; **setuptools>=68 and wheel without exact versions are not a reproducible lock**. Extra build-hook requirements, if any, require new pins/hashes and review.

### C1. Smallest metadata-resolution task still required

A separately approved read-only metadata-resolution task must obtain an authoritative metadata set for the exact candidate artifacts, evaluate all Requires-Python and Requires-Dist markers for Windows/CPython 3.10.11/no extras, and record the complete fixed-point dependency graph. Record each package's parent edges, accepted pin, wheel tags/build tag and incompatibilities. Validate native wheel availability, auxiliary DLL/runtime needs, pip 23.0.1 compatibility, and optionally exact build-tool versions/PEP 660 hook requirements.

No remote availability check, cache search or new installed-metadata audit occurred here. An independently supplied metadata set can be reviewed offline; obtaining one online needs separate authorization. A missing release or constraint conflict must remain a gap, not be repaired by changing pins. The next smallest task is this metadata resolution, not acquisition or installation.

## D. Minimal disposable project and execution profile

Reuse Stage 6 D exactly: 79 mapped source Python files + 77 mapped test Python files + unchanged pyproject.toml + unchanged reference-only requirements.txt = **158 existing files**. Do not transfer the entire repository or recursively infer a new allowlist. Future approved export must record newly captured raw payload SHA-256 values and exact path sets; these would be a new transfer baseline, not recovered historical hashes.

Exclude all 50 operational scripts, host venv/site-packages/.pth/egg-info/dist-info, .git/history/hooks, .env and secrets, IDE/user settings, caches, real data/raw/interim/processed/external and results/log contents, unrelated projects and personal directories. No original data is used as fixture material. Reject path traversal, reparse points and unreviewed hardlinks. Source credentials.py is reviewed implementation needed by tests, not a secret file.

Create only new empty data/ and results/ directory shells in the future disposable project. Existing synthetic fixtures generate their PDF/XML/JSON/reference examples under temporary locations; no real pilot data was identified as necessary by Stage 6. Unexpected missing-data failure is a stop, not permission to include real data, skip tests or alter assertions.

Provisional guest-only layout (not created; literal interpreter path still to be confirmed):
- C:\PhDOffline\project — the allowlisted disposable source/test tree; empty data/results.
- C:\PhDOffline\venv — new guest environment, never the host venv.
- C:\PhDOffline\control — reviewed inert locks/manifests and separately approved runner.
- C:\PhDOffline\scratch\install-01 — pip TEMP/TMP and bounded provisioning writes.
- C:\PhDOffline\scratch\collection-01 and tests-01 — NEW per-stage pytest basetemp paths, absent before invocation; never project/data/results/report paths.
- C:\PhDOffline\logs — bounded guest evidence.
- C:\PhDOfflineInput — proposed dedicated read-only mapped sealed dependency/payload input, containing no parent repository or credentials.

These names are proposed paths, not an approved mapping/copy/setup instruction. No writable host mapping is selected. Evidence export needs separate review. Sandbox disposability does not itself enforce scratch-only writes throughout the guest. If that tighter boundary is required, approve and verify additional guest controls before testing.

## E. Source-only versus local offline editable installation

| Issue | Source-only pytest (preferred minimal proposal) | Local offline editable (optional) |
|---|---|---|
| Resolution | Existing pytest pythonpath=src from exact pyproject; cwd is disposable root | Fresh editable installation from disposable root, never the VCS requirement |
| Project metadata | No installed psk-tmd-ml distribution promised; pyproject+manifest supplies provenance | Generated psk-tmd-ml==0.1.0 metadata; inspect editable .pth/hooks/direct local origin safely |
| Build tools | No project build backend execution required | Exact approved setuptools>=68/wheel pins plus any hook dependencies needed |
| Origin before pytest | psk_tmd may correctly be unresolved before pytest; verify absence of foreign distribution and inspect intended source path, then assert origin after pytest path setup/before collection | Must resolve to disposable src before collection |
| PROJECT_ROOT | Preserved src/psk_tmd/common/config.py parents[3] should yield disposable root | Same expectation if editable backend exposes the preserved source path; verify, never assume |
| Writes | Third-party install in guest venv; synthetic pytest writes only as approved | Additional metadata/build/egg-info writes in disposable project/temp, separately allowed |
| Scope of evidence | Source behavior; not installed-project packaging validation | Editable packaging behavior, not ordinary wheel deployment |

Source-only is sufficient as a **proposal for the existing synthetic tests**, grounded in Stage 6's observation that test_project imports the package without requiring distribution metadata. Metadata absence must be explicitly recorded as expected, not faked by copying host dist-info. A generic built project wheel installed in site-packages can change parents[3]/PROJECT_ROOT; that is not the chosen fallback.

In either option, verify actual psk_tmd/config origins within C:\PhDOffline\project\src and exact PROJECT_ROOT, DATA_DIR, RESULTS_DIR inside the guest. No original D:\PhD path is an allowed import origin. Stage 4/5 harnesses hard-code original paths and cannot be reused unchanged. A separately reviewed guest runner must use the new root; project files stay unchanged. Do not hide failure with arbitrary PYTHONPATH changes.

## F. Future trusted acquisition, hash and transfer protocol

All steps require later authorization. No artifact has been acquired under this plan.

1. Approve metadata-resolved pins, exact wheel filenames/tags and a trusted acquisition location/process outside the original repository. It must not load project credentials or use the old requirements VCS line. Acquire only enumerated wheel artifacts and approved installer/tool artifacts; no sdists or auto-upgrade.
2. Record original artifact source, exact name/version/tags, filename, length, acquisition result/time, publisher-provided digest/signature evidence where available, locally computed SHA-256 and review decision. A locally calculated digest establishes identity, not publisher trust. Do not claim wheels are PSF-signed because Python's installer is.
3. Inspect wheel archives as data, including METADATA, WHEEL, RECORD, entry points, .pth/startup code and native dependencies. Reject path traversal/unexpected install hooks. RECORD is not an independent authenticity proof.
4. Produce a sealed wheel-only runtime directory and a hash-locked runtime requirement file with all approved pins, each exact SHA-256, no URLs/VCS/editable/local source requirements or include directives that escape the bundle. Keep optional build artifacts/lock separate. Exact filenames/build tags/hashes are populated only from verified artifacts.
5. Trusted host controller compares the artifact file set and SHA-256 against this sealed manifest before exposing the dedicated read-only mapping. No project root, drive parent, home, credentials or research data is mapped.
6. In fresh Sandbox, independently compare every input artifact hash/length/path and absence of extras to the sealed host manifest before installation. Equal checksums prove transfer identity only. Verify expected architecture/Python installer evidence and disabled network/clipboard configuration; do not infer every isolation property from a hash match.
7. If an approved guest-local working copy is made later, compare its hashes/file set too. Keep source baseline and dependency manifest outside child-writable test scratch. Capture final state and verify no changes to read-only staged input; export only bounded reviewed inert evidence through an approved method.

New manifest creation/data transfer is a separate future action. Original research-data integrity remains Stage 4 F7/Stage 5's trusted host-controller task, wholly outside the guest and not performed here. Never add real data to “complete” a synthetic bundle.

## G. Proposed offline installation and readiness sequence — DO NOT EXECUTE NOW

The commands below are a future recipe **conditional on approved artifacts, exact interpreter path, verified guest setup, locks and runner**. They are not executed commands or evidence of success. All execution occurs only inside a fresh approved Sandbox; no original repository is mounted. Use an explicit credential-free process environment, guest-only TEMP/TMP, no inherited provider/proxy variables, disabled pytest plugin autoload, no external pip configuration. PIP_CONFIG_FILE=NUL plus --isolated/config review is proposed defense in depth; no-index is not an OS network barrier.

1. Check interpreter identity/version/64-bit architecture and pip 23.0.1; record exact paths safely, not environment or credential dumps. Establish actual guest Python executable before specifying a launcher. Review initial site/.pth/usercustomize/plugin state. A new guest venv may be created only under separate approval; verify sys.prefix and no system-site packages. No host venv is portable.
2. After all lock/media checks, install the **resolved** runtime wheel set into that guest venv. Proposed command:
```powershell
& 'C:\PhDOffline\venv\Scripts\python.exe' -I -B -m pip --isolated --disable-pip-version-check install --no-index --find-links 'C:\PhDOfflineInput\runtime-wheels' --only-binary=:all: --require-hashes --no-deps --no-cache-dir --no-compile -r 'C:\PhDOfflineInput\runtime-lock.txt'
```
runtime-lock.txt does not exist now and is not requirements.txt. It must enumerate the entire resolved closure. If anything is absent, reject the bundle; never drop --no-index or fetch/build a fallback.
3. Review resulting distribution names/versions/origins, .pth/plugin entry points and native extension paths before project imports. Then future:
```powershell
& 'C:\PhDOffline\venv\Scripts\python.exe' -I -B -m pip --isolated --disable-pip-version-check check
```
A clean result checks declared installed dependencies only, not undeclared project imports, native DLL loading, test behavior or security.
4. Source-only option: do not install the project. Have the reviewed runner verify intended root/source files, reject preexisting foreign psk_tmd resolution, let pytest apply the unchanged pythonpath=src, and assert package/config origins before test-module collection. Neutralize both dotenv.load_dotenv and dotenv.main.load_dotenv before project imports. Keep a forbidden-attempt counter independent of caught errors; urllib monkeypatching is not a sandbox. Include synthetic environment values only when fixtures need them.
5. Optional editable option instead: first install an exact reviewed build-lock.txt from separate build-wheels using the same hash-only/no-index/no-deps policy. Only after hook metadata requirements are resolved, from the guest disposable project:
```powershell
& 'C:\PhDOffline\venv\Scripts\python.exe' -I -B -m pip --isolated --disable-pip-version-check install --no-index --no-deps --no-build-isolation --no-cache-dir --no-compile --editable 'C:\PhDOffline\project'
```
Do not apply --require-hashes as if it hashes a local editable directory. Its provenance is the independently verified source/config manifest, not a wheel lock hash. This executes trusted build backend hooks and may create egg-info/build/temp files: separate approval required. No Git installed or VCS command needed. Stop on missing build requirements; no automatic additions.
6. In the selected profile, readiness evidence must include exact installed versions, complete METADATA consistency, native Pydantic Core/PyMuPDF load checks under the approved boundary, certifi resource availability, no host-path imports, expected project metadata presence/absence, exact config roots and empty directory shells. A native import failure may reveal a missing runtime prerequisite: stop, do not download DLLs or widen mappings.
7. Collection and tests are later, separately approved stages through the reviewed runner, not bare pytest. Use -I -B, disabled plugin autoload, -p no:cacheprovider and a unique absent basetemp per invocation. Record full node IDs/count, skips/warnings/errors and forbidden-attempt counters. Then targeted synthetic contracts (identity/schema, band calculations and label/provenance behavior), then full offline suite once authorized. 77 test files is not a test-case count. Any unexpected network/secret/original-data access, missing fixture, native error or collection difference stops. No live script smoke tests, silent skipping, scientific fixes or V0-B is authorized here.
8. Compare selected guest source/config/dependency/input file sets and hashes against the new approved transfer baseline; retain exact commands, exit codes and safe decision-relevant outputs. Installation-generated metadata/temp files must be explicitly permitted and separated from unchanged payload comparisons. No test output may overwrite controller baselines. Original research data is never read by the guest.

### G1. Flag limitations

--no-index disables package-index lookup, not direct URLs, VCS, arbitrary backend networking or native code. --no-deps avoids dependency resolution/installation, so omissions can remain and must be caught by independent closure review/checks. --no-build-isolation uses preinstalled build tools; it does not suppress build hooks or prove offline behavior. --require-hashes proves approved archive identity given a trusted lock, not safety/completeness. --only-binary avoids sdist fallback for third-party acquisition/install, not malicious wheel startup code. --isolated, -I and -B do not constitute a filesystem/network sandbox and do not suppress all site/.pth execution. The OS boundary and approved process environment remain essential.

## H. Unresolved decisions and approval gates

1. Approve source-only profile versus optional locally built editable; source-only is the smaller proposal and leaves packaging validation outstanding.
2. Supply/authorize exact candidate wheel metadata resolution. Is every pinned release available and compatible? Are all marker-selected transitive/auxiliary runtime packages present? No claim yet.
3. Decide optional exact setuptools/wheel/build-hook pins; host 65.5.0/no wheel is not silently changed. Determine whether pip 23.0.1 can consume resolved metadata; any change needs explicit approval.
4. Approve artifact provenance sources, acquisition boundaries, SHA-256 lock, read-only staging path and new manifest/export work. None exists by virtue of this report.
5. Supply the researcher-verified installer digest/signature/guest evidence and approve exact fresh Sandbox configuration, mappings/channel restrictions and evidence export. Broader isolation remains unverified.
6. Approve guest provisioning paths, allowed writes and the reviewed clean-environment/guard/origin-check runner before installation or collection. Current Stage 7 AppContainer blockers are separate, not silently solved or imposed on Sandbox.
7. Approve each later installation/readiness/collection/targeted/full-test stage with stop criteria. No live acquisition, original-data access, V0-B or refactor unit is included.
8. Preserve scientific definitions, doped composition identity, mechanism/ML distinction, contradictory evidence/provenance, MP/CMR separation, OA policy and frozen artifacts. Dependency failures do not authorize scientific/code changes.

Plan completion means all requested planning areas and gaps are documented; it does not mean a complete verified wheel closure or executable bundle exists. On interruption in a future task, retain exact resolved pins/artifact hashes/last completed operation and failures; never blindly repeat installs or reuse pytest basetemp. Resume only after reconfirming configuration, input hashes and prior state.

## I. Actual inspection commands and final state

Only read-only Git/PowerShell/filesystem commands were used before creating this report. The successful verification command and actual bounded reads follow. No listed future command in G was executed. The initial status/attribute/guidance command and rejected stdin attempt are described explicitly below; all completed read-only tool calls exited 0. The long verification process was polled read-only until completion.


### Actual inspection 1

```powershell
Get-Location
git branch --show-current
git rev-parse HEAD
git status --untracked-files=all
git diff --name-status
git diff --cached --name-status
git config --show-origin --get-regexp '^(core\.(autocrlf|eol|safecrlf|attributesfile)|filter\.)'
git ls-files -- '**/.gitattributes' .gitattributes
Get-Content -LiteralPath AGENTS.md,docs/codex/PROJECT_CONTEXT.md,docs/codex/SCIENTIFIC_RULES.md,docs/codex/CURRENT_STATE.md,docs/codex/WORKFLOW_PROTOCOL.md,docs/codex/REFACTORING_RULES.md
```

### Actual inspection 2

```powershell
$r=Get-Content docs/codex/refactor_audit/04_migration_plan.md -Raw
$paths=@([regex]::Matches($r,'(?m)^\| C\d{3} \| `([^`]+)`') | ForEach-Object {$_.Groups[1].Value})
$actual=@(Get-ChildItem src,tests,scripts -Recurse -Force -File -Filter '*.py' | ForEach-Object {$_.FullName.Substring((Get-Location).Path.Length+1).Replace('\','/')})
Compare-Object ($paths|Sort-Object) ($actual|Sort-Object)
Get-Content .gitattributes
if(Test-Path .git/info/attributes){Get-Content .git/info/attributes}
$paths | git check-attr --stdin text eol filter working-tree-encoding ident
Get-ChildItem src,tests,scripts -Recurse -Force -File -Filter .gitattributes | Select-Object FullName
```

### Actual inspection 3

```powershell
$r=Get-Content docs/codex/refactor_audit/04_migration_plan.md -Raw
$paths=@([regex]::Matches($r,'(?m)^\| C\d{3} \| `([^`]+)`') | ForEach-Object {$_.Groups[1].Value})
$a=@(git check-attr text eol filter working-tree-encoding ident -- @paths)
$a | ForEach-Object {$_ -replace '^.*: (text|eol|filter|working-tree-encoding|ident): ', '$1: '} | Group-Object | Select-Object Count,Name
$all=@(git check-attr --all -- @paths); $all | ForEach-Object {$_ -replace '^.*\.py: ', ''} | Group-Object | Select-Object Count,Name
$bad=@($a|Where-Object {$_ -notmatch ': (text: set|eol: lf|filter: unspecified|working-tree-encoding: unspecified|ident: unspecified)$'}); if($bad.Count){throw ($bad -join "`n")}
function Get-GitBlobBytes([string]$spec) { $pi=[Diagnostics.ProcessStartInfo]::new(); $pi.FileName='git'; $pi.UseShellExecute=$false; $pi.RedirectStandardOutput=$true; $pi.ArgumentList.Add('cat-file'); $pi.ArgumentList.Add('blob'); $pi.ArgumentList.Add($spec); $p=[Diagnostics.Process]::Start($pi); $m=[IO.MemoryStream]::new(); $p.StandardOutput.BaseStream.CopyTo($m); $p.WaitForExit(); if($p.ExitCode -ne 0){throw "cat-file failed: $spec"}; $b=$m.ToArray(); $p.Dispose(); $m.Dispose(); return ,$b }
$raw=0; $filtered=0; $lineOnly=0; $badPaths=@(); foreach($path in $paths) { $id=git rev-parse "HEAD:$path"; if($LASTEXITCODE){throw "Not tracked: $path"}; $h=git hash-object "--path=$path" -- $path; if($LASTEXITCODE -or $h -ne $id){$badPaths+="filtered:$path"}else{$filtered++}; $head=Get-GitBlobBytes "HEAD:$path"; $work=[IO.File]::ReadAllBytes((Join-Path (Get-Location).Path $path)); if([Convert]::ToBase64String($head) -ceq [Convert]::ToBase64String($work)){$raw++;continue}; $n=[IO.MemoryStream]::new(); for($i=0;$i -lt $work.Length;$i++){if($work[$i] -eq 13 -and $i+1 -lt $work.Length -and $work[$i+1] -eq 10){continue};$n.WriteByte($work[$i])}; if([Convert]::ToBase64String($n.ToArray()) -ceq [Convert]::ToBase64String($head)){$lineOnly++}else{$badPaths+="unexplained:$path"}; $n.Dispose() }
[PSCustomObject]@{Paths=$paths.Count;RawMatches=$raw;GitFilteredMatches=$filtered;LineEndingOnly=$lineOnly;Unexplained=$badPaths} | ConvertTo-Json
```

### Actual inspection 4

```powershell
Get-Content pyproject.toml,requirements.txt
Get-Content docs/codex/refactor_audit/06_disposable_isolation_feasibility.md | Select-Object -First 265
Get-Content docs/codex/refactor_audit/07_canary_trial_design.md | Select-Object -First 70
```

### Actual inspection 5

```powershell
Get-Content docs/codex/refactor_audit/05_validation_preflight.md | Select-Object -Skip 70 -First 106
Get-Content docs/codex/refactor_audit/04_migration_plan.md | Select-Object -Skip 1258 -First 58
Get-Content docs/codex/refactor_audit/06_disposable_isolation_feasibility.md | Select-Object -Skip 169 -First 22
rg -n '^## |^### ' docs/codex/refactor_audit/07_canary_trial_design.md
```

### Actual inspection 6

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath docs/codex/refactor_audit/01_repository_baseline.md,docs/codex/refactor_audit/02_source_test_dependencies.md,docs/codex/refactor_audit/03_script_dependencies.md,docs/codex/refactor_audit/04_migration_plan.md,docs/codex/refactor_audit/05_validation_preflight.md,docs/codex/refactor_audit/06_disposable_isolation_feasibility.md,docs/codex/refactor_audit/07_canary_trial_design.md | Select-Object Path,Hash | ConvertTo-Json
Get-Content docs/codex/refactor_audit/07_canary_trial_design.md | Select-Object -Skip 340 -First 99
Get-Content docs/codex/refactor_audit/06_disposable_isolation_feasibility.md | Select-Object -Skip 147 -First 15
rg -n 'pydantic|pymupdf|certifi|dotenv|typing_extensions|External' docs/codex/refactor_audit/02_source_test_dependencies.md | Select-Object -First 18
```

Decision-relevant verification output (exit 0):

```text
206 eol: lf
206 filter: unspecified
206 ident: unspecified
206 text: set
206 working-tree-encoding: unspecified
check-attr --all: 206 eol: lf; 206 text: set
Paths: 206
RawMatches: 11
GitFilteredMatches: 206
LineEndingOnly: 195
Unexplained: []
```

The combined initial report06/07 read was too large for complete displayed output; targeted smaller excerpts supplied the relevant fixture/dependency and outcome details. No missing output was treated as a compatibility fact. Prior-turn raw --no-filters comparisons were not reused as normalization proof.

Created only docs/codex/refactor_audit/08_offline_dependency_plan.md. Existing reports/source/tests/scripts/configuration and research data were not modified. No separate manifest or other directory/file was created. No scientific or implementation change was authorized. Final Git verification is appended below.

### Final Git check

Executed after report creation, exit 0:

```powershell
git status --untracked-files=all
git diff --name-status
git diff --cached --name-status
Get-Item -LiteralPath docs/codex/refactor_audit/08_offline_dependency_plan.md | Select-Object FullName,Length
```

Both diff commands returned no output. Get-Item confirmed only the designated report path (34,675 bytes before this final appendix). Full status:

```text
On branch main
Your branch is ahead of 'origin/main' by 1 commit.
  (use "git push" to publish your local commits)

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	docs/codex/refactor_audit/01_repository_baseline.md
	docs/codex/refactor_audit/02_source_test_dependencies.md
	docs/codex/refactor_audit/03_script_dependencies.md
	docs/codex/refactor_audit/04_migration_plan.md
	docs/codex/refactor_audit/05_validation_preflight.md
	docs/codex/refactor_audit/06_disposable_isolation_feasibility.md
	docs/codex/refactor_audit/07_canary_trial_design.md
	docs/codex/refactor_audit/08_offline_dependency_plan.md

nothing added to commit but untracked files present (use "git add" to track)
```

COMPLETE planning report; artifact closure remains NOT ACQUIRED / NOT VERIFIED pending metadata resolution and human decisions. Stop for human review.


