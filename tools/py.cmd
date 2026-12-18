@echo off
rem Windows twin of tools/py: runs a tool with the package's own Python, isolated.
rem   tools\py.cmd tools\edit_cut.py ...   (works from cmd and PowerShell)
setlocal
set "VENV=%~dp0..\.venv"
set "PYEXE=%VENV%\Scripts\python.exe"
if not exist "%PYEXE%" set "PYEXE=%VENV%\bin\python.exe"
if not exist "%PYEXE%" (
  echo The package's Python is missing: no .venv\Scripts\python.exe in "%~dp0..". 1>&2
  echo Create it from the repo folder: py -3.12 -m venv .venv ^&^& .venv\Scripts\python -m pip install numpy pillow sherpa-onnx 1>&2
  exit /b 9009
)
"%PYEXE%" -I %*
exit /b %ERRORLEVEL%
