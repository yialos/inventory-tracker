@echo off
echo ========================================
echo   INVENTORY TRACKER - STARTING
echo ========================================
echo.

if not exist "data\inventory_template.xlsx" (
    echo Error: Template file not found!
    echo Please run setup.bat first
    pause
    exit /b 1
)

cd src
python main.py --file ..\data\inventory_template.xlsx

pause
