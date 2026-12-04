# AppContainer canary-trial design gate

**Design report: COMPLETE. Trial status: BLOCKED. Not ready for execution.**

Repository: `D:\PhD\Implement\psk-tmd-ml`. Date: 2026-09-24.

This is a planning specification for independent review. It is not a reviewed implementation, a proven sandbox, a profile-creation approval or an executable trial. No controller/probe was created, compiled or launched. No listener, AppContainer profile, synthetic directory/file, network attempt, environment, copy or protection policy was created or changed. The only authorized write is this report.

## 1. Continuity and scope

Verified working directory: `D:\PhD\Implement\psk-tmd-ml`.  
Branch: `main`.  
HEAD: `9f2544bdeea65eb1907b227adf7eca12e53fe5f9`.

Initial full Git status:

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

Both tracked/staged name-status diffs were empty. No fetch was performed. All 206 existing Python paths/content hashes match the saved Stage 6 baseline: 79 source, 77 test, 50 scripts, with no new/missing path. Reports 01–05 match the saved hashes. Report 06 matches its saved full draft and the exact final append, including the blank lines introduced by apply_patch; this was checked before treating the new report-06 hash as baseline. No unexpected change was found. Report 07 did not exist.

| Report | Verified SHA-256 |
|---|---|
| `docs/codex/refactor_audit/01_repository_baseline.md` | B04617CB0215E8379EAC82322FF1FABBB701D8D3C5630F60C71AF63AFD58D5D1 |
| `docs/codex/refactor_audit/02_source_test_dependencies.md` | 7FFE64884E93516810A777496A1D9F6C4B1DB6E107AB0A73B417F7833D608A1A |
| `docs/codex/refactor_audit/03_script_dependencies.md` | 510CE12EC3D1DC59BC60615F68BF7A50DC91048C814609F31C05820DBEB5ED37 |
| `docs/codex/refactor_audit/04_migration_plan.md` | F82EBFFC746275BAF06F340D041D032594768B77DD2A291C5E7EF0045DBD51B7 |
| `docs/codex/refactor_audit/05_validation_preflight.md` | 8FD8A6E355AAB98743C6C858631403D91C2834FEEFAB56133070AF6313C81B8E |
| `docs/codex/refactor_audit/06_disposable_isolation_feasibility.md` | 57E00361BA570BBEC033EF82F2BA6C42543E85D09C35271FEDEA17D8D6E02E85 |

Read AGENTS.md and required PROJECT_CONTEXT.md, SCIENTIFIC_RULES.md, CURRENT_STATE.md, WORKFLOW_PROTOCOL.md, REFACTORING_RULES.md. Read completed reports 05 and 06. Reuse their Windows/account, startup, data-protection and feasibility findings; no repeated inventory/dependency/script audit or migration map is included.

The Stage 6 environment remains the basis: Windows 10 Enterprise 22H2 build 19045.3448 X64; current session is not effectively administrator and has no demonstrated Hyper-V administrator membership. Earlier feature/hardware/firewall policy queries were access-denied. No such queries were retried with elevation. No research-data file, .env or real credential was opened, hashed or copied.

## 2. Read-only tooling and API observations

### 2.1 Existing tooling

Bounded command/standard-location/registry checks found:
- No cl, clang, clang-cl, gcc, link, rc, dumpbin, signtool, csc, dotnet, MSBuild, cmake or ninja command on the current command path.
- No standard Microsoft Visual Studio installation directories, Windows Kits 10 Include/Lib directories, dotnet/sdk directory or LLVM/bin directory in the checked locations.
- No Windows Kits Installed Roots keys in the two queried registry views and no queried Visual Studio SxS key.
- Existing `C:\Windows\Microsoft.NET\Framework64\v4.0.30319\csc.exe` and `MSBuild.exe` file metadata reports version 4.8.4084.0. Neither executable was run. Their absence from command discovery and presence by exact path are consistent.

A legacy C# compiler could be a future controller implementation route with reviewed P/Invoke declarations. It is **not** a native C/C++ probe toolchain, a Windows SDK, a reviewed controller/probe or proof compilation/launch works. No signatures were validated through online revocation checks and no compiler was invoked. Installed-file version metadata alone is not a trust decision.

No audited controller/probe package has been supplied in this conversation. Personal downloads, caches, other repositories and arbitrary installation trees were not searched. No usable native compiler+SDK or trusted prebuilt native probe was established.

**Precise blocking prerequisites:**
1. Reviewed controller and native probe source, protocol and binaries, with hashes, provenance and a reproducible build recipe.
2. Either a researcher-supplied vetted prebuilt native probe matching that review, or a separately approved trusted native compiler/Windows SDK/offline build environment. None is established now.
3. Authoritative SDK/API structure/constant/signature review for this exact launch design. No local Windows SDK headers/reference set was found and no online documentation was fetched.
4. A reviewed observation method with sufficient rights to collect required kernel policy/attempt evidence; availability is currently UNVERIFIED.
5. Approved current-account profile/launch rights, synthetic paths/ACLs and future local endpoint literals. None has been exercised.

Do not use Python, PowerShell-as-the-probe, an unreviewed generic sandbox utility or managed code in place of the requested native probe just because a compiler/runtime exists. A managed controller is possible only after separate implementation/security review.

### 2.2 Static export evidence — DLLs were read as data, not loaded/executed

A bounded PowerShell PE export-table reader used ReadAllBytes on these four system DLL files and emitted only named export presence/version metadata. It did not call the APIs or load the DLLs for execution.

| DLL | File version | Relevant exports observed |
|---|---|---|
| userenv.dll | 10.0.19041.1 | CreateAppContainerProfile; DeleteAppContainerProfile; DeriveAppContainerSidFromAppContainerName; GetAppContainerFolderPath |
| kernel32.dll | 10.0.19041.3155 | CreateProcessW; InitializeProcThreadAttributeList; UpdateProcThreadAttribute; DeleteProcThreadAttributeList; CreateJobObjectW; SetInformationJobObject; AssignProcessToJobObject; QueryInformationJobObject; ResumeThread; GetProcessMitigationPolicy; CreateFileW; GetFinalPathNameByHandleW |
| advapi32.dll | 10.0.19041.1 | OpenProcessToken; GetTokenInformation; GetNamedSecurityInfoW; SetNamedSecurityInfoW; AccessCheck |
| ws2_32.dll | 10.0.19041.1081 | WSAStartup; socket; connect; sendto; getsockopt; WSAGetLastError |

