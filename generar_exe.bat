@echo off
REM ============================================================
REM  Generar Autoclicker.exe automaticamente
REM  Debe estar en la misma carpeta que autoclicker.py
REM ============================================================

title Generando Autoclicker.exe

echo.
echo ==========================================
echo   Instalando dependencias necesarias...
echo ==========================================
echo.

pip install --upgrade pip >nul 2>&1
pip install keyboard pywin32 pyinstaller

if errorlevel 1 (
    echo.
    echo [ERROR] No se pudieron instalar las dependencias.
    echo Asegurate de tener Python y pip instalados y anadidos al PATH.
    pause
    exit /b 1
)

echo.
echo ==========================================
echo   Generando el ejecutable...
echo ==========================================
echo.

pyinstaller --onefile --noconsole --name Autoclicker autoclicker.py

if errorlevel 1 (
    echo.
    echo [ERROR] Fallo la generacion del ejecutable.
    pause
    exit /b 1
)

echo.
echo ==========================================
echo   ¡Listo!
echo   El ejecutable esta en la carpeta "dist"
echo   Archivo: dist\Autoclicker.exe
echo ==========================================
echo.
echo Recuerda: ejecuta Autoclicker.exe como Administrador
echo para que la tecla de activar/desactivar funcione bien.
echo.

pause
