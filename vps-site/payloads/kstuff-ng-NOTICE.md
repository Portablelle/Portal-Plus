# Kstuff-NG 1.05

Used by Portal+ only on PS5 firmware 12.00 through 13.60, in place of `kstuff.elf`.
Firmware 11.60 and below keep Kstuff Lite 1.11 (and the optional separate PPR payload up to 11.40).
Kstuff-NG installs the A53 PPR patch itself, under the name "FPKG patch", so
`a53_ppr_install.elf` is not sent on these firmwares.

Upstream: https://github.com/EchoStretch/kstuff-ng (release v1.05, `kstuff.elf`).
Credits shown by the payload: EchoStretch, Drakmor, ArkSama and Fuuko, building on
sleirsgoevy's original Kstuff work (https://github.com/sleirsgoevy/ps4jb-payloads/tree/bd-jb).
Releases 1.04 and 1.05 also credit Pharaoh2k (faster startup, a kernel panic fix, lower
background CPU use, Rest Mode stability and hardened FPKG/ShellUI patching).
License: GPL-3.0 ([license](kstuff-ng-LICENSE.txt)).

Provenance: unmodified upstream release asset; its SHA-256 (`9eaf97eb...bdcf`) matches the
digest published by GitHub and the release's `kstuff.elf.sha256`, and is recorded in
`payloads/versions.json`.
Source: [kstuff-ng-source.tar.gz](kstuff-ng-source.tar.gz) is upstream commit `544e136`
("Bump version to 1.05"), the commit the v1.05 tag points at. The binary was not rebuilt
here, so exact source-to-binary correspondence is not verified.

The archive also bundles the third-party libraries the payload statically links, with their
licenses, under `module/` so the Makefile builds offline: BearSSL (MIT, revision
`7bea48e5e850ab4cafbe68d3765cdaba13a86d6f`) and Intel isa-l_crypto (BSD-3-Clause, revision
`e9560ce0820aad17961adba4b2d76a747f803ef6`). These are the submodule revisions pinned at
the v1.05 tag (unchanged since v1.04).

Not tested on a console by Portal+ at the time of integration.
