@echo off
echo ========================================
echo   INVENTORY TRACKER - SETUP
echo ========================================
echo.

echo [1/3] Installing Python packages...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo Error: Failed to install packages
    pause
    exit /b 1
)
echo Done!
echo.

echo [2/3] Creating directories...
if not exist "data" mkdir data
if not exist "logs" mkdir logs
echo Done!
echo.

echo [3/3] Creating Excel template...
python create_template.py
if %errorlevel% neq 0 (
    echo Error: Failed to create template
    pause
    exit /b 1
)
echo Done!
echo.

echo ========================================
echo   SETUP COMPLETED SUCCESSFULLY!
echo ========================================
echo.
echo Next steps:
echo   1. Open data\inventory_template.xlsx
echo   2. Run: cd src ^&^& python main.py --file ..\data\inventory_template.xlsx
echo.
pause
