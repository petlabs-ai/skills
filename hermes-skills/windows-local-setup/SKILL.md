---
name: windows-local-setup
description: "Use for fetching files or installing toolchains on Windows."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [windows]
metadata:
  hermes:
    tags: [windows, downloads, toolchain, curl, schannel, network, go, npm]
    category: software-development
    related_skills: [github, blocked-page-recovery]
---

# Windows local setup

For installing toolchains, fetching large files, and building/running a project
 on this Windows host (git-bash / MSYS shell, `C:\Users\<user>`).

## When to Use

- A download fails, times out, or stalls — especially many unrelated hosts at
  once, or one host repeatedly.
- A toolchain (Go, Node, Rust, …) must be installed or bootstrapped.
- A cloned project has to be built and run locally and the README's deploy path
  assumes tools that are not present.
- You are about to hand the user a command to run themselves.

## Rule 0 — diagnose the network before believing it is blocked

`curl` failing with error 35 or 000 across many unrelated hosts at once is NOT a
firewall. On this host Windows schannel aborts the TLS handshake when it cannot
reach the certificate revocation server:

```
curl: (35) schannel: next InitializeSecurityContext failed:
CRYPT_E_REVOCATION_OFFLINE (0x80092013)
```

Confirm with `curl -v https://<host>` and look for that line. Fix per call:

```bash
curl --ssl-no-revoke ...        # already in ~/.curlrc
```

Node/npm and Go use their own TLS stacks and are unaffected — **npm working
while curl fails is the signature.** Do not conclude a host is firewalled, and
do not reach for archives or proxies, until this is ruled out.

`Test-NetConnection <host> -Port 443` succeeding while HTTPS fails means TLS,
not routing. `curl -4` / `curl -6` splits the two when DNS returns AAAA first.

## Large downloads: chunk them

Single streams reset at ~25 KB/s. Worse, the CDNs here honour a Range START
but **ignore the END** — `-r <start>,<end>` streams from `<start>` to EOF, so
the chunk overshoots and the assembled archive is corrupt.

Working pattern — request `-r <start>-` and cut with `head -c`:

```bash
curl -q -4 -sS --ssl-no-revoke -L --speed-limit 20000 --speed-time 25 \
  -r "$start-" "$URL" | head -c "$want" > "part$i"
```

- `-q` must come first: it bypasses `~/.curlrc`, whose `--retry` re-appends a
  partial body on retry and silently inflates the part.
- Run parts in parallel, then **concatenate in numeric order, never with a
  `part*` glob** — bash sorts `part10` before `part2` and scrambles the file.
- Verify total size AND `unzip -t` (or the format's own test) before extracting.

`scripts/chunked-get.sh URL OUTPUT [N]` does all of the above.

## Toolchain installs on this host

- Prefer a portable archive (Go `.zip`, not `.msi`) extracted under
  `%USERPROFILE%\.local\opt\` — no UAC prompt, no installer, trivial to remove.
- Persist PATH with PowerShell, not `setx` (which truncates long values):
  `[Environment]::SetEnvironmentVariable('Path', $p.TrimEnd(';')+';C:\path','User')`
- Go needs Windows-form paths: `GOPATH=C:/Users/<user>/go`, never the MSYS
  `/c/Users/...` form — that fails with `GOPATH entry is relative`.
- Go module zips come from proxy.golang.org, but the **toolchain** zip 302s to
  an unreachable bucket; fetch it from a mirror. See
  `references/mirrors-and-proxies.md` before downloading anything big.

## Running the result

State the listener address explicitly. A service bound to `0.0.0.0` is
LAN-reachable — say so and offer a loopback bind.

### Launch long-lived services detached

A server started as an agent background process is killed when the session ends
— the launcher receives `signal=terminated` and the port goes dead hours later.
Launch it detached from the shell instead, and verify from a *fresh* shell:

```powershell
Start-Process -FilePath '<svc>.exe' -WorkingDirectory '<repo>' -WindowStyle Hidden `
  -RedirectStandardOutput '<repo>\logs\out.log' `
  -RedirectStandardError  '<repo>\logs\err.log' -PassThru
```

- Load the project `.env` into the PowerShell session first (`Set-Item Env:<k>`)
  so the child inherits it.
- Redirecting both streams can make the PowerShell call hang on the handle even
  though the process started fine — check the port separately rather than
  assuming failure.
- Detached survives session cleanup, **not** a reboot. Offer a Scheduled Task or
  watchdog when the service must always be up.

### Changing the default browser is blocked by design

`HKCU\Software\Microsoft\Windows\Shell\Associations\UrlAssociations\<scheme>\UserChoice`
is kernel-protected. Writing `ProgId` fails with "Attempted to perform an
unauthorized operation" **even when running elevated and the DACL grants
FullControl** — the ACL you read is not the whole story. The `SetAppAsDefault`
COM class is frequently unregistered too.

Don't burn turns on registry or COM workarounds. Deep-link the user to
`ms-settings:defaultapps` (`Start-Process 'ms-settings:defaultapps'`) and let
them click. Check whether you actually need it: tools that refuse pre-release
browser channels usually accept a stable one, but attaching over CDP to the
real default browser sidesteps the check entirely.

## Offline PC-to-PC file transfer

- Separate transferring files from installing a runtime. An ordinary USB-C cable between two PCs does not turn either PC into a drive. If considering a USB4/Thunderbolt peer link, check present PnP controllers and network adapters on both machines; even a supported peer link is networking, not mounted storage. Prefer a USB flash drive or external SSD when the other PC has no internet.
- Confirm the destination drive and free space before copying, and verify the destination copy with a hash. Keep chat or profile archives on a drive you control; do not expose them through a public share. A local Wi-Fi transfer can still work without WAN access if the peers can reach each other.
- For two Windows PCs under the same signed-in Microsoft account, prefer built-in Nearby sharing → My devices only (`ms-settings:crossdevice`) over opening SMB or an unauthenticated listener. Leave Bluetooth on; Wi-Fi speed requires the same private Wi-Fi, otherwise it may use Bluetooth. Do not flip a Public profile to Private merely to send a file. Match the receiver's exact Nearby sharing display name, not an assumed hostname. Select only the intended file in Explorer, use Share, then verify the receiver clicked Save and got the file before reporting delivery.

## Talking to this user

The user works in **PowerShell**, not bash. Any command handed to them must be
PowerShell-native; bash-isms (`cut`, tilde expansion, pipes into POSIX text
filters) do not exist there and they will hit "command not found". Verified form for reading one env value:

```powershell
Get-Content "$env:USERPROFILE\Projects\<project>\.env" |
  Where-Object { $_ -like "KEY=*" } |
  ForEach-Object { $_ -replace "^KEY=","" }
```

Verify a command against a throwaway file before handing it over.
