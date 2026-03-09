@echo off
echo ========================================
echo   Periodic Table Game - Ngrok Sharing
echo ========================================
echo.

echo Checking if ngrok is available...
where ngrok >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: ngrok not found!
    echo.
    echo Please download ngrok from: https://ngrok.com/download
    echo Extract it and add to PATH, or run from ngrok folder
    echo.
    pause
    exit /b 1
)

echo Starting game server...
start /B python app.py

echo Waiting for server to start...
timeout /t 3 /nobreak >nul

echo Starting ngrok tunnel...
echo.
ngrok http 5000

echo.
echo Game sharing stopped!
pause