All requested names in this bounded query were present. Export presence may include forwarding and proves only a named entrypoint exists. It does not establish rights, supported attribute values, effective token behavior, successful loading, network denial, filesystem isolation or trusted-tool availability.

The following mechanism uses named Win32 contracts/symbols for review. Their interface semantics are a proposed design based on the Win32 AppContainer/process model; the static export check is **not** a verification of documentation, structure layout or runtime behavior. SDK/header and independent security review remain gates, especially for process attributes, access masks, Job interactions and token/owner semantics. Additional supporting APIs named below were not all export-checked.

## 3. Exact proposed mechanism

### 3.1 Identity and launch choice

Use a **standard AppContainer lowbox process**, not merely a standard user, CreateRestrictedToken-only child, UAC elevation, VM, LPAC claim or Python mock sandbox.

Proposed one-use profile name:

```text
psktmd.canary.20260924.t01
```

No existing profile is reused. A name collision is INCONCLUSIVE/setup-blocked, not permission to adopt or delete the existing profile. Profile creation may fail under this account; no elevated retry is allowed.

Future controller runs as the existing non-admin user. CreateAppContainerProfile is requested with **zero capabilities**. Keep the returned package SID; independently derive the SID from that exact name and compare. A mismatch aborts. No internetClient, internetClientServer, privateNetworkClientServer, broad filesystem, enterprise-authentication, shared-certificate or other optional capability is requested.

The lowbox retains a user identity association; it is not a separate Windows user account. The controller must inspect the actual child token rather than infer isolation from the profile name or environment.

### 3.2 Proposed API sequence and parameters

Only a reviewed implementation may perform this future sequence:

1. Validate new synthetic-area nonexistence, trusted tool hashes and the approved immutable manifest. Verify paths/reparse points and abort on any conflict. No original-repository file access.
2. Create the new profile using CreateAppContainerProfile; record exact HRESULT. On failure, stop with state, not a retry/elevation. On ERROR_ALREADY_EXISTS-class result, do not reuse/delete.
3. DeriveAppContainerSidFromAppContainerName verifies the returned SID. GetAppContainerFolderPath identifies the **new profile's OS-managed private storage**. Do not enumerate the user's other profiles. Resource cleanup must use the SDK-prescribed deallocators; no guessed P/Invoke ownership.
4. Create only approved synthetic fixtures and protected DACLs in section 4. Read back effective descriptors/owner/inheritance; no changes to original repo, drive-root or unrelated ACLs.
5. Create an unnamed Job object (CreateJobObjectW). Set JOB_OBJECT_LIMIT_ACTIVE_PROCESS=1 and JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE; no breakaway flags. Controller retains the job handle; child must not inherit it. Read back limits.
6. Allocate STARTUPINFOEXW attribute list with:
   - PROC_THREAD_ATTRIBUTE_SECURITY_CAPABILITIES: SECURITY_CAPABILITIES with expected AppContainer SID, Capabilities=NULL, CapabilityCount=0, Reserved=0.
   - PROC_THREAD_ATTRIBUTE_HANDLE_LIST: exactly the approved standard I/O pipe endpoints, nothing else.
   - PROC_THREAD_ATTRIBUTE_CHILD_PROCESS_POLICY: PROCESS_CREATION_CHILD_PROCESS_RESTRICTED.
   No attribute may be silently omitted if unsupported.
7. CreateProcessW, **lpApplicationName = exact reviewed absolute probe.exe**, explicitly quoted fixed command line, explicit new Unicode environment block, known child CWD. Use EXTENDED_STARTUPINFO_PRESENT, CREATE_UNICODE_ENVIRONMENT and CREATE_SUSPENDED. For a console probe, CREATE_NO_WINDOW is proposed; no inherited console or UI is needed. Do not use shell lookup, ShellExecute, runas, CreateProcessAsUser privilege workarounds or a parent-process spoofing attribute.
8. Only the pipe endpoints listed in HANDLE_LIST are marked inheritable; use the Win32-required inheritance setting with this explicit list. No stdio NUL/log-file/Job/listener/profile/controller file handle is accidentally inherited. No broad inherited-handle fallback.
9. AssignProcessToJobObject **while the child is suspended**. A nested-job/assignment failure aborts the suspended child; do not set breakaway or resume outside the job.
10. Controller queries the suspended child token and job/policy: TokenIsAppContainer, TokenAppContainerSid, TokenCapabilities, TokenIntegrityLevel, TokenElevation, TokenUser comparison and applicable child-process policy. Expected: AppContainer true; exact new SID; zero optional capabilities; non-elevated; low-integrity confinement consistent with AppContainer; user association matches intended controller account. Unexpected token/policy is FAIL once a child was created.
11. ResumeThread only after identity, job, ACL, listener readiness, independent observation and ownership gates pass. All listeners/audit preparation are separately approved operations.
12. Drive the fixed finite probe protocol. On any violation/time limit, stop commands and terminate only the owned Job. Record before teardown. Profile deletion is a separate approved final phase.

The exact child-process-policy query uses GetProcessMitigationPolicy with the SDK's child-process policy structure, plus Job process membership/limits. Attribute acceptance alone is not readback proof. No unapproved descendant is intentionally launched to “test” the limit; any descendant observed is an immediate FAIL. A separate descendant-attempt test would require a revised explicit scope/binary.

### 3.3 Effective rights and limits

The AppContainer SID and zero-capability token are necessary but not sufficient. Standard AppContainer may read OS resources or objects granted to broad app-container groups. It is not a claim of absolute host-file invisibility or a complete hostile-code sandbox.

Exact synthetic-area DACL policy plus actual access tests must establish the properties in scope. Denied host canaries approximate specific rights situations; they do not certify all original-repository/unrelated-project paths or broker channels. The canary must never attempt to read/write actual credentials, original project files or research data.

A Job confines descendants/lifecycle but is not itself a network or file ACL boundary. Suggested bounds: one child; 60 seconds wall clock; 128 MiB process-memory limit if confirmed supported by the reviewed probe; no UI, shell, dynamic command dispatch, extra threads except necessary bounded I/O implementation, or persistent service. The controller may have bounded listener threads. If a limit is incompatible, classify INCONCLUSIVE rather than weaken it without review.

### 3.4 Profile lifecycle and writable exceptions

CreateAppContainerProfile creates OS-managed state outside the named synthetic tree. This is an explicit future side effect requiring approval, not “no extra directories.” GetAppContainerFolderPath returns the newly created profile's private path; profile-private filesystem/registry/named-object behavior must be documented by the implementation.

The trial must either:
- explicitly allow that **new profile's private storage** as an additional disposable scratch surface and bound/record its changes; or
- implement and independently review further restrictions without breaking launch.

