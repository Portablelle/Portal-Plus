# Third-party inventory

Portal+ retains component licenses and corresponding source with every public
package. The Relapse revision is recorded by the submodule and portal manifest;
credits and its license are in vps-site/README.md and vps-site/LICENSE.

- ShadowMountPlus: homebrew/shadowmountplus/README.md and source/license/notice
  beside vps-site/payloads/shadowmountplus.elf.
- CheatRunner: homebrew/cheatrunner/README.md and vps-site/apps/cheatrunner.
- Upstream loaders, Kstuff, FTP and PPR: payloads/versions.json (table below) and the public
  payload notices. Preserve provenance and licenses when repackaging.
- Botty+, its compression worker and rTorrent: versioned runtime, notices,
  licenses and corresponding source in vps-site/apps. Their maintained source
  lives in https://github.com/Portablelle/Botty-Plus.
- Legacy Transmission: vps-site/apps/transmission/NOTICE.txt and license files.

Bundled source archives are required redistribution artifacts; they are not
separate maintained copies of the Botty+ source tree.

## Payload provenance

<!-- payload-provenance:begin -->
| File | Version | Upstream release | Published | SHA-256 | Source |
| --- | --- | --- | --- | --- | --- |
| `kstuff.elf` | v1.11 | [EchoStretch/kstuff-lite](https://github.com/EchoStretch/kstuff-lite) v1.11 | 2026-09-20 | `ab9a6cb4d3b1` | - |
| `kstuff-ng.elf` | v1.04 | [EchoStretch/kstuff-ng](https://github.com/EchoStretch/kstuff-ng) v1.04 | 2026-12-04 | `e026e08c000f` | vps-site/payloads/kstuff-ng-source.tar.gz |
| `shadowmountplus.elf` | 1.7beta12-botty.1 | [drakmor/ShadowMountPlus](https://github.com/drakmor/ShadowMountPlus) 1.7beta12 | 2026-11-08 | `6cf053a17cea` | vps-site/payloads/shadowmountplus-source.tar.gz |
| `etaHEN-2.5B.bin` | 2.5B | [etaHEN/etaHEN](https://github.com/etaHEN/etaHEN) 2.5B | 2025-12-25 | `4845cac45095` | - |
| `ProsperoMgr.elf` | v1.2.1 | [notmaj0r/ProsperoMgr](https://github.com/notmaj0r/ProsperoMgr) v1.2.1 | 2026-11-15 | `f9240e53ac5f` | - |
| `elfldr-ps5-1360.elf` | v0.28 | [ps5-payload-dev/elfldr](https://github.com/ps5-payload-dev/elfldr) v0.28 | 2026-11-19 | `66968bae6159` | - |
| `ftpsrv-ps5.elf` | v0.22 | [ps5-payload-dev/ftpsrv](https://github.com/ps5-payload-dev/ftpsrv) v0.22 | 2026-11-08 | `41148c2c1cad` | - |
<!-- payload-provenance:end -->
