@echo off
setlocal
set "SDK=%~dp0..\renpy-8.6.2-sdk"
if defined RENPY_SDK set "SDK=%RENPY_SDK%"
if not exist "%SDK%\renpy.exe" (
    echo Ren'Py SDK missing. See README.md
    pause
    exit /b 1
)
start "" "%SDK%\renpy.exe" "%~dp0."
