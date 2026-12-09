@echo off
set "PATH=%LOCALAPPDATA%\Programs\DockerDesktop\resources\bin;C:\Program Files\Docker\Docker\resources\bin;%PATH%"
cd /d "%~dp0"
.venv\Scripts\python.exe desktop\main.py
if errorlevel 1 pause
