@echo off
setlocal
cd /d "%~dp0"

set "PYTHON_EXE=C:\Users\yaoshibin\AppData\Local\Programs\Python\Python313\python.exe"
set "APP_URL=http://localhost:8501"

if not exist "%PYTHON_EXE%" (
  echo Python not found:
  echo %PYTHON_EXE%
  pause
  exit /b 1
)

echo Checking Streamlit...
"%PYTHON_EXE%" -c "import streamlit" >nul 2>nul
if errorlevel 1 (
  echo Streamlit is not installed in this Python environment.
  echo Installing required packages from requirements.txt...
  "%PYTHON_EXE%" -m pip install -r requirements.txt
  if errorlevel 1 (
    echo.
    echo Failed to install required packages.
    pause
    exit /b 1
  )
)

echo Starting Streamlit app...
start "" "%APP_URL%"
"%PYTHON_EXE%" -m streamlit run app.py --server.headless false --browser.serverAddress localhost --server.port 8501

echo.
echo The app has stopped or failed to start.
pause