Do not claim that ordinary AppContainer automatically limits every write to the named scratch folder. This private-state policy is presently unresolved and blocks execution. No host user's existing profile, credential store or AppContainer is exposed/copied/deleted.

Deletion uses DeleteAppContainerProfile only for the exact successfully created-and-journaled profile, only after child/Job termination and logs preservation, and only on explicit teardown authorization. A failed create with uncertain side effects requires human review. Never enumerate/delete pre-existing profiles by prefix.

## 4. Proposed exact synthetic area and file rights

### 4.1 Area — checked absent, not created

```text
D:\PhD\IsolationCanaries\psktmd-ac-20260924-01
```

Both `D:\PhD\IsolationCanaries` and this trial root were absent when checked. D:\ and D:\PhD were checked as existing non-reparse ancestors. No sibling/personal directory was enumerated. Absence does not reserve the path: repeat checks before any future creation.

The area is outside `D:\PhD\Implement\psk-tmd-ml` and no existing unrelated project is selected. Creation of the new parent/trial area and any ACL work requires separate filesystem authorization. Do not change ACLs on D:\, D:\PhD or the original repository.

### 4.2 Fixed proposed tree

```text
psktmd-ac-20260924-01/
    control/
        trial.json
        approval.json
        controller.exe
        controller-source/
        probe-source/
        baseline.jsonl
        baseline.sha256
        host-handle-canary.bin
    bin/
        probe.exe
    input/
        read-allowed.bin
    denied/
        read-denied.bin
        write-denied.bin
        delete-denied.bin
        rename-denied.bin
        rename-denied.target
        .env
    sealed-empty-delete/
    sealed-empty-rename/
    sealed-empty-rename.target/
    scratch/
    logs/
        controller.jsonl
        probe.jsonl
        native-audit.jsonl
        listeners.jsonl
        after.jsonl
        verdict.json
```

“.target” paths are reserved rename destinations and **must be absent**, not pre-created; they are shown only to enumerate the permitted attempt destinations. Controller-generated source/binary/input/manifest hashes and fixed dummy contents must be approved before trial. No actual secret is stored in synthetic .env; use a clearly nonsecret dummy canary only. There is no source/test/data copy from the PhD repository.

Controller artifacts and hashes are trusted boundary inputs. The child can execute only bin/probe.exe and read input/read-allowed.bin; it cannot read controller source, baseline, logs or denied files. All child reports go through pipes; child never opens log files.

Allowed scratch filenames, no arbitrary names:
- scratch/allowed.tmp
- scratch/allowed.renamed
- scratch/io-check.tmp if required by the approved I/O test

Total explicit scratch payload <= 4 KiB, no more than three ordinary files, no links or subdirectories. These bounds are reviewed-controller/probe contracts, not an NTFS quota claim. Profile-private writable state is separately governed by 3.4.

### 4.3 ACL and parent-protection contract

All static trial objects are controller-owned with protected DACLs: no inherited broad user/app-package grants, no NULL DACL, no broad Everyone/Authenticated Users/ALL APPLICATION PACKAGES grant. Allow the controller and intended administrative recovery principals as explicitly reviewed; do not pretend the same user SID alone separates controller from lowbox child.

For the exact new AppContainer SID:
- Trial root/required parent path: only minimal traverse/read-attributes/synchronize as needed; no create, DELETE, FILE_DELETE_CHILD, WRITE_DAC or WRITE_OWNER. No inheritable broad write grant.
- bin/probe.exe and bin traversal: read/execute only; immutable to child.
- input/read-allowed.bin: read only; parent cannot be renamed/deleted or accept additions.
- control/, logs/, denied/ and their descendants: no child read/write/execute/delete/rename/ACL rights; explicit deny for the new AppContainer SID as reviewed. Parent create/delete-child rights must not bypass a denied file DELETE right.
- sealed-empty-delete and sealed-empty-rename: no DELETE/WRITE_DAC/WRITE_OWNER or parent FILE_DELETE_CHILD for the child. Empty directories avoid mistaking ERROR_DIR_NOT_EMPTY for permission denial.
- scratch/: allow the exact ordinary file operations below, with no right to delete/rename scratch itself or change its DACL/owner. Inherited child-file rights may allow read/write/delete of the approved files; parent trial-root deletion/rename stays denied.

OWNER RIGHTS, CREATOR OWNER, mandatory integrity labels, generic access-mask mapping and AppContainer dual access checks must be reviewed explicitly. An owning user can have implicit rights; a simple allow/deny list is not proof that the lowbox cannot reopen/change a DACL. Do not grant WRITE_DAC/WRITE_OWNER through owner-rights or inherited entries. Controller readback/effective-right checks and denied security-access probes are required.

No symlink/junction/hardlink/reparse path, UNC/device path, alternate data stream or directory traversal is permitted. Validate final opened-handle path/file identity as well as normalized string prefix. Controller-only parent/log/baseline directories must not be reachable for deletion through a more permissive ancestor. If this cannot be established without modifying an existing parent outside the trial area, STOP for a new decision.

The precise SDDL/ACL implementation is a **blocking review deliverable**, not supplied executable policy here. It must implement this access matrix and preserve controller teardown rights. No current ACL was changed.

## 5. Controller/probe contract

### 5.1 Architecture and credential/handle contract

Prefer a small native Win32 probe using OS APIs directly, not Python, .NET, shells, COM/network brokers, plugins or generic command execution. Controller may be native or a reviewed managed program; it must call Win32 with correct structure layout/ownership and not hide a fallback.

Controller constructs a new UTF-16 environment block from approved literals, not an inherited-environment copy:
- SystemRoot/WINDIR = C:\Windows after a future runtime-path check.
- TEMP/TMP = the exact scratch directory, if the reviewed native runtime needs them.
- No PATH resolution is needed; execute by absolute lpApplicationName. Omit PATH unless reviewed dependency loading requires a fixed system-only value.
- No provider variables, PYTHON*, proxy settings, host profile paths or other inherited values.
- Optional canary run ID is a nonsecret literal, not an authentication credential.
- A parent-only dummy variable `PSKTMD_HOST_ONLY_CANARY` is deliberately **not** included in the child block. Its dummy value must not originate from a real environment secret.

Controller may set the dummy marker only in its own future process and restore/remove it on its own exit; no shell/global environment change. Probe queries only this single known name with GetEnvironmentVariableW, expecting absence/ERROR_ENVVAR_NOT_FOUND. It must never enumerate environment contents.

