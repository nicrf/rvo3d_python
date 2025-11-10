@echo off
echo Test MSVC Compilation
echo ================================================

REM Setup VS environment
call "C:\Program Files\Microsoft Visual Studio\2022\Community\Common7\Tools\VsDevCmd.bat"

echo.
echo Testing cl.exe...
where cl
cl /?

echo.
echo Testing Python...
py -3.7 --version
py -3.7 -c "import sys; print('Python:', sys.executable)"

echo.
echo Checking paths...
echo RVO_SRC: ..\RVO2-3D-src\src
dir "..\RVO2-3D-src\src\Agent.cc"

echo.
echo Test complete!
pause
