@echo off
rem Starts the archive tools menu. Double-click this file.
chcp 65001 >nul
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0modarchive.ps1" %*
if errorlevel 1 echo.
pause
