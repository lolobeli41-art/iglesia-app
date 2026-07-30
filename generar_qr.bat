@echo off
title Generar QR - Visita Iglesia Mayor
echo ============================================
echo  Generar Codigos QR para la App
echo ============================================
echo.
set /p URL="Introduce la URL de la app publicada: "
if "%URL%"=="" goto error
echo.
echo Generando QR para: %URL%
echo.
python generate_qr.py "%URL%"
echo.
echo ============================================
echo  QR generados en la carpeta actual:
echo   - qr_app.png  (auto)
echo   - qr_es.png   (espanol)
echo   - qr_en.png   (english)
echo ============================================
pause
exit /b

:error
echo Error: No introdujiste ninguna URL.
pause
exit /b
