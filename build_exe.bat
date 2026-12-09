@echo off
cd /d "%~dp0"
.venv\Scripts\python.exe -m pip install -q pyinstaller
.venv\Scripts\python.exe -m PyInstaller --noconfirm --clean --noconsole --name K2DProxy ^
  --icon "%~dp0icon.ico" --version-file "%~dp0version_info.txt" --paths backend --paths . ^
  --collect-submodules app --collect-submodules desktop ^
  --collect-submodules uvicorn --collect-submodules apscheduler ^
  --add-data "%~dp0desktop\assets;desktop\assets" ^
  --workpath build --specpath build --distpath dist K2D_Proxy.py
if errorlevel 1 exit /b 1
rem Chep de len ban cu, giu nguyen data, .env va cac thu muc .ovpn
robocopy dist\K2DProxy ..\K2DProxy /E >nul
robocopy docker ..\K2DProxy\docker /E >nul
copy /y icon.ico ..\K2DProxy\ >nul
if not exist ..\K2DProxy\.env copy .env ..\K2DProxy\.env >nul
for %%d in (nordvpn_ovpn surfshark_ovpn pia_ovpn expressvpn_ovpn) do (
  if not exist ..\K2DProxy\%%d mkdir ..\K2DProxy\%%d
  if exist %%d robocopy %%d ..\K2DProxy\%%d /E /XO >nul
)
echo Xong: ..\K2DProxy\K2DProxy.exe
.venv\Scripts\python.exe pack_zip.py
if errorlevel 1 exit /b 1
