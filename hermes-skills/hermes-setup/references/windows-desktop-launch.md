# Windows Hermes Desktop Launch

Recipes for launching the Hermes Desktop (Electron) app on Windows and creating a desktop shortcut.

## Launching Electron Against the Dist Folder

**The working directory MUST be the desktop app folder.** Electron resolves the app path relative to CWD.

### Correct

```bash
cd "C:\Users\HP\AppData\Local\hermes\hermes-agent\apps\desktop"
electron.exe . [--local] [--user-data-dir=C:\path\to\fresh\profile]
```

The `.` tells Electron to use the current directory as the app.

### Wrong — causes "unable to find electron app"

```bash
# Do NOT do this:
electron.exe "C:\path\to\apps\desktop\dist"
```

Passing the dist path as an argument makes Electron look for resources in the wrong place.

## Clean Profile for Debugging

When the desktop crashes repeatedly, use a fresh `--user-data-dir` to avoid corrupted state:

```bash
electron . --user-data-dir="C:\Users\HP\AppData\Local\HermesDesktopFresh"
```

Delete before each attempt during debugging:

```powershell
if (Test-Path "C:\Users\HP\AppData\Local\HermesDesktopFresh") {
    Remove-Item -Recurse -Force "C:\Users\HP\AppData\Local\HermesDesktopFresh"
}
```

## Killing Zombie Electron Processes

Multiple failed launch attempts leave zombie electron.exe processes. Kill before retrying:

```powershell
Get-Process electron -ErrorAction SilentlyContinue | Stop-Process -Force
```

Verify:

```powershell
Get-Process electron -ErrorAction SilentlyContinue | Format-Table Id, ProcessName, Memory
# Should return nothing
```

## Desktop Shortcut (PowerShell)

```powershell
$ws = New-Object -ComObject WScript.Shell
$desktop = $ws.SpecialFolders('Desktop')
$lnk = $ws.CreateShortcut("$desktop\Hermes Desktop.lnk")
$lnk.TargetPath = "C:\Users\HP\AppData\Local\hermes\hermes-agent\apps\desktop\node_modules\electron\dist\electron.exe"
$lnk.WorkingDirectory = "C:\Users\HP\AppData\Local\hermes\hermes-agent\apps\desktop"
$lnk.Arguments = '--user-data-dir="C:\Users\HP\AppData\Local\HermesDesktopFresh" .'
$lnk.Save()
Write-Host "Shortcut created at:" $lnk.FullName
```

The shortcut's WorkingDirectory must be the desktop app folder, not the electron.exe directory.

## Batch File Launcher

A `.bat` file is more reliable than a shortcut for detachment on Windows. Template: `templates/windows-desktop-launcher.bat`.
