# CheatRunner integration

Portal carries the unmodified official **CheatRunner 0.18.1** ELF, upstream
revision `2c1076e67afd569900db1b2fc16b2f95ea45c637`
(<https://github.com/notmaj0r/CheatRunner>). Copyright remains with
CheatRunner's authors; GPL-3.0. The corresponding source is the upstream
revision, archived byte-for-byte in `cheatrunner-source.tar.gz` beside this
notice. The earlier local worker-stack patch is no longer needed: upstream 0.18
removed the online source-search worker it fixed.

To repackage the pinned release:

    python3 scripts/package-cheatrunner.py --elf /path/official-CheatRunner.elf --source /path/clean-upstream-checkout
    python3 scripts/portal-manifest.py

The packager verifies the ELF hash, its embedded home-screen package and a
clean checkout of the pinned revision. The installer verifies all package hashes.

Portal stores verified ELF versions under /data/botty/cheatrunner/releases/.
CheatRunner owns /data/cheatrunner; cheats, patches and profiles are preserved.
Before a new start, Portal backs up any changed config and sets only http_port=9999,
tile_autoinstall_enabled=1 and hotkey_enabled=0. Existing running instances are
reused without restarts or config changes. Different versions require a future
console session; their running process is preserved. A process with no responding
HTTP service is never blindly reinjected.

Upgrading from 0.17.x: upstream asks you to delete everything in
/data/cheatrunner except the `cheats` and `patches` folders, delete the old
CheatRunner tile from the PS5 and clear the browser cache before using the new
version. Portal never deletes these files for you.

The payload installs CHTR09999 into Media / Media Players. Portal polls
for its appmeta directory and reports registration separately from HTTP health.
Registration is not proof of successful launch. The tile opens the local dashboard;
the payload must first be started through LAUNCH after each console reboot.
No CheatRunner page is added to Botty+. No legacy Kstuff toggles or ShellUI hotkey
hooks are enabled by the integration.

Startup is deferred during Botty extraction, transfer or compression, or if its
work state cannot be established. CheatRunner failures are reported without
turning a successful Botty session into a restart instruction.

Acceptance on 13.00 + Relapse must confirm HTTP health and the Media tile.
Applying a cheat to a running game remains a separate test. Do not send test
payloads during active compression.
