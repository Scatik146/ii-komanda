@echo off
rem tools\slovar-proverit.bat -- checks the dictionary folder and waits for a key.
rem Run from the repository root or by double click: goes to the repository root itself.
rem ASCII only on purpose: cmd.exe reads .bat files in the OEM code page; all Russian text comes from Python.
setlocal
cd /d "%~dp0.."
set PYTHONUTF8=1
python ii-py\slovar\slovar.py proverit slovar
set KOD=%errorlevel%
echo.
echo exit code %KOD%
pause
exit /b %KOD%
