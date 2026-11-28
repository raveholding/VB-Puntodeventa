@echo off
chcp 65001 >nul
title Desinstalar VB Punto de Venta
cd /d "%~dp0"
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0desinstalar.ps1"
echo.
pause
