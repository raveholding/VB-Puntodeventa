"""Saca las capturas del manual con datos de ejemplo. Uso: python3 herramientas/capturas.py"""
import asyncio,os
from playwright.async_api import async_playwright
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
URL='file://'+R+'/app/index.html';OUT=R+'/manual/img';os.makedirs(OUT,exist_ok=True)
SEED='''(()=>{const P=[['7790070411716','Gaseosa cola 1,5 L','Bebidas',2600,1850,24,6],['7790315000123','Agua mineral 2 L','Bebidas',1400,900,30,8],['7792799000011','Cerveza lata 473 ml','Bebidas',1900,1300,48,12],
['7790580120015','Yerba mate 1 kg','Almacén',5200,3900,10,4],['7790070318213','Fideos spaghetti 500 g','Almacén',1350,950,20,6],['7790150020106','Arroz largo fino 1 kg','Almacén',1800,1250,3,5],
['7622300837226','Galletitas dulces 300 g','Almacén',1500,1050,15,5],['','Pan francés (kg)','Panadería',3200,2100,8,2],['','Queso cremoso (kg)','Fiambrería',9800,7200,4,1],['7790895000997','Leche entera 1 L','Lácteos',1450,1100,18,6]];
P.forEach((p,i)=>S.products.push({id:'p'+i,code:p[0],name:p[1].replace(/ \\(kg\\)/,''),cat:p[2],price:p[3]*100,cost:p[4]*100,stock:p[5],min:p[6],unit:/\\(kg\\)/.test(p[1])?'kg':'u',active:true}));
S.cats=['General','Bebidas','Almacén','Panadería','Fiambrería','Lácteos'];const t0=Date.now();S.seq.caja=1;S.caja.open={id:'c1',n:1,ts:t0-5*36e5,init:1000000,movs:[{ts:t0-2*36e5,type:'out',amt:450000,why:'Pago a proveedor de pan'}]};
const pays=['ef','ef','deb','tr','ef','cre','ef','tr'];for(let d=13;d>=0;d--)for(let k=0;k<6+((d*7)%5);k++){const it=[S.products[(k+d)%10],S.products[(k*3+d)%10]].map(p=>({pid:p.id,name:p.name,qty:p.unit==='kg'?0.5:1+(k%2),price:p.price,cost:p.cost,unit:p.unit}));const tot=it.reduce((a,i)=>a+Math.round(i.price*i.qty),0);S.seq.sale++;S.sales.push({id:'s'+S.seq.sale,n:S.seq.sale,ts:t0-d*864e5-(k+1)*36e5*0.6,items:it,sub:tot,discPct:0,disc:0,total:tot,pay:pays[k%8],recv:0,change:0,caja:d===0?'c1':'old'});}
S.backup.last=t0-864e5;S.backup.mark=S.changes;save();})()'''
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();c=await b.new_context(viewport={'width':1280,'height':760},device_scale_factor=1.5);pg=await c.new_page()
    await pg.goto(URL);await pg.wait_for_timeout(300)
    await pg.fill('#w1','Almacén Don José');await pg.fill('#w2','Av. Siempre Viva 123');await pg.fill('#w3','387 555-0000');await pg.fill('#w4','José')
    await pg.screenshot(path=OUT+'/01-bienvenida.png')
    await pg.check('#wok');await pg.click('#wgo');await pg.wait_for_timeout(300)
    await pg.evaluate(SEED);await pg.wait_for_timeout(200)
    async def shot(n,go=None):
      if go: await pg.click(f'[data-go={go}]');await pg.wait_for_timeout(250)
      await pg.screenshot(path=f'{OUT}/{n}.png')
    await shot('02-inicio','inicio');await shot('03-productos','productos')
    await pg.click('#pn');await pg.fill('#fn','Aceite girasol 900 ml');await pg.fill('#fc','7790272001234');await pg.fill('#fk','Almacén');await pg.fill('#fp','2.900');await pg.fill('#fo','2100');await pg.fill('#fs','12');await pg.fill('#fm','4');await shot('04-nuevo-producto');await pg.click('#md [data-x]')
    await pg.click('#pi');await shot('05-importar');await pg.click('#md [data-x]')
    await pg.click('[data-go=vender]');await pg.wait_for_timeout(200)
    for n in ['Gaseosa','Yerba','Galletitas']: await pg.click(f'.pb:has-text("{n}")')
    await pg.click('.pb:has-text("Gaseosa")');await pg.fill('#recv','15000');await pg.dispatch_event('#recv','input');await shot('06-vender')
    await pg.click('#cobrar');await pg.wait_for_timeout(200);await shot('07-venta-ok');await pg.click('#md [data-x]')
    await shot('08-caja','caja');await pg.click('#cc');await pg.fill('#cn','29000');await pg.dispatch_event('#cn','input');await shot('09-cierre');await pg.click('#md [data-x]')
    await shot('10-ventas','ventas');await shot('11-reportes','reportes');await pg.click('[data-rp=d30]');await pg.wait_for_timeout(200);await shot('11-reportes')
    await shot('12-config','config');await pg.click('#bk');await pg.wait_for_timeout(300);await shot('13-copia');await pg.click('#md [data-x]')
    await shot('14-mejorar','mejorar');await pg.click('#req');await pg.fill('#rr','Almacén');await pg.fill('#rq','Nube y fiado');await shot('15-pedir');await pg.click('#md [data-x]')
    await pg.evaluate("S.backup.last=Date.now()-9*864e5;S.changes+=5;banners()");await shot('16-aviso-copia','inicio')
    await b.close()
asyncio.run(main())
