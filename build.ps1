# PowerShell build script for RVO3D Python bindings
# Run this from PowerShell or via: powershell -ExecutionPolicy Bypass -File build.ps1

Set-Location "E:\Cave\Espion\Libs\rvo2\rvo3d_python"

Write-Host "================================================" -ForegroundColor Cyan
Write-Host "RVO3D Python Bindings - Build Script (MSVC)" -ForegroundColor Cyan
Write-Host "================================================" -ForegroundColor Cyan
Write-Host ""

# Import Visual Studio environment
Write-Host "Setting up Visual Studio 2022 environment..." -ForegroundColor Yellow
$vsPath = "C:\Program Files\Microsoft Visual Studio\2022\Community\Common7\Tools\VsDevCmd.bat"
if (Test-Path $vsPath) {
    cmd /c "`"$vsPath`" && set" | ForEach-Object {
        if ($_ -match "^(.*?)=(.*)$") {
            Set-Content "env:\$($matches[1])" $matches[2]
        }
    }
    Write-Host "Visual Studio environment loaded" -ForegroundColor Green
} else {
    Write-Host "ERROR: Visual Studio 2022 not found!" -ForegroundColor Red
    exit 1
}

# Check Python 3.7
Write-Host ""
Write-Host "Checking for Python 3.7..." -ForegroundColor Yellow
$pyVersion = py -3.7 --version 2>&1
if ($LASTEXITCODE -eq 0) {
    Write-Host "Found: $pyVersion" -ForegroundColor Green
} else {
    Write-Host "ERROR: Python 3.7 not found!" -ForegroundColor Red
    exit 1
}

# Get Python paths
Write-Host ""
Write-Host "Detecting Python paths..." -ForegroundColor Yellow
$PYTHON_PREFIX = py -3.7 -c "import sys; print(sys.base_prefix)"
$PYTHON_INCLUDE = py -3.7 -c "import sys, os; print(os.path.join(sys.base_prefix, 'include'))"
$PYTHON_LIBS = py -3.7 -c "import sys, os; print(os.path.join(sys.base_prefix, 'libs'))"

Write-Host "Python prefix: $PYTHON_PREFIX" -ForegroundColor Gray
Write-Host "Python include: $PYTHON_INCLUDE" -ForegroundColor Gray
Write-Host "Python libs: $PYTHON_LIBS" -ForegroundColor Gray

# Check PyBind11
Write-Host ""
Write-Host "Checking PyBind11..." -ForegroundColor Yellow
$pybind11Header = "pybind11\include\pybind11\pybind11.h"
if (!(Test-Path $pybind11Header)) {
    Write-Host "PyBind11 not found, downloading..." -ForegroundColor Yellow
    Invoke-WebRequest -Uri "https://github.com/pybind/pybind11/archive/refs/tags/v2.13.6.zip" -OutFile "pybind11.zip"
    Expand-Archive -Path "pybind11.zip" -DestinationPath "." -Force
    if (Test-Path "pybind11-2.13.6") {
        Move-Item "pybind11-2.13.6" "pybind11" -Force
    }
    Remove-Item "pybind11.zip" -Force
    Write-Host "PyBind11 downloaded successfully" -ForegroundColor Green
} else {
    Write-Host "PyBind11 found" -ForegroundColor Green
}

$PYBIND11_INCLUDE = "pybind11\include"

# Compile RVO2-3D sources
Write-Host ""
Write-Host "================================================" -ForegroundColor Cyan
Write-Host "Compiling RVO2-3D C++ sources..." -ForegroundColor Cyan
Write-Host "================================================" -ForegroundColor Cyan
Write-Host ""

$RVO_SRC = "..\RVO2-3D-src\src"
$OBJ_DIR = "obj"

if (!(Test-Path $OBJ_DIR)) {
    New-Item -ItemType Directory -Path $OBJ_DIR | Out-Null
}

$sourceFiles = @("Agent", "KdTree", "RVOSimulator", "Vector3", "Export")

foreach ($file in $sourceFiles) {
    Write-Host "Compiling $file.cc..." -ForegroundColor Yellow

    cl /c /O2 /EHsc /MD `
        /I"$PYTHON_INCLUDE" `
        /I"$PYBIND11_INCLUDE" `
        /I"$RVO_SRC" `
        /Fo"$OBJ_DIR\$file.obj" `
        "$RVO_SRC\$file.cc"

    if ($LASTEXITCODE -ne 0) {
        Write-Host "ERROR: Failed to compile $file.cc" -ForegroundColor Red
        exit 1
    }
    Write-Host "  $file.cc compiled successfully" -ForegroundColor Green
}