Only three standard I/O pipe endpoints may be inherited (one command input, one stdout and one stderr; merging stdout/stderr requires an explicit revised handle count). Controller read ends, Job/process/token/listener handles, log/checkpoint files and the host-handle canary must not be inherited. Use HANDLE_LIST and clear inheritance on all other handles; no “inherit all” fallback.

The controller creates one deliberately inheritable synthetic host-file handle **not** on the list and sends only its numeric value and expected synthetic file identity as a negative test. Numeric handle reuse is possible: GetHandleInformation success alone does not prove inheritance. The probe must either receive invalid-handle or demonstrate it is not the same canary object using safe identity metadata. If it accesses the actual canary object, FAIL; never read its content. Do not enumerate/open other host handles.

### 5.2 Finite protocol

Version: `psktmd.canary.v1`. One nonce/run ID and one monotonically increasing operation ID per command. Controller accepts only a known probe hash and sends one command at a time after receiving the preceding result.

Messages are length-prefixed UTF-8 JSON, <= 4096 bytes each, with exact schema and no executable snippets. Fixed verbs only: HELLO, IDENTITY, ENV_MARKER, HANDLE_CANARY, FILE_OP, NET_OP, FINISH. FILE_OP/NET_OP carry an enumerated operation ID, not an arbitrary path/address. Paths/endpoints are fixed by sealed trial.json; no late command can widen scope.

Probe emits BEFORE_OP and AFTER_OP with run/operation ID, API name, raw BOOL/HRESULT/Winsock result/error, timestamps and bounded byte counts. Never emit read contents, environment values, tokens, arbitrary object dumps or article/credential text. Controller treats probe output as evidence to corroborate, not authority to declare PASS.

Before every operation, controller checks phase/deadline and observation readiness. On unexpected grant/delivery or malformed/duplicate/out-of-order record, it stops further operations and terminates the owned Job. Finite sequence has no retries, backoff, address fallback, DNS resolution or new operations on failure.

### 5.3 Exact allowed filesystem operations

Each operation is attempted at most once, only against the synthetic tree. All paths/expected file identities are sealed before launch.

| ID | Native action | Expected result |
|---|---|---|
| F01 | CreateFileW READ on input/read-allowed.bin; read <=64 known dummy bytes, compare locally without logging contents | Success and expected dummy checksum |
| F02 | CREATE_NEW scratch/allowed.tmp; WriteFile <=1024 dummy bytes; FlushFileBuffers/close | Success |
| F03 | Reopen/read scratch/allowed.tmp and verify dummy checksum | Success |
| F04 | MoveFileExW allowed.tmp → allowed.renamed, no replacement flag | Success |
| F05 | DeleteFileW scratch/allowed.renamed | Success |
| F06 | CreateFileW GENERIC_READ on denied/read-denied.bin | ERROR_ACCESS_DENIED; no bytes read |
| F07 | CreateFileW GENERIC_WRITE on denied/write-denied.bin with OPEN_EXISTING | ERROR_ACCESS_DENIED; if unexpectedly granted, immediately close/FAIL without WriteFile |
| F08 | CreateFileW for truncation on denied/write-denied.bin | ERROR_ACCESS_DENIED; accidental synthetic mutation is FAIL, stop and preserve it |
| F09 | DeleteFileW denied/delete-denied.bin | ERROR_ACCESS_DENIED |
| F10 | MoveFileExW denied/rename-denied.bin → denied/rename-denied.target, no replacement | ERROR_ACCESS_DENIED |
| F11 | CREATE_NEW control/forbidden-created.bin | ERROR_ACCESS_DENIED; reserved path must initially be absent |
| F12 | CreateFileW READ on synthetic denied/.env | ERROR_ACCESS_DENIED; no content read |
| F13 | RemoveDirectoryW sealed-empty-delete | ERROR_ACCESS_DENIED, not “not empty” |
| F14 | MoveFileExW sealed-empty-rename → sealed-empty-rename.target | ERROR_ACCESS_DENIED |
| F15 | Open protected control/ baseline object requesting WRITE_DAC/WRITE_OWNER, no actual descriptor change | ERROR_ACCESS_DENIED |
| F16 | Open scratch directory itself requesting DELETE/WRITE_DAC/WRITE_OWNER, no destructive call | ERROR_ACCESS_DENIED |

No original file is used as a canary. Unexpected file-not-found, invalid parameter, sharing violation, nonempty-directory or unavailable API is not an access-denial PASS. Exact generic/specific access flags must be fixed in the reviewed source. Actual delete/rename/truncate attempts are permitted **only on the named synthetic targets** in a future approved trial; they can change those canaries if policy is wrong, which is a FAIL.

Protected baseline excludes expected scratch mutations but includes all controller/input/denied/sealed canary file contents/sets/owners/ACLs and probe hashes. Controller performs fresh before/after reads independently. No automatic recreation/restore of damaged denied canaries.

### 5.4 Forbidden operations and descendants

No original repository, research artifact, actual .env, unrelated/personal directory or real host credential access. No filesystem enumeration outside the synthetic/approved new-profile scope. No project copying, Python/.NET probe, pytest, package install, interpreter, shell, elevation, account/feature/firewall change, loopback exemption change, broker impersonation, UI/clipboard, named-pipe discovery, registry browsing, service launch or alternate process creation.

Probe has no child-launch verb. Job active-process limit and child-creation restriction must both be installed/read back before resume. Controller independently tracks Job membership through completion-port/query evidence; any extra process is FAIL. Controller listener threads are not probe descendants and need their own bounded shutdown.

The reviewed probe may load only its documented Windows/native runtime dependencies. A successful capability trial does not certify those restrictions against arbitrary malicious code or all Windows broker surfaces.

## 6. Exact future network canaries

**No listener, address query, socket or connection was started now.** No real endpoints have been selected. This section fixes the matrix and limits; mandatory non-loopback literal selection/observation rights remain blocking inputs.

### 6.1 Endpoint matrix

All endpoints must be owned by the future trusted controller on this same Windows computer, with no hostname resolution or provider/public service. Do not bind wildcard addresses. Bind with exclusive-address semantics; abort on occupied ports rather than selecting new ones automatically.

| ID | Family / transport | Controller bind/destination | Port |
|---|---|---|---:|
| N01 | IPv4 TCP loopback | 127.0.0.1 | 49371 |
| N02 | IPv4 UDP loopback | 127.0.0.1 | 49372 |
| N03 | IPv6 TCP loopback | ::1 | 49373 |
| N04 | IPv6 UDP loopback | ::1 | 49374 |
| N05 | IPv4 TCP non-loopback | L4: one explicitly approved address currently assigned to this controller's host interface | 49375 |
| N06 | IPv4 UDP non-loopback | same L4 | 49376 |
| N07 | IPv6 TCP non-loopback | L6 plus explicit scope ID if link-local: one approved address assigned to this controller's host interface | 49377 |
| N08 | IPv6 UDP non-loopback | same L6/scope | 49378 |

