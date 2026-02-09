@echo off
REM GitHub Setup Script for Background Removal API (Windows)
REM Run this script after downloading the folder to your computer

echo.
echo ========================================
echo   GitHub Setup for Background Removal API
echo ========================================
echo.

REM Check if git is installed
git --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Git is not installed
    echo.
    echo Please install Git from: https://git-scm.com/download/win
    echo.
    pause
    exit /b 1
)

echo [OK] Git is installed
echo.

REM Get GitHub username
set /p GITHUB_USERNAME="Enter your GitHub username: "
if "%GITHUB_USERNAME%"=="" (
    echo ERROR: GitHub username is required
    pause
    exit /b 1
)

REM Get repository name
set /p REPO_NAME="Enter repository name (default: background-removal-api): "
if "%REPO_NAME%"=="" set REPO_NAME=background-removal-api

echo.
echo ========================================
echo Summary:
echo   GitHub Username: %GITHUB_USERNAME%
echo   Repository Name: %REPO_NAME%
echo   Repository URL: https://github.com/%GITHUB_USERNAME%/%REPO_NAME%
echo ========================================
echo.

set /p CONFIRM="Continue? (y/n): "
if /i not "%CONFIRM%"=="y" (
    echo Setup cancelled
    pause
    exit /b 0
)

echo.
echo [*] Initializing git repository...

REM Initialize git if not already done
if not exist .git (
    git init
    echo [OK] Git initialized
) else (
    echo [INFO] Git already initialized
)

echo.
echo [*] Adding files to git...
git add .
echo [OK] Files added

echo.
echo [*] Creating initial commit...
git commit -m "Initial commit: Background removal API with FastAPI and Rembg"
echo [OK] Initial commit created

echo.
echo [*] Setting main branch...
git branch -M main
echo [OK] Branch set to 'main'

echo.
echo [*] Adding GitHub remote...
set REPO_URL=https://github.com/%GITHUB_USERNAME%/%REPO_NAME%.git
git remote add origin %REPO_URL%
echo [OK] Remote added: %REPO_URL%

echo.
echo ========================================
echo   NEXT STEPS
echo ========================================
echo.
echo 1. Create the repository on GitHub:
echo    - Go to: https://github.com/new
echo    - Repository name: %REPO_NAME%
echo    - Make it Public
echo    - DON'T add README, .gitignore, or license
echo    - Click 'Create repository'
echo.
echo 2. After creating, press any key to continue...
pause >nul

echo.
echo [*] Pushing to GitHub...
git push -u origin main

if %errorlevel% equ 0 (
    echo.
    echo ========================================
    echo   SUCCESS!
    echo ========================================
    echo.
    echo Your code is now on GitHub!
    echo Repository: https://github.com/%GITHUB_USERNAME%/%REPO_NAME%
    echo.
    echo NEXT: Deploy to Railway
    echo 1. Go to https://railway.app
    echo 2. Sign in with GitHub
    echo 3. Click 'New Project'
    echo 4. Select your repository
    echo 5. Your API will be live in 2 minutes!
    echo.
) else (
    echo.
    echo ========================================
    echo   Push Failed
    echo ========================================
    echo.
    echo Common issues:
    echo 1. Repository doesn't exist on GitHub
    echo    - Create it at: https://github.com/new
    echo.
    echo 2. Authentication failed
    echo    - Use Personal Access Token instead of password
    echo    - Get token: https://github.com/settings/tokens
    echo.
    echo 3. Remote already exists
    echo    - Remove it: git remote remove origin
    echo    - Then run this script again
    echo.
    echo Try again manually: git push -u origin main
)

echo.
pause
