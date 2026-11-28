# Modified ShadowMountPlus

Version: 1.7beta12-botty.1

Upstream: https://github.com/drakmor/ShadowMountPlus, revision `cef1579a496240f14d0aad28397b02f283a25b7a`.

Botty modification: guarded background storage operations while Botty+ is active, expected-source validation, verified cross-volume copies and moved-image path rebasing; saved-bridge/target validation, bounded hook checks and deduplicated page locks; filtered fakelib caches for read-only sources. Upstream beta11 adds unified PKG queues, DLC/media fixes and a patched json-c 0.19 (vendored source and license included); beta12 adds configuration format v2 (config.ini and profiles.ini with automatic migration), safer mount/launch recovery, more resilient scans and long image mount paths. Upstream provides broader hook recovery and removes legacy Kstuff control. Built and tested against Kstuff Lite v1.11; the pairing with the A53 Kstuff 1.15-dr-test3 used on firmware 12.00-13.60 is untested. This is not the unmodified upstream release.

GPL-3.0 license: [license](shadowmountplus-LICENSE.txt). Complete pinned source, patch, build recipe, tests and SDK stub license: [corresponding source](shadowmountplus-source.tar.gz).
