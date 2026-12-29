@echo off
setlocal

set "HERMES_DIR=C:\Users\HP\AppData\Local\hermes\hermes-agent"
set "ELECTRON_EXE=%HERMES_DIR%\apps\desktop\node_modules\electron\dist\electron.exe"
set "USER_DATA=C:\Users\HP\AppData\Local\HermesDesktopFresh"

rem Clean previous crash data
if exist "%USER_DATA%" rmdir /s /q "%USER_DATA%" 2>nul

rem Launch from the desktop directory (required — Electron resolves app relative to CWD)
cd /d "%HERMES_DIR%\apps\desktop"
start "Hermes Desktop" "%ELECTRON_EXE%" --user-data-dir="%USER_DATA%" .
exit
