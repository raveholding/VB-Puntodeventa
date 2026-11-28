# VB Punto de Venta - Desinstalador
$ErrorActionPreference = 'Continue'
$destino = Join-Path $env:LOCALAPPDATA 'VB-PuntoDeVenta'
Clear-Host
Write-Host ''
Write-Host '  DESINSTALAR VB PUNTO DE VENTA' -ForegroundColor Yellow
Write-Host ''
Write-Host '  ANTES de seguir: abra el programa y guarde una COPIA DE SEGURIDAD' -ForegroundColor Red
Write-Host '  (boton "Copia"). Sin copia, los datos borrados NO se pueden recuperar.' -ForegroundColor Red
Write-Host ''
$r = Read-Host '  Escriba S y Enter para desinstalar'
if ($r -notmatch '^[sS]') { Write-Host '  Cancelado.'; exit 1 }
Get-CimInstance Win32_Process -Filter "Name='msedge.exe' OR Name='chrome.exe'" -ErrorAction SilentlyContinue | Where-Object { $_.CommandLine -like '*VB-PuntoDeVenta*' } | ForEach-Object { Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue }
Start-Sleep -Seconds 1
$escritorio = [Environment]::GetFolderPath('Desktop')
$inicio     = Join-Path ([Environment]::GetFolderPath('Programs')) 'VB Punto de Venta'
Remove-Item (Join-Path $escritorio 'VB Punto de Venta.lnk') -Force -ErrorAction SilentlyContinue
Remove-Item $inicio -Recurse -Force -ErrorAction SilentlyContinue
Remove-Item (Join-Path $destino 'programa') -Recurse -Force -ErrorAction SilentlyContinue
Write-Host '  Programa y accesos directos eliminados.' -ForegroundColor Green
Write-Host ''
$d = Read-Host '  Borrar tambien los DATOS (productos, ventas, cajas)? Escriba BORRAR para borrarlos, Enter para conservarlos'
if ($d -ceq 'BORRAR') {
  Remove-Item $destino -Recurse -Force -ErrorAction SilentlyContinue
  Write-Host '  Datos borrados.' -ForegroundColor Yellow
} else {
  Write-Host "  Datos conservados en: $destino\datos" -ForegroundColor Green
  Write-Host '  Si vuelve a instalar, el programa los recupera solo.'
}
Write-Host ''
Read-Host '  Enter para salir'
