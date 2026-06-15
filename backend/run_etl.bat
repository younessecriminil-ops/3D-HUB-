@echo off
SETLOCAL
echo Running 3D Hub ETL...
python --version >nul 2>&1
if %ERRORLEVEL% neq 0 (
  echo Python is not installed or not on PATH.
  pause
  exit /b 1
)
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python .\etl\etl.py
ENDLOCAL