# Compile Python bindings
Write-Host ""
Write-Host "Compiling Python bindings..." -ForegroundColor Yellow

cl /c /O2 /EHsc /MD `
    /I"$PYTHON_INCLUDE" `
    /I"$PYBIND11_INCLUDE" `
    /I"$RVO_SRC" `
    /Fo"$OBJ_DIR\rvo3d_bindings.obj" `
    "rvo3d_bindings.cpp"

if ($LASTEXITCODE -ne 0) {
    Write-Host "ERROR: Failed to compile bindings" -ForegroundColor Red
    exit 1
}
Write-Host "  Bindings compiled successfully" -ForegroundColor Green

# Link to create .pyd
Write-Host ""
Write-Host "Linking rvo3d.pyd..." -ForegroundColor Yellow

$PY_VERSION = py -3.7 -c "import sys; print(f'cp{sys.version_info.major}{sys.version_info.minor}')"
$MODULE_FILE = "rvo3d.$PY_VERSION-win_amd64.pyd"

link /DLL /OUT:"$MODULE_FILE" `
    "$OBJ_DIR\Agent.obj" `
    "$OBJ_DIR\KdTree.obj" `
    "$OBJ_DIR\RVOSimulator.obj" `
    "$OBJ_DIR\Vector3.obj" `
    "$OBJ_DIR\Export.obj" `
    "$OBJ_DIR\rvo3d_bindings.obj" `
    /LIBPATH:"$PYTHON_LIBS" `
    /NODEFAULTLIB:libcmt.lib

if ($LASTEXITCODE -ne 0) {
    Write-Host "ERROR: Failed to link module" -ForegroundColor Red
    exit 1
}
Write-Host "  Module linked successfully" -ForegroundColor Green

# Create dist directory
Write-Host ""
Write-Host "Creating distribution package..." -ForegroundColor Yellow

if (!(Test-Path "dist")) {
    New-Item -ItemType Directory -Path "dist" | Out-Null
}

Copy-Item "$MODULE_FILE" "dist\" -Force
if (Test-Path "__init__.py") {
    Copy-Item "__init__.py" "dist\" -Force
}

# Cleanup
Write-Host ""
Write-Host "Cleaning up temporary files..." -ForegroundColor Yellow
Remove-Item $OBJ_DIR -Recurse -Force -ErrorAction SilentlyContinue
Remove-Item "*.exp" -Force -ErrorAction SilentlyContinue
Remove-Item "*.lib" -Force -ErrorAction SilentlyContinue

Write-Host ""
Write-Host "================================================" -ForegroundColor Green
Write-Host "Build successful!" -ForegroundColor Green
Write-Host "================================================" -ForegroundColor Green
Write-Host ""
Write-Host "Module created: $MODULE_FILE" -ForegroundColor Cyan
Write-Host "Location: dist\$MODULE_FILE" -ForegroundColor Cyan
Write-Host ""
Write-Host "To use the module:" -ForegroundColor Yellow
Write-Host "  cd dist" -ForegroundColor Gray
Write-Host "  python" -ForegroundColor Gray
Write-Host "  >>> import rvo3d" -ForegroundColor Gray
Write-Host ""
Write-Host "Done!" -ForegroundColor Green
