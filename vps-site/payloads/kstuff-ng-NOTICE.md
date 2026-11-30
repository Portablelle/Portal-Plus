# Kstuff-NG 1.00 Beta

Used by Portal+ only on PS5 firmware 12.00 through 13.60, in place of `kstuff.elf`.
Firmware 11.60 and below keep Kstuff Lite 1.11 (and the optional separate PPR payload up to 11.40).
Kstuff-NG installs the A53 PPR patch itself, under the name "FPKG patch", so
`a53_ppr_install.elf` is not sent on these firmwares.

Upstream: https://github.com/EchoStretch/kstuff-ng (release v1.00, `kstuff.elf`).
Credits shown by the payload: EchoStretch, Drakmor, ArkSama and Fuuko, building on
sleirsgoevy's original Kstuff work (https://github.com/sleirsgoevy/ps4jb-payloads/tree/bd-jb).
License: GPL-3.0 ([license](kstuff-ng-LICENSE.txt)).

Provenance: unmodified upstream release asset; its SHA-256 (`bcd63744...195c`) matches the
digest published by GitHub and is recorded in `payloads/versions.json`.
Source: [kstuff-ng-source.tar.gz](kstuff-ng-source.tar.gz) is upstream commit `153dfdb`, the
last commit made before the release asset was uploaded. The release tag itself points at the
repository's first commit, and the binary was not rebuilt here, so exact source-to-binary
correspondence is not verified. BearSSL and isa-l_crypto are third-party libraries fetched by
upstream's build and are not bundled. Later upstream commits (performance work, ShellUI patch
reporting) are not part of this release.

Not tested on a console by Portal+ at the time of integration.