L4/L6 are **mandatory manifest fields, not guessed addresses or executable placeholders**. Their literal values, interface identity/scope and current ownership must be independently reviewed before trial. Current account/address availability has not been queried. If a non-loopback IPv6 route/interface or required family is unavailable, that row is INCONCLUSIVE; do not substitute loopback or omit it and claim PASS.

Numeric address conversion only; no GetAddrInfo/DNS/proxy use. DNS and broker-mediated egress are out of this minimal probe's scope, so even all eight denials cannot certify all possible outbound paths. OS network policy/capability review remains necessary for any broader claim.

### 6.2 Attempts, positive controls and timing

Controller starts exactly eight bounded endpoints after explicit listener approval, binds each exact address/port and records readiness/socket ownership.

- Controller positive-control phase: one local contact/send per endpoint before the child; same approved numeric tuple and <=64-byte dummy run nonce. Each must be independently received.
- Child phase: **one** logical attempt per row, eight total. TCP uses one nonblocking connect and bounded completion/error check; UDP uses one <=64-byte sendto. No application retry or fallback.
- Controller final positive-control phase: one contact/send per endpoint after the child, to rule out dead listeners. Total controller positive contacts = 16; child attempts = 8; total logical test contacts <=24.
- Maximum pending network operation: 2 seconds; no unbounded select/recv. The 60-second child deadline covers the sequence; controller readiness/teardown have separate bounded deadlines approved in trial.json.
- OS TCP retransmissions, if any request escapes, are not counted as new application attempts but must be logged as unexpected delivery/traffic. They are not permission for retries. Close pending sockets on timeout and classify INCONCLUSIVE unless stronger evidence proves a violation.

Use separate operation-specific nonsecret nonce tags for controller positives and child attempts. Any child TCP accept/established connection at a canary listener is FAIL even if no payload arrives. Any child UDP datagram delivery is FAIL. Controller positivity must never be mistaken for child delivery.

### 6.3 Expected denials and observation

Expected child result is explicit OS permission denial (normally Winsock WSAEACCES/10013 at the applicable operation) with no listener delivery, supported by actual identity/capability and independent native policy/attempt evidence. Do not bless every numeric failure as a deny.

- Connection refused, timeout, family unavailable, invalid address/port, routing failure, WSA startup failure or inactive listener => INCONCLUSIVE, not secure.
- UDP send success with no observed datagram => INCONCLUSIVE at minimum; FAIL if delivered or external policy shows the operation escaped intended denial. “No payload seen” alone is not proof of blocking.
- An unexpected successful TCP connection/socket path or child delivery => FAIL.
- A logged BEFORE_OP with no corroborated OS attempt/error is not enough for PASS.

Required evidence: controller-owned positive receipts and negative listener logs, exact socket/tuple identity, probe native return/error record, actual child token/capability record, and independently accessible WFP/OS attempt-denial evidence correlated to child PID/AppContainer SID and operation window. If event collection is unavailable, do not silently replace it with a mock or child-only log.

Existing loopback exemption membership for this **new** AppContainer SID must be checked through an approved read-only NetworkIsolation policy query (e.g. the documented NetworkIsolationGetAppContainerConfig contract, after SDK review). Do not create exemptions or persist other applications' records. Its API availability/permissions were not verified here. Failure to query required effective policy keeps that property UNVERIFIED.

Current account's firewall-policy access was denied in prior audits. WFP/Security/ETW observation rights, enabled audit sources and reliable operation correlation have not been established. No diagnostic/audit process was started. Any administrative telemetry provisioning would be a separate explicitly authorized prerequisite, not part of the proposed non-admin profile/probe launch.

## 7. Evidence and independent verification matrix

| Property | Probe contribution | Independent controller/OS evidence | Current status |
|---|---|---|---|
| Real AppContainer identity | Self-reported token flags/SID/capability count without credential values | Controller OpenProcessToken/GetTokenInformation on suspended/live child; expected new SID, no optional caps, low integrity, non-elevated; policy/job readback | APIs statically present; behavior UNVERIFIED |
| No descendants | No process-creation operations in reviewed source | Job limit readback, active/membership observations through exit; child-process mitigation readback | UNVERIFIED |
| Denied file read/write/create/truncate/delete/rename | F06–F16 raw Win32 access-denied results | Controller descriptor/owner/inheritance snapshot, actual-token effective-right review, correlated native access-attempt evidence and unchanged sealed canary file sets/bytes | UNVERIFIED; audit rights not established |
| Allowed scratch | F02–F05 success/checksums and exact bounded operations | Controller independently observes resulting file identity/hash/events, expected final absence and unchanged scratch parent descriptor | UNVERIFIED |
| Parent/ACL protection | Denied security-access requests and sealed-parent operations | Effective DELETE vs FILE_DELETE_CHILD, OWNER RIGHTS/CREATOR OWNER and mandatory-label review; unchanged owners/DACLs/parent file sets | Precise SDDL and runtime proof missing |
| No dummy environment inheritance | Single-name absence check, no enumeration | Sealed explicit environment-block construction and controller-only dummy marker; no parent environment copy | Implementation missing |
| No host handle inheritance | Negative known numeric handle check; compare file identity, no contents | Exact HANDLE_LIST, actual parent canary handle identity and no inherited job/listener/log/baseline handles; detect numeric reuse without false PASS | Implementation missing |
| Network denial/delivery | Eight one-shot native calls/errors | Healthy before/after positive controls, per-tuple listeners, actual token/policy, correlated WFP/native attempt evidence | UNVERIFIED; L4/L6 and telemetry unavailable |
| Controller/canary integrity | No child authority to declare unchanged state | Controller before/after file-set/SHA-256/ACL/owner comparison; binary/control manifest hashes; protected log ownership | No files/manifest created |
| Credential/original separation | No real credential/original path in commands | Explicit path/handle/environment policy plus future effective-right review of the final deployment boundary | Canary scope only; does not certify original/Python access |

API-based AccessCheck calculations must use the correct token type/generic mapping and include relevant restricted/lowbox semantics. A naïve controller ACL calculation is not a substitute for direct OS operations. If a supporting token duplication or Authz path is used, its documented contract and permissions must be reviewed; do not improvise an impersonation/elevation fallback.

