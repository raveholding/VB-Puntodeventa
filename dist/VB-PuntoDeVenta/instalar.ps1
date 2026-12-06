# VB Punto de Venta - Edicion gratuita - Instalador para Windows 10/11
# Vincular Business - vincularbusiness.com.ar
# Instala para el usuario actual (no pide permisos de administrador).
$ErrorActionPreference = 'Stop'
$Host.UI.RawUI.WindowTitle = 'Instalador - VB Punto de Venta'
$origen  = Split-Path -Parent $MyInvocation.MyCommand.Path
$destino = Join-Path $env:LOCALAPPDATA 'VB-PuntoDeVenta'
$app     = Join-Path $destino 'programa'
$perfil  = Join-Path $destino 'datos'

function Titulo($t){ Write-Host ''; Write-Host "  $t" -ForegroundColor Yellow }
Clear-Host
Write-Host ''
Write-Host '  =====================================================' -ForegroundColor DarkYellow
Write-Host '     VB PUNTO DE VENTA  -  Edicion gratuita' -ForegroundColor White
Write-Host '     Vincular Business  -  vincularbusiness.com.ar' -ForegroundColor Gray
Write-Host '  =====================================================' -ForegroundColor DarkYellow
Write-Host ''
Write-Host '  IMPORTANTE:' -ForegroundColor Yellow
Write-Host '   - El programa funciona SOLO en esta computadora, sin internet.'
Write-Host '   - Los datos NO se guardan en servidores de Vincular Business.'
Write-Host '   - Hacer copias de seguridad es responsabilidad del comercio.'
Write-Host '   - Se entrega "tal cual", sin garantias (ver Manual).'
Write-Host ''
$r = Read-Host '  Escriba S y Enter para aceptar e instalar (cualquier otra tecla cancela)'
if ($r -notmatch '^[sS]') { Write-Host '  Instalacion cancelada.'; exit 1 }

# 0) Quitar la marca de 'descargado de internet' de los archivos del instalador
Get-ChildItem -Path $origen -Recurse -File | Unblock-File -ErrorAction SilentlyContinue

# 1) Navegador: Microsoft Edge (viene con Windows) o Google Chrome
Titulo 'Buscando el navegador...'
$cands = @(
  "${env:ProgramFiles(x86)}\Microsoft\Edge\Application\msedge.exe",
  "$env:ProgramFiles\Microsoft\Edge\Application\msedge.exe",
  "$env:LOCALAPPDATA\Microsoft\Edge\Application\msedge.exe",
  "$env:ProgramFiles\Google\Chrome\Application\chrome.exe",
  "${env:ProgramFiles(x86)}\Google\Chrome\Application\chrome.exe",
  "$env:LOCALAPPDATA\Google\Chrome\Application\chrome.exe"
)
$nav = $cands | Where-Object { $_ -and (Test-Path $_) } | Select-Object -First 1
if (-not $nav) {
  Write-Host '  No se encontro Microsoft Edge ni Google Chrome.' -ForegroundColor Red
  Write-Host '  Instale Google Chrome o Microsoft Edge y vuelva a ejecutar INSTALAR.'
  exit 2
}
Write-Host "  OK: $nav" -ForegroundColor Green

# 2) Copiar el programa (los datos del comercio NO se tocan si ya estaba instalado)
Titulo 'Copiando el programa...'
$yaEstaba = Test-Path (Join-Path $app 'index.html')
New-Item -ItemType Directory -Force -Path $app, $perfil | Out-Null
Copy-Item -Path (Join-Path $origen 'programa\*') -Destination $app -Recurse -Force
foreach ($f in 'Manual de usuario - VB Punto de Venta.pdf','DESINSTALAR.bat','desinstalar.ps1','LEEME.txt') {
  $p = Join-Path $origen $f; if (Test-Path $p) { Copy-Item $p -Destination $destino -Force }
}
Get-ChildItem -Path $destino -Recurse -File | Unblock-File -ErrorAction SilentlyContinue
Write-Host "  OK: $app" -ForegroundColor Green
if ($yaEstaba) { Write-Host '  (Actualizacion: los productos, ventas y cajas se conservan)' -ForegroundColor Green }

# 3) Accesos directos (Escritorio y menu Inicio)
Titulo 'Creando accesos directos...'
$url  = ([System.Uri](Join-Path $app 'index.html')).AbsoluteUri
$argsApp = "--app=`"$url`" --user-data-dir=`"$perfil`" --no-first-run --no-default-browser-check --disable-features=Translate --window-size=1366,800"
$ico  = Join-Path $app 'icono.ico'
$sh   = New-Object -ComObject WScript.Shell
$escritorio = [Environment]::GetFolderPath('Desktop')
$inicio     = Join-Path ([Environment]::GetFolderPath('Programs')) 'VB Punto de Venta'
New-Item -ItemType Directory -Force -Path $inicio | Out-Null
function Acceso($ruta, $target, $argumentos, $icono, $desc) {
  $l = $sh.CreateShortcut($ruta); $l.TargetPath = $target; $l.Arguments = $argumentos
  if ($icono) { $l.IconLocation = $icono }; $l.Description = $desc; $l.WorkingDirectory = $destino; $l.Save()
}
Acceso (Join-Path $escritorio 'VB Punto de Venta.lnk') $nav $argsApp $ico 'VB Punto de Venta - Edicion gratuita'
Acceso (Join-Path $inicio 'VB Punto de Venta.lnk') $nav $argsApp $ico 'VB Punto de Venta - Edicion gratuita'
$man = Join-Path $destino 'Manual de usuario - VB Punto de Venta.pdf'
if (Test-Path $man) { Acceso (Join-Path $inicio 'Manual de usuario.lnk') $man '' $null 'Manual de usuario' }
Acceso (Join-Path $inicio 'Desinstalar VB Punto de Venta.lnk') (Join-Path $destino 'DESINSTALAR.bat') '' $null 'Desinstalar'
Write-Host '  OK: Escritorio y menu Inicio' -ForegroundColor Green

# 4) Registro local de la instalacion (solo en esta PC)
"Instalado: $(Get-Date -Format 'yyyy-MM-dd HH:mm')`r`nNavegador: $nav`r`nEquipo: $env:COMPUTERNAME`r`nVersion: 1.4.1" | Set-Content -Encoding UTF8 (Join-Path $destino 'instalacion.txt')

Write-Host ''
Write-Host '  =====================================================' -ForegroundColor DarkYellow
Write-Host '   LISTO. Abra "VB Punto de Venta" desde el Escritorio.' -ForegroundColor Green
Write-Host '   Recuerde: guardar una COPIA DE SEGURIDAD cada dia' -ForegroundColor Yellow
Write-Host '   (boton "Copia") y pasarla a un pendrive o al correo.' -ForegroundColor Yellow
Write-Host '  =====================================================' -ForegroundColor DarkYellow
$a = Read-Host '  Abrir el programa ahora? (S/N)'
if ($a -match '^[sS]') { Start-Process -FilePath $nav -ArgumentList $argsApp }
