@echo off
echo ========================================
echo   Deploy Periodic Table Game to Vercel
echo ========================================
echo.

echo This will help you deploy your game to Vercel for free!
echo.
echo Steps:
echo 1. Make sure you have a GitHub account
echo 2. Create a new repository on GitHub
echo 3. Run this script to upload your code
echo 4. Go to vercel.com and deploy
echo.

pause

echo Checking if git is available...
where git >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Git not found!
    echo Please install Git from: https://git-scm.com/download/win
    pause
    exit /b 1
)

echo.
echo Initializing Git repository...
git init
git add .
git commit -m "Add periodic table game with element combination mode"

echo.
echo Please enter your GitHub username:
set /p username=Username: 

echo.
echo Please enter your GitHub repository name (suggested: webgame):
set /p reponame=Repository name: 

echo.
echo Adding remote repository...
git remote add origin https://github.com/%username%/%reponame%.git
git branch -M main

echo.
echo Pushing to GitHub...
git push -u origin main

echo.
echo ========================================
echo   Next Steps:
echo ========================================
echo.
echo 1. Go to https://vercel.com
echo 2. Sign up/login with your GitHub account
echo 3. Click "New Project"
echo 4. Import the repository: %reponame%
echo 5. Click "Deploy"
echo 6. Your game will be live at:
echo    https://%reponame%-%username%.vercel.app
echo.
echo Share this link with friends to play your game!
echo.

pause
