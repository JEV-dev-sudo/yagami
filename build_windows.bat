@echo off
cd /d "%~dp0"
py -3 -m pip install --upgrade pip
py -3 -m pip install -r requirements.txt
py -3 -m PyInstaller --noconfirm --clean --windowed --name ProyectoYagami --add-data "assets;assets" main.py
echo.
echo Aplicacion creada en dist\ProyectoYagami\ProyectoYagami.exe
pause
