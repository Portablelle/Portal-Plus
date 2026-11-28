# ShadowMountPlus 1.7beta12-botty.1

Modified upstream [1.7beta12](https://github.com/drakmor/ShadowMountPlus/releases/tag/1.7beta12),
a prerelease pinned to `cef1579a496240f14d0aad28397b02f283a25b7a`.
Portal+ delivers this payload; its version is independent of Botty+ and Portal+.

## Upstream improvements

Beta12 introduces configuration format v2 with separate `config.ini` and
`profiles.ini`, automatic migration and runtime reloads. It improves mount and
launch recovery (safer sandbox-layer cleanup, M.2 storage), makes library scans
tolerate inaccessible folders and source changes, and improves metadata and
filename handling for PS4 trophies, `sce_sys` files and dynamic libraries. It
also adds browser back navigation, an option to disable startup library
notifications and support for long image mount paths. The Botty patches were
rebased onto it; `tests/run.sh` now runs upstream's own configuration regressions.
The configuration migration is automatic and may not be readable by beta11.

Beta11 unifies PC/local/SMB PKG queues, supports batches of up to 32 PC files
with game/update/DLC ordering, retains unfinished packages after failures or
cancellation, and adds remaining-time estimates. It improves PS4 DLC and PS5
media-package detection, fixes premature DLC failures (0x80E90004), and improves
read-only destinations. Its patched json-c 0.19 fixes release-time memory leaks
on repeated scans; the complete dependency source is vendored and hash-pinned.
These additions remain in ShadowMount's web interface/API.

Beta9 adds SMB shares and improves network transfers. Beta10 adds safe USB
ejection, scans and operations on other games during gameplay, SMB guest/auth
selection and read-only connections. It no longer forcibly closes FPKG games
when entering Rest Mode. Botty's guarded source operations retain the admission
policy described below; upstream web operations retain active-game protection.

The upgrade from beta7 includes the TV/gamepad web interface, local and streamed
PKG installation, installed patch/DLC information and individual removal,
backport installation/replacement/deletion, PS4 image/folder installation, and
support for `param.sfo`, `eboot2.bin` and additional homebrew IDs. The API now
allows LAN access by default on new configurations; existing configuration files
are retained. These controls live in ShadowMount's web interface/API; this
upgrade does not add equivalent screens to Botty's native UI.

Intermediate releases also improve sandbox ownership and USB recovery, restore
the HTTP listener after rest mode/socket loss, filter fakelib overlays, expose
system fonts read-only, add per-title fakelib modes, and recover lost ShellCore
hooks. Upstream now retains hook/cave pages with Kstuff's remote `mlock` and has
removed the legacy pause/toggle protocol. The old Botty TitleDir recovery,
page-pinning and Kstuff guard patch files are superseded and removed. The
consolidated `shellcore-hooks.patch` from main remains: it retains bounded read
retries, checks the saved installed bridge and every resolved target before
repair, and deduplicates 16 KiB page locks. Built and tested against Kstuff Lite v1.11 (the A53 Kstuff 1.15-dr-test3 pairing is untested).
Do not use the legacy sysentvec pointer-poisoning helpers with Kstuff Lite.

## Retained Botty integration

`patches/fakelib-readonly-cache.patch` retains main's filtered-cache fallback
when source cleanup is denied on read-only media. It excludes root
`libkernel.sprx` before signature traversal and copying, and refuses an
unfiltered overlay when the required cache is unavailable.

`patches/botty-background-storage.patch` preserves the
`botty_background_storage_v1` capability used by Botty's asynchronous move/delete
client. Only an idle console or a positively identified, sandbox-ready Botty+
(`PPSA99071`) session may mutate game sources. Transitions, another active title,
Botty's own source, image-backed Botty sessions, overlapping/shared sources and
remaining mounts block the operation. The worker holds both mutation gates;
launches, including unmanaged titles, are refused while it owns the gate.

The client supplies `expected_source`, follows the returned job identity and
does not replay a destructive POST after losing its result. Mismatched paths
return ESTALE even for missing-source deletions, before reconciliation can run. Moves rebase nested
image paths, manual-source records and cache entries. Cross-volume copies flush
files and compare sizes/tree totals before removing the source, with a 512 MiB
free-space reserve. This is not a full content hash check. Interrupted operations
can require reconciliation; preserve Botty's uncertain journal and retained files.

The current release shares its worker with backport operations. Those retain upstream admission
and metadata handling; Botty game-source records must not be changed by backport
deletion. Copy jobs retain the existing idle-only restriction. Compression
activation/verification still uses its existing API and waiting workflow.
Original downloads, archives and saves are not changed by preparing this upgrade.

## Build and package

All compilations run on the dedicated Linux server, in an isolated build tree.
The source archives, SDK stub and upstream asset metadata are pinned in
`provenance.json`; the SDK/runtime distributions are hash-pinned in `Dockerfile`.

```sh
# On the dedicated server, from this directory (fresh build/):
python3 prepare.py
docker build --platform linux/amd64 -t portal-shadowmount-build:0.43 .
docker run --rm --platform linux/amd64 -v "$PWD:/work" portal-shadowmount-build:0.43
```

`build.sh` first builds the patched json-c for PS5 and runs upstream's host
release-ownership regression under ASan/UBSan with leak detection.
`tests/run.sh` compiles the production ShellCore hooks and assembly with isolated
process-memory doubles. It checks lost-hook recovery, foreign/changed code,
transient reads, armed requests, partial writes, rollback/detach failures,
concurrent registration and hook-page retention failures. Filtered-cache tests
cover read-only cleanup and copy failures. The local-copy harness rejects SMB
paths; it does not establish SMB server interoperability. It also checks storage
policy, nested-image rebasing, cross-volume source preservation and concurrent
configuration reloads. The config harness is adapted from upstream's stale test
to remove assertions for the deleted Kstuff pause functions.

After retrieving the ELF, run `python3 scripts/package-shadowmount.py` from the
repository root, then regenerate `scripts/portal-manifest.py` and run its
`--check`. Packages include the full source archive, patches, tests, build recipe,
GPL-3.0 license and SDK stub notice.

Host tests and a cross-build do not establish console acceptance. Activate only
in a fresh idle session, retain the previous portal/payload for rollback, and
check Botty startup, library moves and compression transitions on disposable
fixtures. Preparing this change does not replace a running console payload.
