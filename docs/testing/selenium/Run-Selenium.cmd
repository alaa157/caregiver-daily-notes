@echo off
setlocal
cd /d "%~dp0"
where py >nul 2>nul
if errorlevel 1 goto use_python
py -3 run.py %*
goto finished
:use_python
python run.py %*
:finished
set "qa_exit=%ERRORLEVEL%"
echo.
if "%qa_exit%"=="0" (echo Selenium run completed.) else (echo Selenium run exited with code %qa_exit%.)
if "%~1"=="" pause
exit /b %qa_exit%
