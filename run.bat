@echo off
echo You are running the script from %~dp0

echo Looking for existing virtual environment inside %~dp0...

set VENV_DIR=venv
if "%OS%"=="Windows_NT" (
  if not exist %VENV_DIR% (
    echo Creating virtual environment inside %~dp0...
    python -m venv %~dp0
  )

  echo Activating virtual environment...
  call %~dp0\Scripts\activate.bat
)

echo Installing dependencies...
pip install -r requirements.txt
echo Dependencies Installed !

echo Starting Script...
python invoicing.py
echo Script Stopped !

pause
