@echo off
cd /d "%~dp0"
set NODE_EXE="C:\Program Files\Adobe\Adobe Creative Cloud Experience\libs\node.exe"
if exist %NODE_EXE% (
  %NODE_EXE% index.js
) else (
  echo No se encontro Node.js en la ruta esperada.
  echo Instala Node.js y vuelve a intentar.
  pause
)
