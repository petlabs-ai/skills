@echo off
rem Proves a scheduled task can EXECUTE its payload and WRITE from its own
rem context -- the two things that fail silently and look successful from the
rem console. Run this as the task action before trusting any real job.
rem
rem Usage:  verify_task.cmd "C:\path\proof.txt" [python-dir-glob]
rem Then:   schtasks /Run /TN "<probe-job>"  and confirm proof.txt exists
rem         with Last Result: 0 in schtasks /Query /FO LIST /V
setlocal
set "OUT=%~1"
if "%OUT%"=="" set "OUT=%TEMP%\task_probe.txt"
set "GLOB=%~2"
if "%GLOB%"=="" set "GLOB=%LOCALAPPDATA%\hermes\tools\python-3.14*"

echo === probe %DATE% %TIME% === > "%OUT%" 2>&1
echo whoami=%USERNAME% cwd=%CD% >> "%OUT%"
echo localappdata=%LOCALAPPDATA% >> "%OUT%"

set "PY="
for /d %%d in ("%GLOB%") do set "PY=%%d\python.exe"
if not defined PY (
  echo no interpreter matched %GLOB% >> "%OUT%"
  exit /b 2
)

rem Execution test: can the task token even run this binary?
"%PY%" -c "import sys;print('exec ok',sys.version.split()[0])" >> "%OUT%" 2>&1
echo exec_exit=%ERRORLEVEL% >> "%OUT%"

rem Write test: can the payload write where the job needs to write?
"%PY%" -c "import sys;open(sys.argv[1],'a').write('write ok\n');print('write ok')" "%OUT%.data" >> "%OUT%" 2>&1
echo write_exit=%ERRORLEVEL% >> "%OUT%"

exit /b 0
