# Validation safety preflight — V0-A only

**COMPLETE: read-only inspection and execution proposal. V0-B is NOT READY / BLOCKED on safety decisions.**  
Date: 2026-09-24. Repository: `D:\PhD\Implement\psk-tmd-ml`.

Only this report may be created. This preflight does not authorize or execute Python, pytest collection/tests, project scripts, refactoring, raw/research-data hashing, credential loading, live requests, Git mutations or protection-policy changes. U1 and all other migration units remain unstarted.

## 1. Repository continuity and evidence

Working directory verified: `D:\PhD\Implement\psk-tmd-ml`. Branch: `main`. HEAD:

```text
9f2544bdeea65eb1907b227adf7eca12e53fe5f9
```

Exact initial `git status --untracked-files=all` (exit 0):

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

nothing added to commit but untracked files present (use "git add" to track)
```

Both `git diff --name-status` and `git diff --cached --name-status` returned no output. No fetch was performed; ahead status uses the existing local remote-tracking reference.

All four reports exist. The 79 source, 77 test and 50 script Python paths/content hashes match the saved Stage 4 verification exactly: zero missing/additional paths or content mismatches. This is continuity verification, not a regenerated inventory/dependency audit/map. Stages 1–3 hashes match the saved Stage 4 hashes. Stage 4's full saved draft prefix and its final verification append match the completed prior report. No unexpected repository/report change was found. This report did not exist before work.

Preflight baseline report hashes:

| Report | SHA-256 |
|---|---|
| `docs/codex/refactor_audit/01_repository_baseline.md` | B04617CB0215E8379EAC82322FF1FABBB701D8D3C5630F60C71AF63AFD58D5D1 |
| `docs/codex/refactor_audit/02_source_test_dependencies.md` | 7FFE64884E93516810A777496A1D9F6C4B1DB6E107AB0A73B417F7833D608A1A |
| `docs/codex/refactor_audit/03_script_dependencies.md` | 510CE12EC3D1DC59BC60615F68BF7A50DC91048C814609F31C05820DBEB5ED37 |
| `docs/codex/refactor_audit/04_migration_plan.md` | F82EBFFC746275BAF06F340D041D032594768B77DD2A291C5E7EF0045DBD51B7 |

Read guidance: AGENTS.md and all five required files under docs/codex/: PROJECT_CONTEXT.md, SCIENTIFIC_RULES.md, CURRENT_STATE.md, WORKFLOW_PROTOCOL.md, REFACTORING_RULES.md. Used completed reports 01–04, particularly Stage 4 F1–F7 and the previously verified dependency/fixture ledgers. No historical report was edited or reproduced as a replacement inventory.

No raw article or research-data file was opened or hashed. Only directory existence, directory attributes/ACLs and relevant ancestor attributes were inspected for F7 roots. No .env or secret-file contents, provider environment values, request credentials, package direct_url metadata or pip configuration were read.

## 2. Intended interpreter and observed environment

### 2.1 Configuration and file metadata, not executed runtime claims

Intended existing interpreter candidate:

```text
D:\PhD\Implement\psk-tmd-ml\venv\Scripts\python.exe
```

Existing virtual environment:

```text
D:\PhD\Implement\psk-tmd-ml\venv
```

Evidence:
- .idea/misc.xml names SDK `Python 3.10 (psk-tmd-ml)`.
- .idea/psk-tmd-ml.iml uses that SDK, excludes the repository's venv/, identifies src/ as source and selects `py.test` as test runner. It does not contain an exact SDK executable path.
- venv/pyvenv.cfg declares:
  - home = C:\Users\WhiteHair\AppData\Local\Programs\Python\Python310
  - include-system-site-packages = false
  - version = 3.10.11
- The existing venv/Scripts/python.exe Windows file metadata reports FileVersion and ProductVersion 3.10.11. Its OriginalFilename is py.exe (metadata only; it does not mean the global launcher was run).
- venv/ contains Include/, Lib/, Scripts/ and pyvenv.cfg. No .venv/ directory was observed.
- Checked venv, Lib, Scripts, site-packages and relevant project ancestors are not reparse points; no dist-info directory enumerated for metadata was a reparse point.

**Important selection difference:** Get-Command resolves bare `python` to `C:\Users\WhiteHair\AppData\Local\Programs\Python\Python310\python.exe`, not the repository venv. python3 resolves to the WindowsApps stub and py to C:\Windows\py.exe. None was executed. V0-B must use the explicit venv executable after researcher confirmation, not shell activation or bare python.

Guidance's Python 3.10.11, pyproject's requires-python >=3.10, pyvenv.cfg and executable file version are separate observations. Actual sys.executable/sys.version/sys.prefix and importability remain unmeasured; an executable's version metadata is not proof that launching it succeeds.

### 2.2 Installed distribution metadata observed without imports

The following Name/Version fields were read from local venv/Lib/site-packages/*.dist-info/METADATA. These are **observed installed metadata**, not runtime imports or dependency resolution. They match the corresponding version declarations in requirements.txt (psk-tmd-ml is its editable project requirement):

| Distribution | Local metadata version |
|---|---|
| annotated-types | 0.8.0 |
| certifi | 2026.7.22 |
| colorama | 0.4.6 |
| exceptiongroup | 1.3.1 |
| iniconfig | 2.3.0 |
| packaging | 26.3 |
| pluggy | 1.6.0 |
| psk-tmd-ml | 0.1.0 |
| pydantic | 2.13.4 |
| pydantic_core | 2.46.4 |
| Pygments | 2.20.0 |
| pymupdf | 1.28.2 |
| pytest | 9.1.1 |
| python-dotenv | 1.2.3 |
| tomli | 2.4.1 |
| typing-inspection | 0.4.2 |
| typing_extensions | 4.16.0 |

Additional observed metadata: pip 23.0.1 and setuptools 65.5.0. No wheel-*.dist-info directory was found.

Separate discrepancies:
- pyproject build-system requires setuptools>=68 and wheel; observed venv setuptools metadata is 65.5.0, and wheel distribution metadata was not found. This is a build-environment mismatch to review, not proof that the already editable-installed project cannot run tests. Do not install/upgrade/build to resolve it here.
- requirements.txt's editable VCS commit differs from repository HEAD. The local editable .pth points at this checkout's src/. That does not prove installed VCS provenance or justify reinstalling from the different commit.
- pytest metadata declares Requires-Python >=3.10; Pydantic metadata declares >=3.9. Installed metadata does not prove complete transitive dependency consistency or binary compatibility.
- README's Phase 0/Gold terminology remains a separate documentation discrepancy already recorded in the audits. No correction is included.

The researcher must decide whether to validate this existing environment as-is or commission a separate environment task and rebaseline. No dependency changes are implied by V0-A.

## 3. Python/pytest startup and test-output risks

### 3.1 Local startup inspection

Two .pth files exist directly in the venv's site-packages:

| File | Observed startup behavior |
|---|---|
| __editable__.psk_tmd_ml-0.1.0.pth | Adds `D:\PhD\Implement\psk-tmd-ml\src` to Python's search path. No import statement in the file. |
| distutils-precedence.pth | Executes an import line: reads SETUPTOOLS_USE_DISTUTILS (default local), imports _distutils_hack when enabled, then calls add_shim(). |

Static source references in _distutils_hack/__init__.py:47, 202–215 show the environment selector and sys.meta_path insertion. This import-hook setup occurs before a test harness's Python code. It was read, not executed.

No sitecustomize.py/usercustomize.py file was found in the explicitly checked repository root, venv/Lib or venv/Lib/site-packages locations. No .egg-link was found in the inspected site-packages top level. This is not an exhaustive audit of the base interpreter's external standard library, user-site files, registry configuration, executable dependencies or system startup hooks. Those external runtime details remain a V0-B provisioning/review requirement; no other repository was inspected.

include-system-site-packages=false narrows normal venv site loading; it does not prove that all other startup code is absent. Proposed -I disables user site and ignores PYTHON* environment influence, but still runs site initialization and venv .pth processing. -B prevents normal bytecode creation; it is not a filesystem sandbox. Do not silently switch to -S and manually inject src/site-packages to hide a failed ordinary installation: that changes the environment being validated, especially for Python 3.10 venv prefix handling.

### 3.2 Pytest configuration and plugins

- pyproject.toml defines testpaths=[tests], pythonpath=[src]; no addopts, cache_dir, log_file or basetemp declaration was found.
- No root pytest.ini, .pytest.ini, tox.ini, setup.cfg, conftest.py or startup customization file was found by the scoped filename check. Prior audits found no test conftest.py/pytest_plugins registration; code hashes are unchanged.
- Among the installed dist-info entry_points.txt files, none contained a pytest11 group. This does not disable builtin plugins, explicit plugins or environment-driven startup.
- Installed _pytest/config/__init__.py shows PYTEST_PLUGINS handling at line 874, PYTEST_ADDOPTS at 1523–1526, and setuptools pytest11 loading controlled by PYTEST_DISABLE_PLUGIN_AUTOLOAD at 1578–1584. These were static reads, not pytest execution.
- Pytest's src insertion can make tests import correctly while direct scripts resolve differently. V0-B package-origin checks must precede collection and distinguish the isolated test profile from ordinary IDE/direct-script behavior.
- Do not load project code to inspect plugins or run pytest --version/--help; both would start Python/site/pytest.

### 3.3 Known credential and write paths from Stage 4 F4

access/credentials.py:31 calls load_dotenv on PROJECT_ROOT/.env at import, with override=False. Tests importing credentials or elsevier_api_client can reach it during collection. os.getenv is used later by credential helpers. Monkeypatch fixtures replace/remove dummy values only after collection and can retain inherited originals internally. No real provider variable was inspected.

Stage 4's fixture findings remain:
- URL verification and OpenAlex/discovery runner tests use local fakes, including caught-failure paths. Guard exceptions can be swallowed; count attempted forbidden operations independently of test exit.
- PDF/XML, storage and reference-QC fixtures write synthetic files under tmp_path. They must never be redirected to real data/ or raw PDFs.
- SSL-context tests may read local CA/certifi files.
- Logging helper tests reset process root logging; demo_logging.py must not be imported because it writes a file at import time.
- test_config only checks existence of root/data/results; package-origin equality needs an independent check.
- The historical migration deletes synthesis_steps.json; it must never be used as validation.
- Label-review source tests do not establish the script shadow-helper equivalence. U4/S6 remain ON HOLD independently of any future test success.

Normal pytest can write .pytest_cache and bytecode, and tmp_path causes filesystem writes even when tests are “offline.” Use -B, -p no:cacheprovider, an approved process TEMP/TMP and a fresh per-invocation basetemp. Collection can still import code and create side effects. No existing tests or basetemp were run here.

## 4. Actual protection availability — not established for V0-B

| Protection / facility | Actual observation | What it does not establish |
|---|---|---|
| Codex managed session | Current session declares restricted network and repository workspace-write permission. | No proof of the exact policy inherited by a separately launched/manual test process, and workspace-write allows project/data changes. Not a verified protected test environment. |
| Windows firewall services | BFE and MpsSvc both Running. NetSecurity query commands are available. | A running firewall is not outbound denial. |
| Active firewall policy | Get-NetFirewallProfile -PolicyStore ActiveStore failed: `Access denied`. | No profile/default-action/rule evidence for this interpreter/principal. No OS-level network-denial claim can be made. |
| NTFS directory ACLs | Root, audit reports, data and all seven F7 roots show inherited allow entries, including Authenticated Users Modify; the task-specific SID also has Modify. | No read-only research-artifact boundary was established. Directory ACLs are not a complete effective-token/child-file audit, but they do not support claiming protected read-only execution. |
| Links/path boundaries | Checked project ancestors and the seven F7 root directories exist and have no reparse attribute. | Descendant links/hardlinks and concurrent path changes remain for the manifest/protection controller; no data descendants were opened/hashed. |
| WindowsSandbox / Docker commands | Neither executable was found by Get-Command. | No usable sandbox/container facility established; command absence does not prove the OS could never support one. |
| WSL | wsl.exe launcher exists. | No distribution, network denial or read-only mount was inspected or established. Do not launch WSL or inspect another filesystem/project. |
| PowerShell/.NET | Current PowerShell Core 7.6.5; metadata, ACL and process-launch construction facilities available. | Ordinary process creation and environment sanitization do not remove a token's file/network rights. |
| Python guard | Stage 4 F5 provides a candidate dotenv/urllib guard and counter. | It is an in-process mitigation, not an OS sandbox, filesystem boundary or complete credential-access block. |

No firewall/ACL/feature policy was changed and no elevation was requested. The firewall error is an OS access-denied result, not an automatic-approval-review rejection. Do not retry elevated queries or provision protections without a new explicit scope.

**Result:** V0-B must not run yet. The researcher must select a protection method and supply/approve evidence of a network-denied, credential-inaccessible, data-protected test principal/process. Merely approving the Python monkeypatch harness is insufficient to meet Stage 4's proposed safeguards.

A separately approved provisioning step may use a suitable OS sandbox/restricted principal or other verified mechanism. It must retain correct checkout resolution and deny secret-file access, protected-data writes/deletes and access to unrelated projects, with only approved scratch writes. No particular facility is assumed to exist. Mapping the whole repository read-only into another environment would still expose .env unless secrets are independently excluded/denied; do not treat read-only mapping as credential protection.

## 5. Future child environment without real provider credentials

### 5.1 Required contract

Construct a **new, explicit Unicode child environment block** from approved literal values. Do not clone/forward the parent environment then selectively remove familiar keys; unknown credentials and plugin controls could survive. Do not enumerate/display provider values or .env to decide what to remove. Do not pass secrets on arguments, stdin, files, inherited handles or broker configuration.

The environment block is not itself a security boundary: child code may read files, registry/key stores, other processes or network using its OS rights. The chosen protected launcher must enforce those restrictions separately. A normal ProcessStartInfo environment clear/set can prevent child inheritance, but is not selected as a complete launcher here; no process is started.

Proposed literal environment for the approved child (subject to confirming the Windows runtime paths; do not read secret values to fill it):

| Variable | Proposed value |
|---|---|
| SystemRoot / WINDIR | C:\Windows |
| PATH | D:\PhD\Implement\psk-tmd-ml\venv\Scripts;C:\Windows\System32 |
| TEMP / TMP | D:\PhD\Implement\psk-tmd-ml\tmp\refactor_validation\v0b-20260924-01\process-temp |
| USERPROFILE | D:\PhD\Implement\psk-tmd-ml\tmp\refactor_validation\v0b-20260924-01\profile |
| APPDATA | D:\PhD\Implement\psk-tmd-ml\tmp\refactor_validation\v0b-20260924-01\profile\AppData\Roaming |
| LOCALAPPDATA | D:\PhD\Implement\psk-tmd-ml\tmp\refactor_validation\v0b-20260924-01\profile\AppData\Local |
| PYTEST_DISABLE_PLUGIN_AUTOLOAD | 1 |
| PYTEST_ADDOPTS | empty |
| PYTEST_PLUGINS | empty |
| SETUPTOOLS_USE_DISTUTILS | local (preserves the inspected .pth selector; explicit review required) |

No provider credential variable, PYTHONPATH, PYTHONHOME, proxy/token/certificate-secret setting or inherited user startup control is forwarded. Synthetic credential fixtures may set their own dummy values inside the child. Preserve the parent process environment; do not clear or alter it globally.

Use the absolute executable `D:\PhD\Implement\psk-tmd-ml\venv\Scripts\python.exe`, working directory `D:\PhD\Implement\psk-tmd-ml`, and proposed `-I -B` flags. This is an explicitly isolated validation profile, not proof of ordinary unguarded IDE/direct-script execution. If isolation changes behavior, report it; do not weaken controls or inject new search paths silently.

### 5.2 Launcher and runner remain future reviewed artifacts

The OS-protected launcher must create the child with the explicit environment block and an allowlist of inherited standard handles only. Controller-owned logs/checkpoints must be protected from child overwrite. The test process should read code/venv/approved runtime/CA resources, see required directory existence, and access synthetic scratch fixtures. It need not read any frozen research-data file or .env.

A proposed runner extends Stage 4 F5 by:
- installing dotenv.load_dotenv and dotenv.main.load_dotenv suppressors before project/test imports;
- blocking observed urllib requests, maintaining a separate attempted-operation counter, and failing the whole process on a forbidden attempt even if caught;
- using the selected external network/filesystem protections as the actual boundary;
- recording only counts/stage/paths and safe failure messages, never request headers, arbitrary exception locals, environment values or full article text;
- rejecting non-allowlisted stages, executable/root mismatch, unexpected sys.path/import origins and changed runner hashes.

Do not log --showlocals, full request objects or broad environment dumps. Suppressed dotenv calls may be recorded as counts; no .env bytes are read. This still does not prove all imports/library methods are harmless. Startup .pth/base-runtime review must occur before the child is launched.

## 6. Exact proposed temporary, log and checkpoint locations

All paths below are **PROVISIONAL for V0-B**, not created/permitted by V0-A.

Run root:

```text
D:\PhD\Implement\psk-tmd-ml\tmp\refactor_validation\v0b-20260924-01
```

| Exact relative-to-run-root path | Owner/use | Safety condition |
|---|---|---|
| control/launch.json | Trusted controller: fixed exe/args/root/environment-name policy | No credential values; child cannot modify. |
| control/v0b_runner.py | Reviewed future runner | Hash before execution; no project implementation changes. |
| control/v0b_manifest.ps1 | Reviewed future manifest/comparison controller | Runs outside test child; no data parsing. |
| checkpoint/before.protected.jsonl | Trusted controller baseline F7 manifest | Child cannot read/write; create-new only, never overwrite. |
| checkpoint/after.protected.jsonl | Trusted controller post-test manifest | New file; compare to before. |
| checkpoint/before.code.jsonl | 206-code/config/guidance/report checksum baseline | Includes completed 01–05 reports; no .git internals or secrets. |
| checkpoint/after.code.jsonl | Post-test counterpart | Exact file-set/hash comparison. |
| checkpoint/manifest.sha256 | Checksums of sealed manifest files | Controller-owned; never place inside basetemp. |
| checkpoint/run-state.json | Step/exit/guard/hash/status journal | Update only by controller; no secret values. |
| logs/01-environment.stdout.txt and .stderr.txt | Controller captures safe environment-stage output | No variable-value dump. |
| logs/02-origin.stdout.txt and .stderr.txt | Package-origin evidence | Paths only in approved checkout/runtime. |
| logs/03-collection.stdout.txt and .stderr.txt | Complete node IDs/count/collection errors | No article content or locals. |
| logs/04-targeted.stdout.txt and .stderr.txt | Targeted results | Record real failures and guard counters. |
| logs/05-full.stdout.txt and .stderr.txt | Full offline suite results | Same protections as targeted. |
| logs/06-integrity.txt | Final comparison and Git status | Counts/paths/checksums, no file contents. |
| process-temp/ | Child TEMP/TMP | Disposable synthetic/process outputs only. |
| profile/AppData/Roaming/ and profile/AppData/Local/ | Child isolated profile paths | New empty directories; never copy the real profile. |
| collection-basetemp/ | pytest collection invocation only | Must not exist immediately before its sole invocation. |
| targeted-basetemp/ | targeted invocation only | Must not exist immediately before its sole invocation. |
| full-basetemp/ | full-suite invocation only | Must not exist immediately before its sole invocation. |

Observed Test-Path results: tmp/, tmp/refactor_validation/, the run root, collection-basetemp, targeted-basetemp, full-basetemp, logs/, checkpoint/, control/ and process-temp/ were all **False**. Since their proposed parent is absent, the proposed profile paths are also new. No directory was created.

`git check-ignore -v --no-index` identified .gitignore:20 tmp/ for the proposed checkpoint and collection-basetemp paths. It identified .gitignore:13 .env for the secret filename; no secret contents were read.

Before V0-B, repeat all absence checks and parent/reparse/path-boundary checks. Absence now does not reserve a path. Create the approved run/control/log/checkpoint/process/profile parents exclusively, but **do not pre-create the basetemp leaves**. Pytest may clear an existing basetemp; never reuse one from a failed/completed invocation. If any run path exists at start, stop and choose/review a new run ID. Do not delete or reuse it automatically.

Basetemp must never be the repository root, tmp root, run root, logs/control/checkpoint/profile, any data directory, any report directory or an existing directory. Verify no symlink/junction/hardlink/path substitution or parent-delete permission undermines protection before every invocation.

Local ignored manifests survive process interruption but are not durable against loss/deletion of this workspace. Before tests, the researcher must choose a controller-protected checkpoint/backup retention method or an approved separate trusted copy. No external destination or copying is authorized by this preflight; failure to establish durable retention blocks V0-B acceptance.

## 7. Durable manifest design — no data hashing performed

### 7.1 Scope

Stage 4 F7 roots, all observed present as directories and not themselves reparse points:

1. data/interim/corpus/discovery/pilot_v0_1/
2. data/interim/corpus/access/pilot_v0_1/
3. data/interim/corpus/pilot_v0_3/
4. data/processed/corpus/pilot/
5. data/interim/corpus/pilot_v0_1_backup/
6. data/external/electronegativity/
7. data/raw/literature/

Directory/ACL inspection is not an assertion that their contents match historic generated outputs. No descendants, article bodies or research-data file bytes were enumerated for a new manifest or hashed here. Use Stage 3's existing I/O ledger for expected pilot filenames; do not regenerate data to satisfy missing entries.

### 7.2 Format and exclusions

Proposed UTF-8 JSONL, schema `psk-tmd.validation-manifest.v1`:
- Header: schema version, manifest kind (protected/code), run ID, repository absolute root, HEAD/branch, creation UTC, approved root list, exclusion-policy identifier and completion=false until sealed.
- Root records: exact repository-relative root, expected/observed presence and directory type.
- Directory records: exact relative path and empty/nonempty status, to detect missing/extra directories as well as files.
- Regular-file records: exact case-preserving repository-relative path, byte length, SHA-256, optionally file identity for race detection. No content, extracted text or secret values.
- Trailer: root/directory/file counts, total bytes and completion=true; independent .sha256 seals exact manifest bytes.
- Stable sorting by normalized relative path with a case-insensitive collision check for Windows. Do not use mtime alone as equality evidence.

Credential/secret-like names must be excluded **before any file open/hash**, including .env and .env.*, credential/secret/token/auth-key files, private-key/certificate-key formats such as .key/.pem/.pfx/.p12, SSH private-key names and known credential stores. The exact denylist and any benign-name exception need researcher review. A filename filter cannot prove that an innocently named JSON never contains a secret.

If a protected root contains a secret-like entry, stop the manifest run before opening it; do not include it in the manifest or silently label the manifest complete. Report only the blocked category/count until the researcher provides a safe scope decision. Do not solve this by reading the file to classify it. Do not hash .env even to prove it is unchanged.

For the separate code manifest, use the saved 206-file set plus explicitly named configuration/guidance and reports 01–05; discover only unexpected code filenames for file-set comparison. Exclude venv internals, .git internals, secret files, scratch output and unrelated projects. Venv startup/runner version/hash evidence is separate from research-data scope.

### 7.3 Controller algorithm and retention

After separate permission to read data bytes for hashing:
1. Revalidate root/ancestors without following links. Walk one directory at a time; reject reparse points before recursion. Reject escaping paths, path aliases/case collisions and unexpected hard-linked regular files pending review.
2. Classify names/types before opening content. Hold manifests/controller paths outside every protected root and outside basetemp.
3. Open ordinary approved files read-only, with sharing/identity checks suitable for Windows; verify final opened-handle path/file identity stays within approved roots and did not change during the read. Stop on concurrent modifications or inconsistent size/identity; no retry loop that hides instability.
4. Stream SHA-256 without parsing or logging content. Record lengths/paths/hashes only. Check file sets before and after the hash pass so additions/deletions during hashing cannot silently pass.
5. Create-new manifest and seal; flush/close it, reread only the manifest to verify completeness/checksum. Never overwrite the before baseline.
6. Secure durable controller-owned retention before Python starts. The child must not be able to replace baseline, logs, control files or parent directories.
7. After all approved test stages, generate a separate after manifest using the same policy. Compare root/directory/file sets, lengths and hashes; any added, removed or changed protected artifact fails integrity.
8. On mismatch retain evidence, stop and seek review. Do not rewrite data, restore backup, rerun builders or change the before manifest.

A manifest detects changes after they happen; it cannot replace write/delete protection. Denying test-child reads of real research data is compatible with the current synthetic fixtures; a trusted manifest controller alone needs read-only access to the protected bytes.

## 8. Exact staged V0-B execution proposal — conditional, NOT EXECUTED

### 8.1 Fixed execution specification

These are proposed future argument vectors and allowed effects, **not runnable existing helper files**. control/v0b_runner.py and control/v0b_manifest.ps1 do not exist. Their reviewed implementation/hash and the protected launch method must be approved before these vectors can run. No nonexistent sandbox wrapper is claimed available.

Executable for every Python step:

```text
D:\PhD\Implement\psk-tmd-ml\venv\Scripts\python.exe
```

Working directory for every step: `D:\PhD\Implement\psk-tmd-ml`. Every Python invocation is a fresh process, launched only through the selected OS-protected controller with section 5's explicit environment block. Stages cannot share a process that retains monkeypatches/imports/logging state.

No bare python, activation script, pytest.exe, -m pytest, project script or --help invocation is part of this proposal.

### 8.2 Ordered steps and exact stop gates

**B0 — Researcher safety/provisioning gate, before any Python**

Allowed reads: configuration/code/startup metadata, current Git state and OS protection policy metadata. Allowed writes: only explicitly approved new run/control/log/profile/process-temp/controller checkpoint files and separately approved protection provisioning. No policy change is assumed within ordinary V0-B permission.

Required evidence: selected executable/principal, zero inherited provider credentials by construction (no value inspection), verified OS network denial, denied secret-file access, denied protected/code/report writes/deletes, isolated allowed scratch, runner/controller code review and durable checkpoint retention. Inspect effective rights including parent deletion/rename capabilities; directory read-only attributes are insufficient.

Stop: any control cannot be established; existing scratch path; changed code/reports; wrong repository; unknown startup hook; no approved launcher or durable retention. Currently this gate is **BLOCKED** by the decisions in section 9.

**B1 — Create/seal pre-execution manifests before any Python**

This intentionally precedes environment/package checks and test collection: startup/imports can have side effects. It improves safety over any ordering that waits until just before tests.

Proposed controller operations:

```text
control/v0b_manifest.ps1 -Mode CaptureBefore -RunRoot D:\PhD\Implement\psk-tmd-ml\tmp\refactor_validation\v0b-20260924-01
control/v0b_manifest.ps1 -Mode VerifySeals -RunRoot D:\PhD\Implement\psk-tmd-ml\tmp\refactor_validation\v0b-20260924-01
```

These denote a future reviewed PowerShell controller, not a project script and not executed here. Allowed reads: only approved section 7 protected ordinary files (bytes for SHA-256), saved code/config/guidance/reports, file metadata/Git identity. Allowed writes: before.protected.jsonl, before.code.jsonl, manifest.sha256 and controller journal/logs at section 6 paths, create-new. No data parsing/credential reads or writes. Evidence: sealed complete manifests, counts/lengths/hashes, exclusions policy and retention verification. Stop on any secret-like/link/race/missing-expected-file ambiguity, failed seal/retention or unexpected code/report change.

**B2 — Environment check, no project import**

Exact Python argument vector:

```text
-I -B D:\PhD\Implement\psk-tmd-ml\tmp\refactor_validation\v0b-20260924-01\control\v0b_runner.py environment
```

Allowed reads: executable/base runtime, reviewed site/.pth hooks, local dist-info metadata and approved control files. Allowed writes: logs/01-environment.stdout.txt, logs/01-environment.stderr.txt, controller journal and process-temp/profile incidental outputs only. Child cannot alter code/data/reports/checkpoints.

Runner reports sys.executable/version/prefix/base_prefix, safe distribution Name/Version fields, isolated/no-user-site/bytecode flags and executable/root assertions. It must not call pip, install/build, inspect direct_url/secret config or enumerate environment values. Record actual runtime versions separately from this report's static metadata. Known limitation: -I still processes site/.pth code; protection must already be active. Stop for wrong interpreter/prefix, missing or incompatible dependencies, unexpected startup activity or any guard/protection event.

**B3 — Package-origin check, after B2 acceptance**

Exact argument vector:

```text
-I -B D:\PhD\Implement\psk-tmd-ml\tmp\refactor_validation\v0b-20260924-01\control\v0b_runner.py origin
```

Before importing psk_tmd, find its top-level spec and require origin exactly repository src/psk_tmd/__init__.py. Stop before following/importing a foreign package. Then import only psk_tmd and common.config, verify config.__file__ and PROJECT_ROOT exactly as Stage 4 F2. Do not import credential modules or scripts.

Allowed reads: B2 reads plus those approved project source files. Allowed writes: 02-origin stdout/stderr and journal/scratch. Evidence: exact origin/root/executable paths and exit. Do not manually inject src to repair a failed origin; the editable .pth must resolve naturally under the approved isolated profile. Known limitation: this proves selected profile resolution, not arbitrary ordinary IDE commands. Stop for any mismatch or unapproved import/write.

**B4 — Safe collection, after manifests/B2/B3 acceptance**

Exact argument vector (runner passes arguments after -- to pytest.main):

```text
-I -B D:\PhD\Implement\psk-tmd-ml\tmp\refactor_validation\v0b-20260924-01\control\v0b_runner.py pytest -- --collect-only -q -p no:cacheprovider --confcutdir=D:\PhD\Implement\psk-tmd-ml --basetemp=D:\PhD\Implement\psk-tmd-ml\tmp\refactor_validation\v0b-20260924-01\collection-basetemp tests
```

Use reviewed Stage 4 F5 suppressors/counter before importing pytest/project test modules. --confcutdir bounds ancestor conftest discovery to this repository; do not bypass a newly found local conftest, stop and review it. Explicit tests root prevents collecting future control helpers accidentally.

Allowed reads: source/tests/config, approved installed packages/runtime/CA resources; no real research-data contents or credentials. Allowed writes: 03-collection stdout/stderr, journal, process-temp/profile and the new collection-basetemp leaf if pytest needs it. No .pytest_cache or __pycache__ outputs authorized.

Evidence: full collection node list/count, warnings/errors/skips, loaded plugin names/origins (safe paths only), suppressed dotenv count, forbidden-attempt count, pytest and process exits, OS protection evidence. Counter records attempted blocked operations without URL/headers/secret values. Known limitation: Python guards can miss unhooked routes; OS policy is the actual boundary. Stop for any forbidden event, new side effect, unexplained skip/plugin/collection failure or scratch boundary mismatch. Collection success does not authorize running scripts.

**B5 — Selected scientific tests in a fresh process**

Use the same executable/runner/config and guard. Exact argument vector:

```text
-I -B D:\PhD\Implement\psk-tmd-ml\tmp\refactor_validation\v0b-20260924-01\control\v0b_runner.py pytest -- -q -p no:cacheprovider --confcutdir=D:\PhD\Implement\psk-tmd-ml --basetemp=D:\PhD\Implement\psk-tmd-ml\tmp\refactor_validation\v0b-20260924-01\targeted-basetemp tests/common/test_constants.py tests/common/test_models.py tests/common/test_identifiers.py tests/corpus/test_builders.py tests/corpus/test_storage.py tests/corpus/test_pair_extraction.py tests/corpus/test_mechanism_aggregation.py tests/corpus/test_band_material_assignment.py tests/corpus/test_band_calculation.py tests/corpus/test_band_reference.py tests/corpus/test_compound_electronegativity.py tests/corpus/test_material_band_record_builder.py tests/corpus/test_material_band_calculation.py tests/corpus/test_pair_band_alignment.py tests/corpus/access/test_oa_eligibility.py tests/corpus/access/test_combined_policy.py
```

Allowed reads as B4, including only synthetic fixture input within the new targeted-basetemp; allowed writes: that basetemp, process-temp/profile, 04-targeted stdout/stderr and journal. No frozen-pilot fixture substitutions.

Evidence: actual count/results, assertion/exception messages, guarded-operation counters and integrity/protection events. Known limitations: tests assert existing semantics, not approval of scientific issues; source library checks do not validate every CLI. Stop for any failure, forbidden attempt or protected-file change. No fixes, fixture edits or automatic retries are included in baseline permission.

**B6 — Full offline suite once, fresh process**

Exact argument vector:

```text
-I -B D:\PhD\Implement\psk-tmd-ml\tmp\refactor_validation\v0b-20260924-01\control\v0b_runner.py pytest -- -q -p no:cacheprovider --confcutdir=D:\PhD\Implement\psk-tmd-ml --basetemp=D:\PhD\Implement\psk-tmd-ml\tmp\refactor_validation\v0b-20260924-01\full-basetemp tests
```

Allowed reads as B4/B5; writes only full-basetemp, process-temp/profile, 05-full stdout/stderr and journal. Same accepted protection/guard and plugin profile, no live requests or credential values.

Evidence: real full-suite count/skips/xfails/failures, pytest/process exit codes, independent forbidden-event counters, safe stdout/stderr and actual scratch files. The held label-review tests may run synthetically under separate V0-B approval; their success does not release the source/script move hold. Stop on any failure/uncertainty; no blind second full run.

**B7 — Post-process manifests and final integrity comparison**

Wait for the approved child to exit; do not compare while it is still writing. Run even after a failed test stage if it is safe to collect read-only evidence, without proceeding to later tests.

Proposed controller operations:

```text
control/v0b_manifest.ps1 -Mode CaptureAfter -RunRoot D:\PhD\Implement\psk-tmd-ml\tmp\refactor_validation\v0b-20260924-01
control/v0b_manifest.ps1 -Mode Compare -RunRoot D:\PhD\Implement\psk-tmd-ml\tmp\refactor_validation\v0b-20260924-01
```

Allowed reads: same approved manifest scope, before/after seals, stage outputs, Git status/diffs; allowed writes: after manifests, seal/journal append and logs/06-integrity.txt. No rewriting baseline/code/data. Compare full file sets/lengths/SHA-256, code/config/report hashes, permitted scratch outputs and no changes outside the run root.

Evidence: counts of added/missing/changed entries, exact affected paths/hashes, guard outcomes, final full Git status, command/exit/output record. Stop for any mismatch, incomplete seal, running process or log/control tampering. Preserve evidence; no reset/clean/restore/delete/regeneration. V0-B completion is a human-reviewed accepted baseline, not authorization for U1.

### 8.3 Per-stage audit and failure handling

Every stage records executable, exact arguments, working directory, approved environment-policy ID (no values), runner/controller hashes, timestamps, process/test exit codes, output paths and stage completion state. Log only safe evidence; stop rather than emit unclassified secrets/article text.

Require zero attempted forbidden operations, not merely zero successful network calls. A guard counter of zero is necessary but not sufficient: OS denial and filesystem enforcement remain required. Failure/interruption stops subsequent stages. A recovery run needs a new basetemp leaf/run ID and review of existing outputs; never let pytest clear earlier checkpoint evidence. No automatic test/code fix cycle is authorized by a validation-only task.

## 9. Researcher decisions required before V0-B

1. **Protection method / principal:** which actual OS-enforced mechanism will deny network, unrelated-project access, secret-file reads and protected/code/report writes/deletes? Current firewall-policy access is denied and directory ACLs do not establish that boundary. Provisioning/effective-rights verification needs explicit authority.
2. **Interpreter/environment:** confirm the existing venv executable and isolated -I -B profile; decide whether setuptools/wheel build-metadata mismatch is acceptable for baseline tests or needs a separate environment task first. No installation is assumed.
3. **Startup scope:** approve review of the necessary base-runtime startup surface or select protection sufficient to contain it. Local .pth inspection alone is not complete startup assurance.
4. **Clean process launcher:** approve the literal environment, empty profile paths, handle inheritance policy and protection evidence. No credential values may be requested/copied to achieve this.
5. **Future helper artifacts:** approve the exact control runner/manifest/launch files and review their implementation before execution. This report specifies their contract, not completed tested helpers.
6. **Scratch/retention:** approve section 6 locations, repeat nonexistence/link checks, and choose durable controller-protected checkpoint retention. Child access to logs/control/checkpoint and parent delete permissions must be resolved.
7. **Hashing permission/scope:** explicitly authorize read-only byte hashing of F7 files during V0-B (currently prohibited), approve exclusions and handling of secret-like/link/unexpected entries. No file contents logged.
8. **Fixture/guard acceptance:** accept the known synthetic write paths, counter limitations and OS protection evidence. Do not weaken controls to accommodate an unexpected access.
9. **Staged execution:** approve B0–B7 as bounded steps with stop conditions and no repairs/live runs. V0-B success does not release U4/S6 or authorize any migration.

These decisions are unresolved, not silently defaulted. The preflight is complete because it identifies the actual gaps and supplies a bounded proposal; the execution environment is not certified safe.

## 10. Actual inspection commands, results and interruption record

No Python or pytest command was run. Actual commands were local read-only PowerShell/Git operations:
- Get-Location; git branch --show-current; git rev-parse HEAD; git status --untracked-files=all; git diff --name-status; git diff --cached --name-status.
- Get-Item/Test-Path for reports and expected interpreter/configuration/temp/directory paths.
- Get-Content of AGENTS/guidance, pyproject.toml, requirements.txt, .gitignore, selected .idea files, venv/pyvenv.cfg, two .pth files, and Stage 4 F/full report for continuity.
- `rg --files src tests scripts -g '*.py'` and Get-FileHash -Algorithm SHA256 only for the saved 206 code paths and reports 01–04; never data.
- Select-String of local dist-info METADATA limited to Name/Version and selected Requires-Python fields; entry_points.txt limited to presence of [pytest11].
- Scoped rg startup/configuration checks in installed _pytest/config/__init__.py, _distutils_hack/__init__.py, project credentials.py and unchanged test/config sources.
- Get-Command for Python launchers, firewall/ACL/optional-feature query command availability and WindowsSandbox/docker/wsl executable availability; none of those launchers/feature commands was executed.
- Get-Service -Name MpsSvc,BFE; both Running.
- `Get-NetFirewallProfile -PolicyStore ActiveStore -ErrorAction Stop`: caught `Access denied`; no elevation/retry/policy change.
- Get-Acl only on directories: repository, audit directory, data and seven F7 roots; attributes/reparse flags on their relevant ancestors. No file-content read.
- `git check-ignore -v --no-index -- tmp/refactor_validation/v0b-20260924-01/checkpoint/before.protected.jsonl tmp/refactor_validation/v0b-20260924-01/collection-basetemp .env`.
- PowerShell version-table metadata.

Read-only command issues: one foreach-to-pipeline expression failed to parse (`An empty pipe element is not allowed.`, exit 1); it was corrected with an array subexpression before the successful ACL query. An early generic ACL JSON serialization reported depth truncation; it was replaced by a complete scalar projection of identity/rights/type/inheritance. Optional missing-path probes yielded exit 1 with ErrorAction SilentlyContinue; existing venv/config paths were subsequently verified explicitly. None of these commands mutated files or ran project code.

If interrupted in a future V0-B task: preserve exact stage state, command/exit/log evidence and manifests; mark INCOMPLETE with pending steps. Reverify branch/HEAD/code/report/manifest continuity before resuming. Do not re-run a completed stage or reuse basetemp by assumption. No reset, deletion, commit or silent rollback.

## 11. Completion

V0-A inspection/design is **COMPLETE**. V0-B is **NOT EXECUTED and BLOCKED pending section 9 decisions**. Only this report is created. Stages 1–4, source/tests/scripts/configuration/venv/credentials/research data remain unchanged. No test collection, interpreter execution, project import, raw-data hashing, network request, download, dependency change, Git mutation or migration occurred.

Final verification after report creation: 210 protected code/report comparisons (206 code files + reports 01–04), zero SHA-256 mismatches and zero unexpected inventory paths. The proposed V0-B run directory still does not exist. Both tracked and staged name-status diffs returned no output. Branch/HEAD are unchanged.

Exact final `git status --untracked-files=all` (exit 0):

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

nothing added to commit but untracked files present (use "git add" to track)
```

Changed-file list for this task: created `docs/codex/refactor_audit/05_validation_preflight.md` only. No existing file was changed. Stop for human review; do not execute V0-B or any migration unit.


