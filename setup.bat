@echo off
setlocal
cd /d "%~dp0"
echo === K2D Proxy: cai dat tren may moi ===
where python >nul 2>nul || (echo Chua co Python 3.10+ . Cai tu https://www.python.org/downloads/ roi chay lai. & pause & exit /b 1)
if not exist .venv\Scripts\python.exe (
  python -m venv .venv || (echo Tao moi truong that bai & pause & exit /b 1)
)
.venv\Scripts\python.exe -m pip install --upgrade pip -q
.venv\Scripts\python.exe -m pip install -r requirements.txt || (echo Cai thu vien that bai & pause & exit /b 1)
if not exist .env copy .env.example .env >nul
.venv\Scripts\python.exe fetch_servers.py
call "%~dp0build_exe.bat" || (echo Build that bai & pause & exit /b 1)
echo.
echo Xong. App nam o thu muc ..\K2DProxy\K2DProxy.exe
echo Nho cai va mo Docker Desktop truoc khi dung.
pause
