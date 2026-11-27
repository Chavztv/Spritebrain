@echo off
rem Installs BiRefNet background removal (rembg + onnxruntime, CPU) for SPRITEBRAIN. Free. Double-click to run.
rem Then downloads the BiRefNet model once and tests it on a SPRITEBRAIN picture.
setlocal
cd /d "%~dp0.."
set PY=py -3.11
%PY% --version >nul 2>&1 || set PY=python
echo == Python ==
%PY% --version
echo == Installing rembg (BiRefNet) ==
%PY% -m pip install --upgrade "rembg[cpu,cli]"
if errorlevel 1 (echo INSTALL FAILED & pause & exit /b 1)
echo == First run: downloads the model (~970 MB, one time) and tests it ==
if not exist "tools\birefnet-test" mkdir "tools\birefnet-test"
%PY% tools\birefnet_cutout.py "character\master\master-on-white.jpg" "tools\birefnet-test"
if errorlevel 1 (echo TEST FAILED & pause & exit /b 1)
echo.
echo BiRefNet is ready. Test result: tools\birefnet-test\master-on-white_cut.png
pause