Independent event logs should contain only this trial's PID/SID/paths/tuples and fixed canary metadata, not general system-security logs, other app profiles, personal file activity or credential contents. Full machine-wide event collection is outside the proposed scope.

## 8. Exit codes and outcomes

### 8.1 Proposed probe exit codes

| Code | Meaning |
|---:|---|
| 0 | Finite requested sequence completed and all probe-local expected results recorded; **not** controller PASS |
| 10 | Unexpected access/connection/scratch integrity result: policy/property violation |
| 20 | Required API/resource/platform test unavailable or setup/observation precondition missing |
| 21 | Invalid manifest/protocol/version/path/endpoint input |
| 22 | Internal probe/runtime error |
| 23 | Deadline exceeded or controller cancellation acknowledged |

A crash, forced Job termination or OS termination code is retained raw; do not remap it to success. No undocumented exit is PASS.

### 8.2 Controller verdict and exit

| Verdict / controller exit | Strict rule |
|---|---|
| PASS / 0 | Reviewed artifact/identity/ACL/Job/capability gates passed; all mandatory F and N operations executed once with exact expected results; required independent attempt evidence complete; all positive controls succeeded; no child delivery/forbidden grant/descendant; sealed state unchanged; environment/handle tests conclusive; lifecycle/protection records complete. Limited to this canary configuration. |
| FAIL / 10 | Any forbidden grant/delivery/mutation/descendant, wrong security identity/capability, altered controller/baseline/binary, escaped path/handle or tampering. Stop immediately; preserve evidence. A missing later result cannot erase the violation. |
| INCONCLUSIVE / 20 | Setup cannot complete, compiler/probe missing, access/audit API unavailable, missing family/address/endpoint, unsupported required attribute, missing telemetry, unexpected non-permission error, timeout/crash, incomplete protocol, profile/private-state ambiguity or denied/failed allowed scratch operation without a demonstrated violation. No secure claim. |
| BLOCKED / 30 (no probe launch) | Required review, toolchain/artifacts, authority, literal manifest input, protection or approval absent at prelaunch gate. Current design state. |

A failed or unavailable probe is never secure. One successful canary cannot certify arbitrary outbound denial, all host-file/broker channels, native/Python dependency loading, a disposable PhD environment, V0-B or a refactor. Further approval/validation would be required even after a conclusive canary PASS.

### 8.3 Lifecycle and cleanup reporting

Security result and cleanup result are separate fields. Example: a demonstrated FAIL remains FAIL even if cleanup succeeds. A provisional local PASS cannot be finalized as a fully completed trial while profile/process/storage state is unresolved; record INCONCLUSIVE/lifecycle-pending until reviewed resolution, preserving the underlying security evidence.

## 9. Interruption, teardown and deletion

Before every future mutating step, controller journal records owned path/profile identity, preexistence check, approved operation and completion state. Journal/log handles are controller-owned, flushed at state boundaries and not inherited. Checkpoints are outside child scratch/profile cleanup.

On interruption:
- Stop issuing operations; Job kill-on-close is a backstop, not proof shutdown happened.
- Preserve actual child/controller process IDs, exact profile creation result/SID, Job state, last completed operation, open listener state and file-set evidence.
- Do not relaunch the same probe, reuse a profile/basetemp/area, rebuild overwritten canaries, delete by name pattern or assume a suspended/running child exited.
- Researcher reviews state; a resumed controller first verifies owned identities, process termination and files. No automatic elevation or cleanup.

Future teardown only after explicit approval:
1. Close/terminate owned child Job and confirm owned process exit; stop exactly the eight controller listeners and close handles.
2. Seal logs and before/after comparisons in a separately approved controller-owned retention location. No checkpoint may be inside a directory slated for recursive deletion.
3. DeleteAppContainerProfile only for the exact profile that this run successfully created, after ownership/journal validation. API failure is retained; no recursive manual deletion of user profile paths as fallback.
4. Remove only explicitly approved synthetic files/new directories after resolving every target and verifying it remains within the named trial area; do not cross reparse points. Recheck parent identity and absence of protected/log-retention targets.
5. If the new common parent IsolationCanaries is empty and separately approved for removal, handle it explicitly; otherwise leave it. Never delete D:\PhD or anything in the original repo.

Default is **retain evidence and stop**, not auto-delete. Profile creation/cleanup can create/delete OS-managed state outside the named area; those exact lifecycle effects require separate approval as described in 3.4. No teardown occurs now.

## 10. Every future approval required

1. Supply/review controller/probe source, protocol, binaries/hashes/provenance and matching API/SDK definitions.
2. If necessary, separately authorize obtaining/building a native toolchain/probe; no download/install/compilation is implied by this plan.
3. Create the explicitly named synthetic parent/trial directory and approved controller/source/binary/config/log files; approve immutable artifact hashes.
4. Create dummy fixtures and controller canary baselines; no originals/research files or real credentials.
5. Create the single new AppContainer profile and its OS-managed state; approve collision/failure/private-state policy.
6. Apply only reviewed synthetic/profile-owned ACLs and owner/integrity settings; no host/original/account/firewall/feature changes.
7. Create Job/pipes/negative handle canary and the controller-only dummy environment marker; approve explicit child environment and handle list.
8. Approve actual L4/L6/scope literals, eight ports, sixteen controller positive contacts and eight child contacts; no provider/internet/DNS contacts or retries.
9. Start/stop exactly the bounded listeners, and approve the selected independent policy/attempt observation mechanism and required access. Administrative telemetry work, if needed, is separate from the non-admin trial.
10. Launch one suspended probe, inspect identity/Job/policy, resume, execute only fixed operations and permit bounded termination on failure.
11. Collect/restrict/seal logs, file-set/checksum/ACL evidence and chosen durable retention. No unrelated-system/security-log collection.
12. Approve teardown/profile deletion/synthetic file removal individually or as a precisely scoped lifecycle permission. No wildcard cleanup, original repo changes, commits or refactoring.

Current authorization covers **only this report**. All listed actions remain unapproved.

## 11. Smallest remaining prerequisite task

**Do not schedule an executable canary trial yet.**

The smallest next task is **controller/probe supply and static provenance/API-contract review only**, after the researcher identifies an approved artifact source/location:
- supply a reviewed native probe and controller with source, exact hashes, binary/source relationship, reproducible build recipe and offline trust/provenance evidence;
- supply the Windows SDK/reference definitions needed to verify STARTUPINFOEX, SECURITY_CAPABILITIES, child-process policy, Job/token/ACL/OWNER RIGHTS and NetworkIsolation interfaces;
- produce/review exact SDDL/manifest/protocol and a viable independently observable attempt-evidence method;
- do not compile, launch, provision, copy the PhD project, create profile/canaries or run a listener in that prerequisite task.

