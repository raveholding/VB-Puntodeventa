@echo off
chcp 65001 >nul
title Instalar VB Punto de Venta
cd /d "%~dp0"
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0instalar.ps1"
echo.
pause
