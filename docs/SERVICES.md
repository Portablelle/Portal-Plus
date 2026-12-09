# Services, ports and paths

Reference for what Portal+ starts on the console. Run **LAUNCH** after every
cold boot: services are not guaranteed to survive a restart or Rest Mode.

## Ports

| Port | Service | Started by |
| --- | --- | --- |
| 9021 | ELF loader; receives payloads | Jailbreak |
| 2121 | FTP | FTP option |
| 8088 | Botty+ manager health and API | Botty+ option |
| 5910 | Botty+ compression worker (loopback) | Botty+ option |
| 5001 | rTorrent | Botty+ or rTorrent option |
| 9999 | CheatRunner | CheatRunner option |
| 49322 / 49323 | Codex PS5 engine and its status/stop endpoint | Codex PS5 option |
| 9091 | Legacy Transmission RPC | Not started by new setups |

The portal talks to the console only through these local ports. The FTP address
is your PS5's own address, not the portal server's.

## Paths

| Path | Content |
| --- | --- |
| `/data/portal-plus/logs/session-*.log` | Setup session logs, redacted, up to 256 KiB each |
| `/data/homebrew/` | Games and homebrew scanned by ShadowMountPlus |
| `/data/botty/` | Botty+ manager, native app backups, compressor, rTorrent state and downloads |
| `/data/cheatrunner/config.ini` | CheatRunner settings |
| `/data/codex-ps5/` | Codex PS5 payloads, installer and backups |

Do not publish logs or the files under `/data/botty/` without reviewing them:
they can contain addresses and tokens.

## After a restart or Rest Mode

1. Open the portal and press **LAUNCH** again after a cold boot.
2. After waking from Rest Mode, check that the service you need answers on its
   port (for example FTP on 2121). If it does not, run **LAUNCH** again.
3. If setup shows **STOPPED**, restart the PS5 before retrying.

Disabling an option never removes its app or stops its running service.

## Troubleshooting

| Symptom | What to check |
| --- | --- |
| A service port does not answer | Confirm LAUNCH finished and the component shows **Ready**. **Sent — startup unconfirmed** means the payload was delivered, not that it started. |
| FTP client cannot connect | Use the console's own IP address and port 2121; the portal server address is not the console. |
| Port 9999 or 8088 answers but the app misbehaves | Another service may hold the port. Read the session log, then restart the PS5. |
| An app tile is missing | Registration does not confirm visibility. Allow time after first install, then run LAUNCH again. |
| Setup fails before filesystem access | No console log can be written. Restart the PS5 and retry. |
