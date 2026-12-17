@echo off
cd /d "%~dp0"
py -3.12 -m venv .venv
if errorlevel 1 goto error
.venv\Scripts\python.exe -m pip install -r requirements.txt
if errorlevel 1 goto error
.venv\Scripts\python.exe configuracion.py
if errorlevel 1 goto error
echo Instalacion lista.
pause
exit /b 0
:error
echo Error. Instala Python 3.12 y revisa los mensajes.
pause
exit /b 1
