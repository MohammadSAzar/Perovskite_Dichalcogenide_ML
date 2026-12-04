# Disposable-copy isolation feasibility — read-only safety audit

**COMPLETE — feasibility findings and future proposals only.**  
**No candidate is verified safe. No isolation approach is presently established as usable and feasible under the current session's permissions.**

Repository: `D:\PhD\Implement\psk-tmd-ml`. Date: 2026-09-24.

This is not V0-B, copying, provisioning, test execution or refactoring. Only this report may be created. No Python, WSL, VM, Sandbox, container, project script or network diagnostic process was launched. No feature, account, ACL, firewall, dependency or branch was changed. No original research-data files were enumerated, opened, hashed or copied. All proposals below require a separate approved task.

Labels:
- **OBSERVED**: read-only result from this session or a specifically identified unchanged prior report.
- **UNVERIFIED / UNKNOWN**: no sufficient evidence; not a safety guarantee.
- **PROVISIONAL**: possible future design, not authorization or proof of feasibility.

## A. Verified continuity

### A1. Repository identity

Working directory: `D:\PhD\Implement\psk-tmd-ml`.  
Branch: `main`.  
HEAD: `9f2544bdeea65eb1907b227adf7eca12e53fe5f9`.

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
	docs/codex/refactor_audit/05_validation_preflight.md

