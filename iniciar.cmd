@echo off
cd /d "%~dp0"
if not exist .venv\Scripts\python.exe (
 echo Ejecuta instalar.cmd primero.
 pause
 exit /b 1
)
echo Abre http://127.0.0.1:8765 en tu navegador.
.venv\Scripts\python.exe -m uvicorn servidor:app --host 127.0.0.1 --port 8765
pause
