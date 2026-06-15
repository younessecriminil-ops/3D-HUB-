@echo off
SETLOCAL
echo Starting 3D Hub backend...
python --version >nul 2>&1
if %ERRORLEVEL% neq 0 (
  echo Python is not installed or not on PATH.
  echo Install Python 3.11+ and try again.
  pause
  exit /b 1
)
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
ENDLOCAL
