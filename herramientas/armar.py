"""Arma el instalador completo: python3 herramientas/armar.py
   1) manual/manual.html -> PDF   2) carpeta dist/VB-PuntoDeVenta   3) dist/VB-PuntoDeVenta-v<ver>.zip"""
import asyncio,os,re,shutil,zipfile
from playwright.async_api import async_playwright
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VER=re.search(r"FREE=\{ver:'([\d.]+)'",open(R+'/app/index.html',encoding='utf8').read()).group(1)
PDF='Manual de usuario - VB Punto de Venta.pdf'
async def pdf(out):
  async with async_playwright() as p:
    b=await p.chromium.launch();pg=await b.new_page();await pg.goto('file://'+R+'/manual/manual.html');await pg.wait_for_timeout(500)
    await pg.pdf(path=out,format='A4',print_background=True,display_header_footer=True,header_template='<span></span>',
      footer_template='<div style="font-size:8px;color:#888;width:100%;padding:0 15mm;display:flex;justify-content:space-between"><span>VB Punto de Venta · Manual de usuario</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>',
      margin={'top':'16mm','bottom':'18mm','left':'15mm','right':'15mm'});await b.close()
D=R+'/dist';shutil.rmtree(D,ignore_errors=True);K=D+'/VB-PuntoDeVenta';os.makedirs(K+'/programa')
for f in ('index.html','icono.ico','icono.png'): shutil.copy(R+'/app/'+f,K+'/programa/'+f)
for f in ('INSTALAR.bat','instalar.ps1','DESINSTALAR.bat','desinstalar.ps1'): shutil.copy(R+'/instalador/'+f,K+'/'+f)
asyncio.run(pdf(K+'/'+PDF))
open(K+'/LEEME.txt','w',newline='').write(('VB PUNTO DE VENTA - Edicion gratuita %s\r\nVincular Business - vincularbusiness.com.ar\r\n\r\n'
 'INSTALAR\r\n  1. Copie esta carpeta a la computadora (por ejemplo al Escritorio).\r\n  2. Doble clic en INSTALAR.bat\r\n'
 '  3. Si Windows avisa "Windows protegio su PC": Mas informacion > Ejecutar de todas formas.\r\n  4. Escriba S y Enter para aceptar.\r\n'
 '  5. Abra "VB Punto de Venta" desde el Escritorio.\r\n\r\nIMPORTANTE\r\n  - Los datos quedan SOLO en esta computadora. Vincular Business no los ve ni puede recuperarlos.\r\n'
 '  - Guarde una COPIA DE SEGURIDAD cada dia (boton "Copia") y pasela a un pendrive o al correo.\r\n'
 '  - El programa se entrega "tal cual", sin garantias. El ticket no es factura.\r\n\r\nManual completo: "%s"\r\n')%(VER,PDF))
z=D+'/VB-PuntoDeVenta-v%s.zip'%VER
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED) as Z:
  for dp,_,fs in os.walk(K):
    for f in fs: Z.write(os.path.join(dp,f),os.path.relpath(os.path.join(dp,f),D))
shutil.copy(K+'/'+PDF,R+'/manual/'+PDF)
print('OK',z,os.path.getsize(z)//1024,'KB')
