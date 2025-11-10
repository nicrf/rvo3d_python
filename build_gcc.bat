@echo off
REM Build script for RVO3D Python bindings using TDM-GCC-64
REM Created by: nicrf with assistance from Claude AI
REM Date: 2024-11-09

echo ================================================
echo RVO3D Python Bindings - Build Script (GCC)
echo ================================================
echo.

REM ====================================
REM Configuration
REM ====================================

REM Python configuration
set MODULE_NAME=rvo3d

REM GCC compiler path
set GCC_PATH=C:\TDM-GCC-64\bin
set PATH=%GCC_PATH%;%PATH%

REM Check if GCC exists
where g++ >nul 2>&1
if errorlevel 1 (
    echo ERROR: g++ not found in PATH
    echo Please install TDM-GCC-64 or add it to PATH
    pause
    exit /b 1
)

echo Found GCC compiler:
g++ --version | findstr "g++"

REM Check for Python 3.7
echo.
echo Checking for Python 3.7...
py -3.7 --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python 3.7 not found
    echo Please install Python 3.7
    pause
    exit /b 1
)

echo Found Python 3.7
py -3.7 --version

REM Get Python include and libs paths
echo.
echo Detecting Python paths...
for /f "delims=" %%i in ('py -3.7 -c "import sys; print(sys.base_prefix)"') do set PYTHON_PREFIX=%%i
for /f "delims=" %%i in ('py -3.7 -c "import sys, os; print(os.path.join(sys.base_prefix, 'include'))"') do set PYTHON_INCLUDE=%%i
for /f "delims=" %%i in ('py -3.7 -c "import sys, os; print(os.path.join(sys.base_prefix, 'libs'))"') do set PYTHON_LIBS=%%i

echo Python prefix: %PYTHON_PREFIX%
echo Python include: %PYTHON_INCLUDE%
echo Python libs: %PYTHON_LIBS%

REM ====================================
REM Check/Download PyBind11
REM ====================================

if not exist "pybind11\include\pybind11\pybind11.h" (
    echo.
    echo PyBind11 not found, downloading...
    powershell -Command "Invoke-WebRequest -Uri https://github.com/pybind/pybind11/archive/refs/tags/v2.13.6.zip -OutFile pybind11.zip"
    powershell -Command "Expand-Archive -Path pybind11.zip -DestinationPath . -Force"
    if exist "pybind11-2.13.6" (
        move pybind11-2.13.6 pybind11
    )
    del pybind11.zip
    echo PyBind11 downloaded successfully
) else (
    echo PyBind11 found
)

set PYBIND11_INCLUDE=pybind11\include

REM ====================================
REM Compile RVO2-3D source files
REM ====================================

echo.
echo ================================================
echo Compiling RVO2-3D C++ sources...
echo ================================================
echo.

set RVO_SRC=..\RVO2-3D-src\src
set OBJ_DIR=obj_gcc

if not exist "%OBJ_DIR%" mkdir "%OBJ_DIR%"

REM Compile each RVO2-3D source file
for %%f in (Agent KdTree RVOSimulator Vector3 Export Plane) do (
    echo Compiling %%f.cc...
    g++ -c -O2 -fPIC ^
        -I"%PYTHON_INCLUDE%" ^
        -I"%PYBIND11_INCLUDE%" ^
        -I"%RVO_SRC%" ^
        -o "%OBJ_DIR%\%%f.o" ^
        "%RVO_SRC%\%%f.cc"

    if errorlevel 1 (
        echo ERROR: Failed to compile %%f.cc
        pause
        exit /b 1
    )
)

REM ====================================
REM Compile Python bindings
REM ====================================

echo.
echo Compiling Python bindings...
g++ -c -O2 -fPIC ^
    -I"%PYTHON_INCLUDE%" ^
    -I"%PYBIND11_INCLUDE%" ^
    -I"%RVO_SRC%" ^
    -o "%OBJ_DIR%\rvo3d_bindings.o" ^
    rvo3d_bindings.cpp

if errorlevel 1 (
    echo ERROR: Failed to compile bindings
    pause
    exit /b 1
)

REM ====================================
REM Link to create .pyd module
REM ====================================

echo.
echo Linking %MODULE_NAME%.pyd...

REM Get Python version for module suffix
for /f "delims=" %%i in ('py -3.7 -c "import sys; print(f'cp{sys.version_info.major}{sys.version_info.minor}')"') do set PY_VERSION=%%i

set MODULE_FILE=%MODULE_NAME%.%PY_VERSION%-win_amd64.pyd

g++ -shared -o "%MODULE_FILE%" ^
    "%OBJ_DIR%\Agent.o" ^
    "%OBJ_DIR%\KdTree.o" ^
    "%OBJ_DIR%\RVOSimulator.o" ^
    "%OBJ_DIR%\Vector3.o" ^
    "%OBJ_DIR%\Export.o" ^
    "%OBJ_DIR%\Plane.o" ^
    "%OBJ_DIR%\rvo3d_bindings.o" ^
    -L"%PYTHON_LIBS%" ^
    -lpython37

if errorlevel 1 (
    echo ERROR: Failed to link module
    pause
    exit /b 1
)

REM ====================================
REM Create dist directory
REM ====================================

echo.
echo Creating distribution package...

if not exist "dist" mkdir "dist"

REM Copy compiled module
copy "%MODULE_FILE%" "dist\"

REM Copy __init__.py if it exists
if exist "__init__.py" copy "__init__.py" "dist\"

echo.
echo ================================================
echo Build successful!
echo ================================================
echo.
echo Module created: %MODULE_FILE%
echo Location: dist\%MODULE_FILE%
echo.
echo To use the module:
echo   cd dist
echo   python
echo   ^>^>^> import rvo3d
echo.

REM ====================================
REM Cleanup (optional - commented out)
REM ====================================

REM echo Cleaning up temporary files...
REM rmdir /s /q %OBJ_DIR% 2>nul

echo Done!
pause