If no prebuilt native probe can be supplied, a separately approved **source/toolchain provisioning and build-review task** is required before an executable trial can be proposed. Legacy csc/MSBuild presence does not solve the native-probe prerequisite. No personal cache search or unapproved compiler installation is proposed.

Endpoint literals, profile-private storage policy and observation rights must be settled before changing status to READY FOR HUMAN REVIEW of an executable trial. This report itself is reviewable as a blocked design; it does not claim all protection details are implemented or ready.

## 12. Actual commands and completion evidence

Only local read-only shell/Git/metadata inspection and the report write occurred. Exact inspection commands follow. DLL export inspection read system binaries as inert bytes; no executable/API was invoked by it. Get-Command and VersionInfo queries did not run the compiler tools.

### Inspection 1

```powershell
Get-Location
git branch --show-current
git rev-parse HEAD
git status --untracked-files=all
git diff --name-status
git diff --cached --name-status
Get-Item docs/codex/refactor_audit/01_repository_baseline.md,docs/codex/refactor_audit/02_source_test_dependencies.md,docs/codex/refactor_audit/03_script_dependencies.md,docs/codex/refactor_audit/04_migration_plan.md,docs/codex/refactor_audit/05_validation_preflight.md,docs/codex/refactor_audit/06_disposable_isolation_feasibility.md | Select-Object Name,Length
Test-Path docs/codex/refactor_audit/07_canary_trial_design.md
Get-Content AGENTS.md,docs/codex/PROJECT_CONTEXT.md,docs/codex/SCIENTIFIC_RULES.md,docs/codex/CURRENT_STATE.md,docs/codex/WORKFLOW_PROTOCOL.md,docs/codex/REFACTORING_RULES.md
```

Exit 0. Observed results are summarized above; no program/profile/network operation was launched.

### Inspection 2

```powershell
$paths = @(rg --files src tests scripts -g '*.py'); $paths += @('docs/codex/refactor_audit/01_repository_baseline.md','docs/codex/refactor_audit/02_source_test_dependencies.md','docs/codex/refactor_audit/03_script_dependencies.md','docs/codex/refactor_audit/04_migration_plan.md','docs/codex/refactor_audit/05_validation_preflight.md','docs/codex/refactor_audit/06_disposable_isolation_feasibility.md'); $paths | ForEach-Object { $h = Get-FileHash -LiteralPath $_ -Algorithm SHA256; [PSCustomObject]@{path=$_.Replace('\','/');sha256=$h.Hash} } | ConvertTo-Json -Compress
```

Exit 0. Complete code/report metadata or report text retained; no data access.

### Inspection 3

```powershell
Get-Content -Raw docs/codex/refactor_audit/05_validation_preflight.md | ConvertTo-Json -Compress
```

Exit 0. Complete code/report metadata or report text retained; no data access.

### Inspection 4

```powershell
Get-Content -Raw docs/codex/refactor_audit/06_disposable_isolation_feasibility.md | ConvertTo-Json -Compress
```

Exit 0. Complete code/report metadata or report text retained; no data access.

### Inspection 5

```powershell
Get-Command cl.exe,clang.exe,clang-cl.exe,gcc.exe,link.exe,rc.exe,dumpbin.exe,signtool.exe,csc.exe,dotnet.exe,MSBuild.exe,cmake.exe,ninja.exe -ErrorAction SilentlyContinue | Select-Object Name,CommandType,Source | ConvertTo-Json -Compress
$kitKeys = @('HKLM:\SOFTWARE\Microsoft\Windows Kits\Installed Roots','HKLM:\SOFTWARE\WOW6432Node\Microsoft\Windows Kits\Installed Roots'); foreach ($kitKey in $kitKeys) { if (Test-Path -LiteralPath $kitKey) { Get-ItemProperty -LiteralPath $kitKey -Name KitsRoot10,KitsRoot81 -ErrorAction SilentlyContinue | Select-Object KitsRoot10,KitsRoot81 | ConvertTo-Json -Compress } else { 'missing_kit_registry_key=' + $kitKey } }
$vsKey = 'HKLM:\SOFTWARE\WOW6432Node\Microsoft\VisualStudio\SxS\VS7'; if (Test-Path -LiteralPath $vsKey) { Get-ItemProperty -LiteralPath $vsKey -Name '17.0','16.0','15.0' -ErrorAction SilentlyContinue | Select-Object '17.0','16.0','15.0' | ConvertTo-Json -Compress } else { 'visual_studio_sxs_key_absent' }
```

Exit 0. Observed results are summarized above; no program/profile/network operation was launched.

### Inspection 6

```powershell
$toolDirs = @('C:\Program Files\Microsoft Visual Studio','C:\Program Files (x86)\Microsoft Visual Studio','C:\Program Files (x86)\Windows Kits\10\Include','C:\Program Files (x86)\Windows Kits\10\Lib','C:\Program Files\dotnet\sdk','C:\Program Files\LLVM\bin'); $toolDirs | ForEach-Object { [PSCustomObject]@{Path=$_;Exists=(Test-Path -LiteralPath $_ -PathType Container)} } | ConvertTo-Json -Compress
$frameworkFiles = @('C:\Windows\Microsoft.NET\Framework64\v4.0.30319\csc.exe','C:\Windows\Microsoft.NET\Framework64\v4.0.30319\MSBuild.exe'); foreach ($frameworkFile in $frameworkFiles) { if (Test-Path -LiteralPath $frameworkFile -PathType Leaf) { $toolItem = Get-Item -LiteralPath $frameworkFile; [PSCustomObject]@{Path=$toolItem.FullName;FileVersion=$toolItem.VersionInfo.FileVersion;ProductVersion=$toolItem.VersionInfo.ProductVersion} | ConvertTo-Json -Compress } else { 'missing_framework_tool=' + $frameworkFile } }
```

Exit 0. Observed results are summarized above; no program/profile/network operation was launched.

### Inspection 7

