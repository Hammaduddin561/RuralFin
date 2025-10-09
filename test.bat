@echo off
echo Starting RuralFin VoiceVerify Server...
start /B C:\Python313\python.exe app.py
timeout /t 5 /nobreak >nul
echo.
echo Running Tests...
C:\Python313\python.exe run_tests.py
