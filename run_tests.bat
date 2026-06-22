@echo off
REM Test Runner Script for Robot Framework (Windows)

echo ==========================================
echo BTaskee Automation Test Suite
echo ==========================================
echo.

REM Create results directory
if not exist "results" mkdir results
if not exist "screenshots" mkdir screenshots

echo Running all tests...
robot --outputdir results --screenshots on_failure tests/

if %ERRORLEVEL% equ 0 (
    echo.
    echo All tests passed!
    echo Results are in: results/log.html
) else (
    echo.
    echo Some tests failed. Check results/log.html for details
)

pause