nothing added to commit but untracked files present (use "git add" to track)
```

Both tracked and staged name-status diffs were empty. No fetch: the ahead count refers only to existing local origin/main.

All five completed reports exist. Reports 01–04 match the saved V0-A code/report hash snapshot. Report 05 matches its saved complete draft plus the exact final verification append from V0-A; its hash is recorded below. The existing 79 source, 77 test and 50 script Python paths/hashes match the saved 206-file baseline exactly. No missing, unexpected or changed Python path was found. This is required continuity verification, not another inventory/dependency audit. No unexpected difference required a stop. Report 06 did not exist before work.

| Existing report | Unchanged/current verified SHA-256 |
|---|---|
| `docs/codex/refactor_audit/01_repository_baseline.md` | B04617CB0215E8379EAC82322FF1FABBB701D8D3C5630F60C71AF63AFD58D5D1 |
| `docs/codex/refactor_audit/02_source_test_dependencies.md` | 7FFE64884E93516810A777496A1D9F6C4B1DB6E107AB0A73B417F7833D608A1A |
| `docs/codex/refactor_audit/03_script_dependencies.md` | 510CE12EC3D1DC59BC60615F68BF7A50DC91048C814609F31C05820DBEB5ED37 |
| `docs/codex/refactor_audit/04_migration_plan.md` | F82EBFFC746275BAF06F340D041D032594768B77DD2A291C5E7EF0045DBD51B7 |
| `docs/codex/refactor_audit/05_validation_preflight.md` | 8FD8A6E355AAB98743C6C858631403D91C2834FEEFAB56133070AF6313C81B8E |

No research data were inspected to establish this continuity. Original-data byte identity remains the separate trusted-controller task in G.

### A2. Guidance and reports used

Read AGENTS.md and docs/codex/PROJECT_CONTEXT.md, SCIENTIFIC_RULES.md, CURRENT_STATE.md, WORKFLOW_PROTOCOL.md, REFACTORING_RULES.md.

Read completed 04_migration_plan.md and 05_validation_preflight.md. Reused Stage 4 C/F and Stage 5 interpreter/startup/fixture/protection findings. Stage 1–3 saved file selection/dependency ledgers were used only to resolve the exact existing source/test set and synthetic-fixture assumptions, not regenerated.

Focused compatibility reads: tests/common/test_project.py, tests/common/test_config.py, common/config.py, pyproject.toml and the already identified editable .pth. Scoped reference searches checked the common tests and three historically named synthetic tests for metadata/root/data dependencies. No .env, credential values, personal files, other-user distribution registrations, CRM repository or unrelated repository was inspected.

## B. Observed Windows and account capabilities

### B1. OS and current execution account

| Item | Observation | Limit |
|---|---|---|
| Windows edition/product | Registry: Windows 10 Enterprise; EditionID Enterprise; InstallationType Client | Registry metadata, not an isolation certification. |
| Release/build | DisplayVersion 22H2; CurrentBuild 19045; UBR 3448 (19045.3448) | No update/patch adequacy claim or online verification. |
| Architecture | OSArchitecture X64 and ProcessArchitecture X64; both 64-bit | From .NET runtime/local system metadata. |
| Shell | PowerShell Core 7.6.5 | No Python/runtime test execution. |
| Effective administrator | False | Current executing session/token only. No claim about a different interactive/elevated session. |
| Administrators group in current token | False | No administrator membership demonstrated in this token. |
| Hyper-V Administrators group in current token | False | Hyper-V management entitlement not established. |
| SYSTEM / anonymous | Both False | No account credentials or token contents displayed. |
| CPU virtualization/SLAT/VM-monitor flags | UNKNOWN | Win32_Processor CIM query returned Access denied. |
| Hypervisor active / memory | UNKNOWN | Win32_ComputerSystem CIM query returned Access denied. |
| DEP / independent OS CIM fields | UNKNOWN | Win32_OperatingSystem CIM query returned Access denied. |
| Device Guard/VBS state | UNKNOWN | Selected registry value query produced no values and the command ended exit 1; absence of output is not “disabled.” |

No token handles, secret values or environment-variable enumeration were requested. These observations describe what this agent session can establish, not what the researcher might later accomplish with separate administrative approval.

### B2. Facility/component observations

| Facility | Observed component evidence | Current-account use / working isolation |
|---|---|---|
| Windows Sandbox | WindowsSandbox.exe not found by command discovery or at C:\Windows\System32\WindowsSandbox.exe. Optional-feature CIM query was access-denied. | Enabled/installable/usable status UNKNOWN. No launch or feature enablement. |
| Hyper-V | No Get-VM/Get-VMHost/vmconnect command found. Standard vmconnect.exe, vmcompute.exe and vmms.exe paths absent. No matching vmms/vmcompute service returned. HvHost service exists but is Stopped. | No usable VM facility established. HvHost existence does not prove an active hypervisor, available VM, firmware support or permission. |
| WSL | C:\Windows\System32\wsl.exe exists. Current account's HKCU Software/Microsoft/Windows/CurrentVersion/Lxss key is absent. No LxssManager/WslService service returned in the selected service query. | Launcher only; no registered distribution established for this account, and no WSL version/capability is established. No wsl command executed. Other users were not inspected. |
| Containers | No docker.exe/podman.exe command found; no com.docker.service or hns service returned in the scoped service query. | No engine, image, offline runtime or access entitlement established. PATH/service checks are not an exhaustive uninstall-registry/software audit. |
| Other VM facilities | No VBoxManage.exe, vmrun.exe or qemu-system-x86_64.exe command found; no VBoxSDS/VMAuthdService/VMnetDHCP service returned. | No usable existing facility established. No VM definitions, disk images or personal VM files inspected. |
| Firewall/WFP-related services | BFE and MpsSvc Running; active policy query returned Access denied. | No effective outbound-deny policy or per-principal/interpreter rule established. A running service is not proof of denial. |
| Windows process restrictions / AppContainer | Windows 10 platform is an architectural basis for investigating token/AppContainer isolation; ordinary current execution is non-administrative. | No AppContainer profile, restricted launcher, network-capability policy or lowbox launch was created/queried/tested. API availability/use and Python compatibility remain UNVERIFIED. No working mechanism was detected merely from OS family. |
| Existing filesystem boundary | Stage 5 observed inherited Modify permissions on original repository/report/data directories; its code/report baseline is unchanged. | No child read-only/credential-denial boundary established. ACL policy itself was not re-audited or changed in this task. |
| Managed tool session | Session configuration restricts network and grants workspace writes. | Does not establish the exact boundary of a future human-launched child or disposable process; original workspace writes are still within that permission scope. |

Feature query attempted through read-only CIM rather than DISM/feature modification. It failed on the first queried feature and stopped; no repetitive elevation attempts or component enablement occurred. No process was started to diagnose networking or sandbox behavior.

**Capability conclusion:** Existing usable Windows Sandbox, full VM, WSL distribution or container environment was not established. It would be inaccurate to say “use the installed WSL” or “Sandbox is available” from these results. Platform-level restricted-process isolation is a possible investigation, not a detected turnkey environment.

## C. Candidate-isolation comparison

**Presently established feasible candidates: NONE. Verified-safe candidates: NONE.**

The two rows below are at most two **conditional investigation paths**, not two demonstrated solutions. They explain what would have to become true before a feasibility claim is possible. No provisioning or privileged change is recommended for immediate execution.

### C1. Comparison across requirements A–I

| Requirement | Path P1: reviewed AppContainer/restricted-process controller on Windows | Path P2: Windows Sandbox disposable guest, only if a later capability gate confirms it |
|---|---|---|
| A. Detected feature/component | Windows 10 X64 and a non-admin current session; no usable controller/profile detected. Platform suitability is an inference, API/launch ability UNVERIFIED. | Enterprise OS family is a potential platform; Sandbox executable absent in checked location and feature status inaccessible. No working component established. |
| B. Current-user ability | Profile creation, isolated process launch and needed auditing without elevation are UNKNOWN. Ordinary non-admin execution alone is insufficient. Stop if the approved low-privilege attempt is denied; do not elevate automatically. | Launch/feature enablement ability UNKNOWN. This session lacks demonstrated admin entitlement; missing executable suggests prerequisite work, not permission to perform it. |
| C. Network-denial mechanism needed | Real OS-enforced lowbox/network-capability restriction, with no internet/private-network grants or unintended loopback exemption, plus any required verified firewall/WFP policy. Dropping administrator membership or Python urlopen mocking is insufficient. | A verified guest configuration with external networking disabled/no usable host/uplink path, plus independent policy and behavioral verification. Config support on this exact build must be checked later; no .wsb syntax is certified here. |
| D. Original repository / other drives | Child receives only a separately staged allowlist with exact rights, no original-repo read/write grant, no broad host/user-directory grants and no inherited handles/broker route. Required system/runtime reads must be separately bounded. Ordinary filesystem copies under the same unrestricted token do not provide this. | Do not map host drives, original repo, parent project directories or user profile. If transfer mappings are necessary, map only a sealed credential-free payload read-only and a separate dedicated output area; verify redirection channels. |
| E. Real credentials | New explicit environment block, no credentials/profile copy, no secret-file grants, no host identity/token forwarding or permissive broker/handle access. Existing original ACLs must not accidentally grant AppContainer access. | Fresh guest identity/profile with no sign-in; no .env, real credentials, host profile, clipboard or device/drive redirection exposing secrets. Read-only host mapping still leaks secrets unless omitted. |
| F. Scratch/output writes | Exact allowlisted scratch/output directories and disposable profile; code/payload/control/checkpoint immutable to child. Parent delete/rename rights and links must not allow escape. Process also may need scoped OS/runtime resources; determine them rather than granting host profile access. | Writes confined to disposable guest state and explicitly reviewed output export. Strict directory-only writes inside guest would need an additional guest policy; a VM alone does not limit every guest filesystem write to a single scratch folder. No original host writes. |
| G. Python/dependencies | Separately provisioned reviewed CPython 3.10.11 Windows X64 and pinned dependencies/native binaries. Original venv/.pth cannot be treated as portable. AppContainer compatibility with Python/PyMuPDF/native loaders UNKNOWN. | Offline guest-compatible Python/dependency artifacts and a reviewed build/install recipe are prerequisites; availability UNKNOWN. Sandbox resets require reproducible provisioning each time or another explicitly reviewed strategy. |
| H. Later verification | OS identity/capabilities and effective file/network policy; nonsecret canary access checks; direct non-Python socket attempts to approved local canary endpoints; attempted-access evidence; allowed scratch success and denied parent/original writes; no inherited dummy marker/handles. | Guest NIC/policy and mapping/redirection evidence; controlled non-provider network canaries; host canary file denial; original/output ACL/link boundaries; export safety; no credentials in payload/profile. |
| I. UNKNOWN | Launch API/profile availability for this account; audited controller/native probe build availability; Python compatibility; effective package capabilities/exemptions; enforcement/audit visibility; exact runtime read surface; retention/cleanup permissions. | Feature installation/enabled state, firmware/SLAT/hypervisor, current-user entitlement, usable offline guest, supported configuration flags, verified channel isolation and provisioning media. |

P1 is the **preferred next investigation only**, because it starts from the observed Windows platform/current non-admin context without first assuming absent VM tools or installing a distribution. That is a smaller question to test than provisioning an entire VM, not proof P1 is available or secure.

P2 is a fallback inquiry if the researcher can authorize a competent administrator to establish prerequisites. Any enabling/installing/privileged policy work must be a separate explicit task with no assumption of approval. Given the current evidence, do not select or provision P2 now.

### C2. Why other options are not presented as candidates

- WSL launcher without a registered distribution is not a disposable test environment. Even a later WSL installation could expose Windows drives/interoperability and host networking by default. No relevant configuration, OS-level network denial or clean offline Linux environment was established. Linux-native dependencies/results would require a new compatibility baseline.
- No container engine/images or usable other VM facility were found in the bounded checks. Do not install one or enumerate personal VM/image stores to fill that gap.
- A standard/restricted local user by itself commonly retains broadly granted filesystem reads and outbound networking. Another account would require account/ACL/policy work and proof; it does not automatically hide the original repo or secrets.
- A firewall rule alone addresses neither credentials nor host-file writes; ACLs alone address neither all network routes nor credential channels. A Python monkeypatch addresses neither OS boundary.
- A same-user disposable folder, Git worktree or source copy provides no isolation from the original repository. A throwaway filesystem location is not a security boundary.

## D. Proposed allowlisted disposable-copy contents

**PROVISIONAL selection only. No copy/staging directory/file was created.**

### D1. Exact selection rule grounded in saved maps

Use the immutable, reviewed current-path rows in Stage 4 C:
1. The **79 existing .py source files** under src/psk_tmd/ from the saved source map.
2. The **77 existing .py test files** under tests/ from the saved test map.
3. Exact root file `pyproject.toml`, unchanged.
4. Exact root file `requirements.txt`, unchanged **as reference/provenance only**, not as a blindly executable installation recipe.

This is **158 existing files**. Resolve the exact source/test filenames and hashes from the saved 156-file source/test map/continuity baseline; do not recursively copy directories, use “all tracked files,” or infer membership from a new broad glob. Preserve relative package/test directory structure and empty initializer files. The selection reuses the existing inventory rather than restating it.

At future export, verify every selected path's current hash against the approved baseline, reject newly introduced files or path/link substitutions and produce an explicit allowlist manifest. Reparse points/junctions/hardlinks or escaping paths stop export; do not follow them. Destination file sets must equal the approved allowlist plus specifically approved new empty directories and controller metadata. No metadata path should point back to the original host source.

No original scripts/ file is needed by the inspected synthetic unit-test dependency graph. The 50 operational scripts are excluded, including demo_logging, network previews, migrations and pilot builders. This reduces unnecessary executable surfaces without editing tests.

### D2. Empty directories and synthetic fixtures

Create new **empty** `data/` and `results/` at the disposable project root in the future copy. They are directory shells only, not copied trees. tests/common/test_config.py requires PROJECT_ROOT, DATA_DIR and RESULTS_DIR to exist. common/config.py also defines other paths but merely assigning a Path does not require populating those directories.

No evidence in the reused fixture audit requires existing data/raw, data/interim, data/processed, data/external or real pilot/article/reference files for the current synthetic unit suite. No need to create/populate those child trees merely because constants reference them.

Known fixtures create synthetic PDF/XML/JSON and nine-table examples under pytest tmp_path; reference and pilot-named tests use in-code synthetic records/embedded reference values. Preserve those test sources unchanged and allow their dedicated temporary writes. Do not substitute real pilot JSON or PDFs if a test unexpectedly fails. Such a failure would be an incomplete compatibility assumption to review, not permission to widen the payload.

Required newly created files for provisioning, copy manifest, runner and logs would be separately approved disposable/controller artifacts, not original repository files. They are not included in the 158-file count. A test-copy manifest should record original HEAD and source hashes without .git history.

### D3. Exclusions

Explicitly exclude:
- .env, .env.*, real credentials, tokens, private keys/certificates and user/profile stores.
- All original research artifacts in data/raw/, data/interim/, data/processed/, data/external/ and any real data file elsewhere.
- .git/, histories, branches, hooks, Git configuration, remotes and worktree links.
- Original venv/, .venv/, site-packages, editable .pth, activation scripts, generated egg-info/dist-info, bytecode and caches.
- scripts/, notebooks/, .idea/, local IDE run configurations, personal runtime settings, tmp/temp/results contents and existing logs.
- CRM files, unrelated directories, host drive roots and user home contents.
- Existing audit reports/guidance/README unless the researcher separately approves a non-runtime reference bundle. They are not needed by the observed tests; the trusted controller can retain provenance outside the child.
- Symlinks/junctions/reparse points/hardlinked payload paths pending explicit review; no wholesale repository mount/copy as a shortcut.

The allowlisted `src/psk_tmd/corpus/access/credentials.py` is implementation code, not a credential store, and is required by tests. Its exact reviewed source may be included while .env and actual values must not be included. A broad filename denylist must distinguish that reviewed source path from unknown “credentials” files; do not inspect real secret files to classify them.

### D4. Can a facility receive this selection?

Conceptually both P1 and P2 could use a trusted controller's explicit sealed payload instead of a whole-repository mapping. **Actual staging/launch/transfer ability is UNVERIFIED** in this account. No staging path, output grant, VM shared folder, user profile or install medium exists merely because it is proposed.

The controller must live outside the untrusted child boundary, not grant the child write access to the original repo, and never expose a parent mapping that includes the original or credentials. Only the disposable selected payload and strictly reviewed dependency media cross the boundary. No archive path traversal/link or output-export escape may be allowed.

## E. Test/dependency/path compatibility concerns

### E1. Editable installation and package metadata

Stage 5 observed the original venv's editable .pth pointing to `D:\PhD\Implement\psk-tmd-ml\src`. Copying that .pth/venv could import/write/read the original tree or fail outside it. It is excluded.

pyproject.toml supplies name/version/build backend/src discovery and pytest configuration. A new reviewed environment should generate its own project distribution metadata from the disposable source if installation is chosen. Do not copy original egg-info/dist-info to pretend an installation occurred.

pytest pythonpath=[src] and testpaths=[tests] can support source-based pytest execution from the disposable project root. But this injection happens within pytest; a pre-pytest package-origin check or arbitrary direct import may fail unless an approved local install/resolution method exists. The focused read confirms tests/common/test_project.py simply imports psk_tmd and does not demand distribution metadata. That does not make metadata/version verification optional for a reproducible environment.

Possible future choices, neither selected:
- Explicit local installation from the copied pyproject, offline, with a reviewed backend/dependency bundle; verify package origin points inside the disposable copy and decide editable-versus-wheel semantics.
- An explicit source-only test profile relying on the existing pytest pythonpath; acknowledge that it tests source behavior, not installed-package packaging. Do not call it equivalent to an installed environment without separate evidence.

No sys.path injection, code/config edits or installation was performed to resolve this question.

### E2. Root identity and layout

common/config.py defines `PROJECT_ROOT = Path(__file__).resolve().parents[3]`. If the exact src/psk_tmd/common layout is preserved and source is imported from the disposable tree, PROJECT_ROOT should resolve to that **disposable** project root, not the original host path. This is a reasoned expectation requiring later execution verification.

The project tests check directory existence, not an exact original D: path. However, the validation-harness examples in Stage 4/5 deliberately assert the original repository root. They cannot be reused unchanged for a copy. A separately approved disposable runner must assert its supplied disposable root and reject any original-path import; this is a harness-design change, not permission to edit project code/tests or rewrite the historical reports.

A wheel installed into a generic site-packages directory would change common/config's parents[3] root expectation. Therefore a generic wheel install is not automatically equivalent to the preserved source-layout profile. Any packaging/provisioning decision must verify actual config root/data/results paths; do not create fake original directories to hide a mismatch.

Preserve case, filenames and relative package/test hierarchy. Native Windows X64 avoids introducing a Linux path/ABI variable but does not remove root/import issues. WSL/Linux would require Linux-native wheels and separate path/case behavior review. No Windows literal in a future controller can be assumed valid inside a VM/guest.

### E3. Dependencies and startup

Reuse Stage 5's observed local METADATA versions as evidence, not as a portable environment. CPython configuration/file metadata reports 3.10.11; actual runtime imports were never executed. Pydantic/pydantic_core and PyMuPDF require appropriate platform/ABI-compatible native packages. File-copying the original Windows venv is not a reviewed provisioning recipe.

The existing requirements.txt includes an editable VCS URL at a different commit; **do not run pip install -r requirements.txt**, even with an assumed no-index flag. VCS requirements can invoke Git/network independently of a package index. Build-system requirements (setuptools>=68 and wheel) differ from observed local setuptools 65.5.0/no wheel metadata. That mismatch needs a deliberate environment plan, not an incidental install.

A future offline provisioning bundle needs explicit versions, artifact hashes, Python platform/architecture and reviewed build/install commands with no network resolution. No suitable installer/wheelhouse/offline compiler/package cache was located or assumed; personal cache/download directories were not searched. Obtaining any absent artifacts requires separate authorized acquisition, not this audit.

Stage 5 found an executable distutils-precedence.pth hook and an editable source .pth. New environment startup .pth/sitecustomize/usercustomize and pytest plugins must be reviewed afresh. -I/-B, disabled plugin autoload and an explicit clean environment reduce ambiguity but are not OS-level file/network protection. A package installation may create new hooks or download/build requests; those are part of the future provisioning review.

### E4. Dotenv, native libraries and synthetic-fixture limitations

The copied credentials module still calls load_dotenv(PROJECT_ROOT/.env) at import. The disposable root must have no real .env, and the child must receive no real credentials. Keep the reviewed dotenv suppressor/counter and OS file restrictions; “there should be no file” alone is insufficient against inherited environment values or accidental host-path resolution.

Current synthetic credential fixtures set/remove dummy values. A new explicitly constructed environment avoids capturing/restoring real inherited provider values. Do not pass user profile, authorization handles, OS identity credentials or broker access into the child.

SSL tests may use certifi/system CA resources; PyMuPDF/native libraries may need OS DLLs, fonts/runtime resources and temp files. P1 may expose compatibility problems under restricted permissions. Those required runtime resources must be observed/approved individually, not satisfied by granting the whole host profile/drives. Failure does not authorize broadening access or modifying tests.

Stage 4/5 found no current fixture requiring real pilot data. That remains an audited expectation, not a passing test result. Any unexpected access to original/data paths, unresolved package, missing synthetic fixture or change in collection counts stops the future copy validation. Do not remove assertions, silently skip tests or copy research artifacts.

## F. Network, host-file and credential isolation gaps

### F1. Independent verification requirements

A proposed configuration, available API, executable, service or successful Python mock test is not proof that isolation works. Later verification must address the actual launched child's token/capabilities, mappings, environment, inherited handles, brokers, loaded runtime and effective policy.

Required independent criteria:
1. **Identity/boundary evidence:** record the actual restricted identity/AppContainer capabilities or VM configuration, effective parent/child rights, permitted mappings and absence of broad host/user-drive grants. No credentials or raw token contents logged.
2. **Network policy:** establish deny-by-default for the selected child across IPv4/IPv6, TCP/UDP, DNS, loopback and non-loopback routes as applicable; review capabilities/exemptions, proxy/broker routes and subprocess descendants. An absent internet capability or disconnected guest interface is evidence to verify, not the whole proof.
3. **Controlled canary behavior:** use a reviewed native/OS-level probe independent of project/Python mocks against specifically approved local, controller-owned test endpoints. No provider APIs or real internet service is needed. Test a controlled non-loopback path as well as loopback; loopback refusal alone does not prove all outbound denial. No such probe was run now.
4. **Attempt observability:** use independently collected WFP/firewall events, appropriate OS access-denial/audit events or a reviewed controller/probe event stream to correlate each attempted socket/file operation with denial and absence of delivery/mutation. A child can catch errors; its exit code alone is not enough.
5. **File canaries:** use controller-created nonsecret files that mimic permitted/denied ACL/mapping situations. Prove permitted scratch read/write succeeds, forbidden read/write/create/rename/delete is denied, and denied canary bytes/file sets remain unchanged. Include parent-delete, path traversal, junction/link, inherited-handle and output-export cases within explicit safe scope.
6. **Original isolation:** separately review effective rights/mappings covering the actual original repository and unrelated drives without reading credentials/research data. Canary success does not automatically prove the exact final original-path policy.
7. **Credentials:** explicit environment/handle allowlist, no real .env/user profile in payload/mapping, no broker identity forwarding. Use only dummy marker canaries to check noninheritance; never test isolation by trying to read an actual secret.
8. **Outputs:** trusted controller collects logs and validates output files as inert, bounded ordinary files. No execution of child output, traversal or child-writable baseline/controller paths.

Some audit-event collection/policy inspection may require administrative authority unavailable here. If it cannot be obtained under the approved task, label the relevant property UNVERIFIED rather than relying solely on application errors. No network connection, denied-access probe, new audit policy or sandbox diagnostic process was invoked in this audit.

### F2. Current gaps

- No effective outbound-deny rule/capability or guest boundary has been inspected successfully.
- No isolated test principal/guest/controller is available and verified.
- Current ordinary token and known original directory permissions do not protect original research/code from a same-user child.
- No proof of restricted child startup/native dependency compatibility.
- No independently verified audit/attempt telemetry or safe output export.
- No reviewed offline dependency bundle or disposable install recipe.
- No durable immutable controller baseline or approved staging/protection path.
- No evidence about other-user facilities; they were deliberately not inspected.

**Any future “isolation works” claim must be scoped to the exact tested configuration.** A single denied connection or failed file read is not a universal proof. Verify defaults, paths and every controlled channel; unexplained access/observability gaps stop the trial.

## G. Independent original-data integrity strategy

Reuse Stage 4 F7 and Stage 5 section 7. The original-data checksum controller is separate from the disposable test child and never transfers original data into the copy.

Original protected roots remain those seven existing F7 roots. They are not re-enumerated, opened, hashed or otherwise inspected here. This audit relies on the prior report's scope, not new observations about their contents.

Future separately authorized trusted-controller workflow:
1. Verify original root/branch/HEAD/code/report baseline and explicit permission to read protected bytes for SHA-256.
2. Use the existing credential-exclusion, root/link/identity/race checks and exact file-set design from Stage 5. Stop on secret-like files/links/ambiguity before any open. Never hash .env or real credentials.
3. Before an approved refactor, create/seal a controller-owned manifest of original root/directory/file sets, lengths and SHA-256. It remains outside child access and outside disposable test temp/outputs.
4. Independently export only the reviewed code/test/config allowlist; an original-data manifest is **not** a data-copy manifest. The child has no original-data read capability.
5. After a future refactor, the trusted controller hashes originals again and compares exact file sets/lengths/hashes. Do not regenerate data to make a comparison pass. Report additions/deletions/changes and stop on any difference.
6. Preserve immutable before-manifest/checksums and an approved durable retention copy. No basetemp cleanup may touch them. Do not let disposable process success override a failing original integrity comparison.

Manifests detect changes; they do not prevent them. OS access protection, exact move allowances and human review remain necessary. No retention destination, data hash, backup or restore action is authorized by this report.

## H. Recommended next bounded verification task

### H1. No ready solution; preferred next investigation

No candidate is currently established as feasible or safe. The smallest useful follow-up is a **P1 AppContainer canary-only capability/isolation trial**, conditional on approval of a reviewed probe/controller and a new dedicated canary location outside the original repository. It must not copy the PhD project, import Python, run pytest, use real secrets, read research data or modify original ACLs.

This is a proposed future task, not permission to create a profile or launch anything now. If no reviewed native probe/controller can be supplied without downloads/build/install scope, first stop for that prerequisite rather than manufacture an unreviewed sandbox harness.

### H2. Bounded proposed scope

Researcher must explicitly approve:
- One temporary profile/restricted-launch attempt using current non-admin rights only; no elevation, feature/account/firewall changes or automatic fallback.
- One reviewed minimal native canary probe (hash and source/behavior reviewed), plus trusted controller; not a Python/project test environment.
- A specifically named **new** canary/controller area outside the original repo and unrelated projects, with a read-only input canary, denied canaries, a limited scratch/output area and controller-only logs. Location/nonexistence/permissions require a later check; none was inspected or created now.
- A newly constructed credential-free environment and no inherited host/user handles except approved standard I/O.
- Only specifically approved controller-owned local network canary endpoints, no provider/internet requests; scope/counters/attempt limits must be named before execution.
- Explicit lifecycle/cleanup permission for that temporary profile/canary area after logs are preserved. No automatic deletion assumed.

Proposed sequence:
1. Read-only prerequisite confirmation for the selected API/controller and current principal; no project changes. If profile/launch/audit access is denied or unclear, stop with evidence and no elevated retry.
2. Create only approved synthetic canaries/profile under the future scope; grant only exact read/scratch rights needed for the native probe. Do not grant original repository/user-drive access.
3. Launch the single probe with the explicit environment/capability/handle policy. Record actual identity/capabilities and required independent OS policy/attempt evidence.
4. Exercise allowed scratch access, denied canary read/write/delete/rename and inherited-marker absence; attempt only approved local network canaries independently of Python mocks. Check controller-side delivery/OS-denial evidence.
5. Compare canary file sets/checksums; preserve logs, state and exit codes. Unexpected delivery/access, inability to observe attempts or policy ambiguity fails the trial. No escalation to project copying/Python/tests.
6. Stop for review. A passing canary trial establishes only the tested primitive boundary; a later separately approved payload/runtime compatibility trial would still be required.

This task is smaller than a disposable project copy or VM provisioning and directly tests the currently unknown low-privilege launch boundary. It may fail at step 1. That is a useful feasibility result, not permission to choose a more privileged method silently.

### H3. P2 fallback if P1 cannot be established

If the researcher prefers a disposable VM/Sandbox boundary or P1 fails, the next separate step is an **administrator-authorized read-only Sandbox/virtualization capability confirmation**: exact feature state, hardware/firmware support, user entitlement and supported configuration controls. That step alone cannot verify isolation and must not enable/install/launch anything implicitly. Only after it passes could a separate canary-only guest trial be proposed.

No privilege change is recommended without explaining the need: current feature/firewall/hardware queries are access-denied and no usable Sandbox executable was found. Administrative approval and later enforcement/behavior verification would both be necessary; neither exists now.

## I. Human decisions and permissions still required

1. Accept that no candidate is verified and no facility is presently established usable under this session.
2. Choose whether to investigate P1's non-admin canary boundary, pursue P2's separately authorized capability inquiry, or stop. Neither is a selected production solution.
3. Approve a specific reviewed probe/controller, future external-to-original canary path, profile creation/lifecycle, local endpoint scope and telemetry access before any trial.
4. Decide what audit/effective-policy evidence is sufficient; do not accept an application-only counter as complete OS proof.
5. Confirm a code/test/config payload of the existing 156 Python files plus pyproject/requirements reference and newly empty data/results directories, with no scripts/history/venv/research data.
6. Decide isolated source-only versus local-install package profile and offline dependency supply, including native ABI and setuptools/wheel mismatch. No automatic install or VCS resolution.
7. Approve later disposable-root-specific harness assertions; original-host assertions in Stage 4/5 cannot certify a copy.
8. Approve original-data hashing/retention only as a distinct trusted-controller operation. The disposable child must never receive those data.
9. Scope any provisioning, administrator policy action, extra filesystem location or cleanup separately. Current permissions authorize this report alone.
10. Preserve scientific definitions/material identities/provenance/IDs/schemas/OA policy and U4/S6 holds. A sandbox feasibility result does not authorize V0-B, U1 or another migration unit.

## J. Actual commands, failures and change record

### J1. Exact local commands run

Commands below are the actual PowerShell/Git inspection text, not future action commands. No command invokes Python, WSL, a VM, a container, Sandbox, tests or a provider request. Read-only command discovery and registry/CIM/service metadata queries are distinguished from launching a facility.

#### Inspection 1

```powershell
Get-Location
git branch --show-current
git rev-parse HEAD
git status --untracked-files=all
git diff --name-status
git diff --cached --name-status
Get-Item docs/codex/refactor_audit/01_repository_baseline.md,docs/codex/refactor_audit/02_source_test_dependencies.md,docs/codex/refactor_audit/03_script_dependencies.md,docs/codex/refactor_audit/04_migration_plan.md,docs/codex/refactor_audit/05_validation_preflight.md | Select-Object Name,Length
Test-Path docs/codex/refactor_audit/06_disposable_isolation_feasibility.md
Get-Content AGENTS.md,docs/codex/PROJECT_CONTEXT.md,docs/codex/SCIENTIFIC_RULES.md,docs/codex/CURRENT_STATE.md,docs/codex/WORKFLOW_PROTOCOL.md,docs/codex/REFACTORING_RULES.md
```

Exit: 0. Meaningful results are recorded in A–E and J2.

#### Inspection 2

```powershell
$paths = @(rg --files src tests scripts -g '*.py'); $paths += @('docs/codex/refactor_audit/01_repository_baseline.md','docs/codex/refactor_audit/02_source_test_dependencies.md','docs/codex/refactor_audit/03_script_dependencies.md','docs/codex/refactor_audit/04_migration_plan.md','docs/codex/refactor_audit/05_validation_preflight.md'); $paths | ForEach-Object { $h = Get-FileHash -LiteralPath $_ -Algorithm SHA256; [PSCustomObject]@{path=$_.Replace('\','/');sha256=$h.Hash} } | ConvertTo-Json -Compress
```

Exit: 0. Code/report hash JSON retained; no data hashes.

#### Inspection 3

```powershell
Get-Content -Raw docs/codex/refactor_audit/04_migration_plan.md | ConvertTo-Json -Compress
```

Exit: 0. Full report read and retained.

#### Inspection 4

```powershell
Get-Content -Raw docs/codex/refactor_audit/05_validation_preflight.md | ConvertTo-Json -Compress
```

Exit: 0. Full report read and retained.

#### Inspection 5

```powershell
$osKey = Get-ItemProperty -LiteralPath 'HKLM:\SOFTWARE\Microsoft\Windows NT\CurrentVersion'; [PSCustomObject]@{ProductName=$osKey.ProductName;EditionID=$osKey.EditionID;DisplayVersion=$osKey.DisplayVersion;CurrentBuild=$osKey.CurrentBuild;UBR=$osKey.UBR;InstallationType=$osKey.InstallationType;Is64BitOS=[Environment]::Is64BitOperatingSystem;Is64BitProcess=[Environment]::Is64BitProcess} | ConvertTo-Json -Compress
$identity = [Security.Principal.WindowsIdentity]::GetCurrent(); $principal = [Security.Principal.WindowsPrincipal]::new($identity); [PSCustomObject]@{EffectiveAdministrator=$principal.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator);AdministratorsGroupInToken=($identity.Groups.Value -contains 'S-1-5-32-544');HyperVAdministratorsGroupInToken=($identity.Groups.Value -contains 'S-1-5-32-578');IsSystem=$identity.IsSystem;IsAnonymous=$identity.IsAnonymous} | ConvertTo-Json -Compress
```

Exit: 0. Meaningful results are recorded in A–E and J2.

#### Inspection 6

```powershell
try { Get-CimInstance -ClassName Win32_OperatingSystem -ErrorAction Stop | Select-Object Caption,Version,BuildNumber,OSArchitecture,DataExecutionPrevention_Available | ConvertTo-Json -Compress } catch { 'os_cim_error=' + $_.Exception.Message }
try { Get-CimInstance -ClassName Win32_ComputerSystem -ErrorAction Stop | Select-Object HypervisorPresent,TotalPhysicalMemory | ConvertTo-Json -Compress } catch { 'computer_cim_error=' + $_.Exception.Message }
try { Get-CimInstance -ClassName Win32_Processor -ErrorAction Stop | Select-Object Architecture,VirtualizationFirmwareEnabled,SecondLevelAddressTranslationExtensions,VMMonitorModeExtensions,NumberOfLogicalProcessors | ConvertTo-Json -Compress } catch { 'cpu_cim_error=' + $_.Exception.Message }
```

Exit: 0. Meaningful results are recorded in A–E and J2.

#### Inspection 7

```powershell
$features = @('Containers-DisposableClientVM','Microsoft-Hyper-V-All','Microsoft-Hyper-V','Microsoft-Windows-Subsystem-Linux','VirtualMachinePlatform','HypervisorPlatform','Containers'); foreach ($feature in $features) { try { $found = @(Get-CimInstance -ClassName Win32_OptionalFeature -Filter ("Name = '" + $feature + "'") -ErrorAction Stop); if ($found.Count -eq 0) { 'feature_no_row=' + $feature } else { $found | Select-Object Name,InstallState | ConvertTo-Json -Compress } } catch { 'feature_query_error=' + $feature + ': ' + $_.Exception.Message; break } }
```

Exit: 0. Meaningful results are recorded in A–E and J2.

#### Inspection 8

```powershell
Get-Command WindowsSandbox.exe,vmconnect.exe,Get-VM,Get-VMHost,wsl.exe,docker.exe,podman.exe,VBoxManage.exe,vmrun.exe,qemu-system-x86_64.exe -ErrorAction SilentlyContinue | Select-Object Name,CommandType,Source | ConvertTo-Json -Compress
$serviceNames = @('vmms','vmcompute','HvHost','LxssManager','WslService','hns','com.docker.service','VBoxSDS','VMAuthdService','VMnetDHCP','MpsSvc','BFE'); @(foreach ($serviceName in $serviceNames) { $svc = Get-Service -Name $serviceName -ErrorAction SilentlyContinue; if ($null -ne $svc) { [PSCustomObject]@{Name=$svc.Name;Status=$svc.Status.ToString()} } }) | ConvertTo-Json -Compress
```

Exit: 0. Meaningful results are recorded in A–E and J2.

#### Inspection 9

```powershell
$lxssKey = 'HKCU:\Software\Microsoft\Windows\CurrentVersion\Lxss'; if (Test-Path -LiteralPath $lxssKey) { $entries = @(Get-ChildItem -LiteralPath $lxssKey); [PSCustomObject]@{RegistrationKeyPresent=$true;ChildKeyCount=$entries.Count} | ConvertTo-Json -Compress; foreach ($entry in $entries) { $props = Get-ItemProperty -LiteralPath $entry.PSPath -Name DistributionName,Version -ErrorAction SilentlyContinue; [PSCustomObject]@{DistributionName=$props.DistributionName;Version=$props.Version} | ConvertTo-Json -Compress } } else { 'current_account_lxss_registration_key_present=False' }
$files = @('C:\Windows\System32\WindowsSandbox.exe','C:\Windows\System32\vmconnect.exe','C:\Windows\System32\vmcompute.exe','C:\Windows\System32\vmms.exe','C:\Windows\System32\wsl.exe'); $files | ForEach-Object { [PSCustomObject]@{Path=$_;Exists=(Test-Path -LiteralPath $_ -PathType Leaf)} } | ConvertTo-Json -Compress
```

Exit: 0. Meaningful results are recorded in A–E and J2.

#### Inspection 10

```powershell
try { Get-NetFirewallProfile -PolicyStore ActiveStore -ErrorAction Stop | Select-Object Name,Enabled,DefaultInboundAction,DefaultOutboundAction | ConvertTo-Json -Compress } catch { 'active_firewall_policy_error=' + $_.Exception.Message }
$dgKey = 'HKLM:\SYSTEM\CurrentControlSet\Control\DeviceGuard'; if (Test-Path -LiteralPath $dgKey) { Get-ItemProperty -LiteralPath $dgKey -Name EnableVirtualizationBasedSecurity,RequirePlatformSecurityFeatures -ErrorAction SilentlyContinue | Select-Object EnableVirtualizationBasedSecurity,RequirePlatformSecurityFeatures | ConvertTo-Json -Compress } else { 'deviceguard_configuration_key_absent' }
```

Exit: 1. Meaningful results are recorded in A–E and J2.

#### Inspection 11

```powershell
Get-Content tests/common/test_project.py,tests/common/test_config.py,src/psk_tmd/common/config.py,pyproject.toml
rg -n 'importlib.metadata|metadata.version|pkg_resources|__version__|get_distribution|PROJECT_ROOT|DATA_DIR|RESULTS_DIR|data/raw|data/interim|data/processed|data/external' tests/common tests/corpus/test_compound_electronegativity_real.py tests/corpus/test_pilot_pair_label_review.py tests/corpus/test_pubchem_reference_build.py
Get-Content -LiteralPath venv/Lib/site-packages/__editable__.psk_tmd_ml-0.1.0.pth
Test-Path -LiteralPath docs/codex/refactor_audit/06_disposable_isolation_feasibility.md
```

Exit: 0. Meaningful results are recorded in A–E and J2.

#### Inspection 12

```powershell
[PSCustomObject]@{OSArchitecture=[Runtime.InteropServices.RuntimeInformation]::OSArchitecture.ToString();ProcessArchitecture=[Runtime.InteropServices.RuntimeInformation]::ProcessArchitecture.ToString();PowerShellVersion=$PSVersionTable.PSVersion.ToString()} | ConvertTo-Json -Compress
```

Exit: 0. Meaningful results are recorded in A–E and J2.

### J2. Meaningful failures and evidence limits

- Win32_OperatingSystem, Win32_ComputerSystem and Win32_Processor CIM queries each returned `Access denied`. Caught-query commands exited 0; that does not mean the queries succeeded.
- Win32_OptionalFeature query for Containers-DisposableClientVM returned `Access denied` and stopped before querying later requested feature names. All requested enablement/hardware states remain UNKNOWN, not disabled.
- Get-NetFirewallProfile -PolicyStore ActiveStore returned `Access denied`. No rules/profile defaults were established, and no escalation occurred.
- DeviceGuard selected registry values produced no selected values; the combined command ended exit 1. No VBS status is inferred.
- Get-Command/standard-path/service queries returned no match for the named Sandbox/VM/container tools/services except wsl.exe, stopped HvHost and running BFE/MpsSvc. “No match in these checks” is not a comprehensive proof the whole computer lacks any such software.
- HKCU Lxss registration key was absent for the current account. No other user's registration/profile or distribution filesystem was inspected.
- First-time hash for completed report 05 was validated against its saved draft plus exact final append; the extra report relative to the earlier pre-05 snapshot was expected. It is not an unexpected baseline mutation.

No automatic approval review rejection occurred; the access-denied results above came from local OS queries. No admin retry, policy edit, DISM execution, network probe or diagnostic process was used to bypass the limits.

### J3. Files changed and completion

Created only `docs/codex/refactor_audit/06_disposable_isolation_feasibility.md`. No existing file or directory was edited, moved, deleted, staged or committed. No disposable project, profile, VM, test environment, runner, canary, scratch directory or dependency installation was created.

Sections A–J are COMPLETE. The open prerequisites are explicitly UNVERIFIED/UNKNOWN; completeness of this audit is not certification of isolation. Stop for human review. Do not create the copy, run V0-B or begin a refactor unit.

### J4. Final verification and exact Git state

The following additional read-only commands were run after report creation (both calls exit 0):

```powershell
$paths = @(rg --files src tests scripts -g '*.py'); $paths += @('docs/codex/refactor_audit/01_repository_baseline.md','docs/codex/refactor_audit/02_source_test_dependencies.md','docs/codex/refactor_audit/03_script_dependencies.md','docs/codex/refactor_audit/04_migration_plan.md','docs/codex/refactor_audit/05_validation_preflight.md'); $paths | ForEach-Object { $h = Get-FileHash -LiteralPath $_ -Algorithm SHA256; [PSCustomObject]@{path=$_.Replace('\','/');sha256=$h.Hash} } | ConvertTo-Json -Compress
```

```powershell
git branch --show-current
git rev-parse HEAD
git status --untracked-files=all
git diff --name-status
git diff --cached --name-status
Get-Item docs/codex/refactor_audit/06_disposable_isolation_feasibility.md | Select-Object Name,Length
```

Results: 211 comparisons (206 existing Python files + reports 01–05), zero path/content-hash mismatches and zero unexpected paths. Both tracked/staged name-status diffs were empty. Branch and HEAD remain `main` / `9f2544bdeea65eb1907b227adf7eca12e53fe5f9`.

Exact final `git status --untracked-files=all`:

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

nothing added to commit but untracked files present (use "git add" to track)
```

Only the designated report was written using apply_patch; no other file change occurred. No copy, isolation provisioning, connection attempt, credential/research-data read, V0-B execution or refactoring occurred. Audit COMPLETE; all candidate enforcement remains UNVERIFIED. Stop for review.



