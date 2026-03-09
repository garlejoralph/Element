@echo off
echo ========================================
echo   Periodic Table Game - Quick Sharing
echo ========================================
echo.

echo Finding your IP address...
for /f "tokens=2 delims=:" %%a in ('ipconfig ^| findstr /i "IPv4"') do set IP=%%a
set IP=%IP: =%

echo Your IP address: %IP%
echo.

echo Starting the game server...
echo Game will be available at: http://%IP%:5000
echo.
echo Share this link with friends on the same WiFi network!
echo Press Ctrl+C to stop the server
echo.

cd /d "%~dp0"
python app.py

pause