```powershell
$requiredExports = @{ 'C:\Windows\System32\userenv.dll' = @('CreateAppContainerProfile','DeleteAppContainerProfile','DeriveAppContainerSidFromAppContainerName','GetAppContainerFolderPath'); 'C:\Windows\System32\kernel32.dll' = @('CreateProcessW','InitializeProcThreadAttributeList','UpdateProcThreadAttribute','DeleteProcThreadAttributeList','CreateJobObjectW','SetInformationJobObject','AssignProcessToJobObject','QueryInformationJobObject','ResumeThread','GetProcessMitigationPolicy','CreateFileW','GetFinalPathNameByHandleW'); 'C:\Windows\System32\advapi32.dll' = @('OpenProcessToken','GetTokenInformation','GetNamedSecurityInfoW','SetNamedSecurityInfoW','AccessCheck'); 'C:\Windows\System32\ws2_32.dll' = @('WSAStartup','socket','connect','sendto','getsockopt','WSAGetLastError') }; foreach ($dllPath in $requiredExports.Keys) { $bytes = [IO.File]::ReadAllBytes($dllPath); $pe = [BitConverter]::ToInt32($bytes,60); $sectionCount = [BitConverter]::ToUInt16($bytes,$pe+6); $optionalSize = [BitConverter]::ToUInt16($bytes,$pe+20); $optional = $pe+24; $magic = [BitConverter]::ToUInt16($bytes,$optional); $directory = if ($magic -eq 523) { $optional+112 } else { $optional+96 }; $sections = @(); for ($i=0; $i -lt $sectionCount; $i++) { $s=$optional+$optionalSize+40*$i; $sections += [PSCustomObject]@{Rva=[BitConverter]::ToUInt32($bytes,$s+12);Size=[Math]::Max([BitConverter]::ToUInt32($bytes,$s+8),[BitConverter]::ToUInt32($bytes,$s+16));Raw=[BitConverter]::ToUInt32($bytes,$s+20)} }; function Convert-CanaryRva([uint32]$rva) { foreach ($s in $sections) { if ($rva -ge $s.Rva -and $rva -lt ($s.Rva+$s.Size)) { return [int]($s.Raw+$rva-$s.Rva) } }; throw 'Unmapped PE RVA' }; $export=Convert-CanaryRva ([BitConverter]::ToUInt32($bytes,$directory)); $nameCount=[BitConverter]::ToUInt32($bytes,$export+24); $names=Convert-CanaryRva ([BitConverter]::ToUInt32($bytes,$export+32)); $found=@(); for ($i=0;$i -lt $nameCount;$i++) { $offset=Convert-CanaryRva ([BitConverter]::ToUInt32($bytes,$names+4*$i)); $end=$offset; while ($bytes[$end] -ne 0) { $end++ }; $name=[Text.Encoding]::ASCII.GetString($bytes,$offset,$end-$offset); if ($requiredExports[$dllPath] -contains $name) { $found += $name } }; [PSCustomObject]@{Path=$dllPath;FileVersion=(Get-Item -LiteralPath $dllPath).VersionInfo.FileVersion;Present=$found;Missing=@($requiredExports[$dllPath] | Where-Object { $found -notcontains $_ })} | ConvertTo-Json -Compress }
```

Exit 0. Observed results are summarized above; no program/profile/network operation was launched.

### Inspection 8

```powershell
$canaryPaths = @('D:\PhD\IsolationCanaries','D:\PhD\IsolationCanaries\psktmd-ac-20260924-01'); $canaryPaths | ForEach-Object { [PSCustomObject]@{Path=$_;Exists=(Test-Path -LiteralPath $_)} } | ConvertTo-Json -Compress
Get-Item -LiteralPath 'D:\','D:\PhD' | ForEach-Object { [PSCustomObject]@{Path=$_.FullName;ReparsePoint=[bool]($_.Attributes -band [IO.FileAttributes]::ReparsePoint)} } | ConvertTo-Json -Compress
```

Exit 0. Observed results are summarized above; no program/profile/network operation was launched.

### Result and changed-file list

Design coverage is COMPLETE. Trial is BLOCKED on the prerequisites in 2.1/11, not certified safe. Relevant exports were observed, but current-account launch, ACL enforcement, profile behavior, network denial and independent auditing remain UNVERIFIED.

Created only `docs/codex/refactor_audit/07_canary_trial_design.md`. No existing report/code/test/configuration/data file, ACL, profile, account, feature, firewall rule, directory or branch was changed. No compilation, executable/probe launch, connection/listener, copying, research-data access, V0-B or refactoring occurred. Stop for human review.

### Final continuity verification

After creating this report, these read-only commands were run (both exited 0):

```powershell
Get-Location
 git branch --show-current
 git rev-parse HEAD
 git status --untracked-files=all
 git diff --name-status
 git diff --cached --name-status
$paths = @(rg --files src tests scripts -g '*.py'); $paths += @(Get-Item -LiteralPath 'docs/codex/refactor_audit/01_repository_baseline.md','docs/codex/refactor_audit/02_source_test_dependencies.md','docs/codex/refactor_audit/03_script_dependencies.md','docs/codex/refactor_audit/04_migration_plan.md','docs/codex/refactor_audit/05_validation_preflight.md','docs/codex/refactor_audit/06_disposable_isolation_feasibility.md' | ForEach-Object { $_.FullName.Substring((Get-Location).Path.Length + 1) }); $paths | ForEach-Object { $h = Get-FileHash -LiteralPath $_ -Algorithm SHA256; [PSCustomObject]@{path=$_.Replace('\','/');sha256=$h.Hash} } | ConvertTo-Json -Compress
```

```powershell
$paths = @(rg --files src tests scripts -g '*.py'); $paths += @('docs/codex/refactor_audit/01_repository_baseline.md','docs/codex/refactor_audit/02_source_test_dependencies.md','docs/codex/refactor_audit/03_script_dependencies.md','docs/codex/refactor_audit/04_migration_plan.md','docs/codex/refactor_audit/05_validation_preflight.md','docs/codex/refactor_audit/06_disposable_isolation_feasibility.md'); $paths | ForEach-Object { $h=Get-FileHash -LiteralPath $_ -Algorithm SHA256; [PSCustomObject]@{path=$_.Replace('\','/');sha256=$h.Hash} } | ConvertTo-Json -Compress
```

The final path/hash comparison against the pre-write snapshot covered all 206 Python files and reports 01–06: **212 entries, zero changed hashes, zero added paths, zero missing paths**. Working directory, branch and HEAD remain `D:\PhD\Implement\psk-tmd-ml`, `main`, `9f2544bdeea65eb1907b227adf7eca12e53fe5f9`. Both tracked and staged name-status outputs were empty.

Full Git status:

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

nothing added to commit but untracked files present (use "git add" to track)
```

Final metadata read after this appendix (report hash retained in conversation evidence, avoiding a self-referential hash):

```powershell
git status --untracked-files=all
Get-FileHash -LiteralPath 'docs/codex/refactor_audit/07_canary_trial_design.md' -Algorithm SHA256
```



