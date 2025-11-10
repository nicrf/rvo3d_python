@echo off
cd /d E:\Cave\Espion\Libs\rvo2\rvo3d_python
echo Starting build... > build_log.txt
call "C:\Program Files\Microsoft Visual Studio\2022\Community\Common7\Tools\VsDevCmd.bat" >> build_log.txt 2>&1
echo VS DevCmd executed >> build_log.txt
call build_msvc.bat >> build_log.txt 2>&1
echo Build script completed >> build_log.txt
echo Build finished. Check build_log.txt for details.
type build_log.txt
pause
