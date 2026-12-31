"""Saca las capturas del manual con datos de ejemplo. Uso: python3 herramientas/capturas.py
El programa (app/index.html) se arma en AlmacenRAVE: sh tools/clientes/armar-free.sh /tmp/free → /tmp/free/instalable/index.html"""
import os
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));OUT=R+'/manual/img';os.makedirs(OUT,exist_ok=True)
SEED=r"""()=>{const C={};['Bebidas','Almacén','Panadería','Fiambrería','Lácteos'].forEach((n,i)=>{const c=FREE.cat(n);c.color=['#2f6f8f','#8a5a2b','#b0532f','#7a4b8c','#2e7d6b'][i];C[n]=c.id;const k=S.rubros.findIndex(x=>x.kind!=='rubro');S.rubros.splice(k,0,c);});
const P=[['7790070411716','Gaseosa cola 1,5 L','Bebidas',2600,1850,24,6],['7790315000123','Agua mineral 2 L','Bebidas',1400,900,30,8],['7792799000011','Cerveza lata 473 ml','Bebidas',1900,1300,48,12],['7790580120015','Yerba mate 1 kg','Almacén',5200,3900,10,4],['7790070318213','Fideos spaghetti 500 g','Almacén',1350,950,20,6],['7790150020106','Arroz largo fino 1 kg','Almacén',1800,1250,3,5],['7622300837226','Galletitas dulces 300 g','Almacén',1500,1050,15,5],['','Pan francés','Panadería',3200,2100,8,2,'kg'],['','Queso cremoso','Fiambrería',9800,7200,4,1,'kg'],['7790895000997','Leche entera 1 L','Lácteos',1450,1100,18,6]];
S.repo=[];P.forEach((p,i)=>{S.products.push({id:'p'+i,barcode:p[0],name:p[1],sub:'',grupo:'',rubro:C[p[2]],price:p[3]*100,cost:p[4]*100,stock:p[5]+200,unit:p[7]||'u',plu:'',menu:true,active:true,desc:'',pres:[]});S.repo.push({id:'p'+i,min:p[6]});});
A.openCaja=A.openCaja;S.sessions.push({id:'c0',caja:1,regId:'r1',regName:'Caja 1',branchId:'',openedBy:'José',openedAt:Date.now()-14*864e5,opening:0,closedAt:Date.now()-864e5});S.sessions.push({id:'c1',caja:1,regId:'r1',regName:'Caja 1',branchId:'',openedBy:'José',openedAt:Date.now()-5*36e5,opening:1000000,closedAt:0});
addMov('egreso','sys-gen','Pago a proveedor de pan',450000);custCreate({name:'Marta',last:'Gómez',wa:'3875550001'},'mostrador');custCreate({name:'Luis',last:'Paz',wa:'3875550002'},'mostrador');
const M=['efectivo','efectivo','debito','transferencia','efectivo','credito','efectivo','fiado'];for(let d=13;d>=0;d--)for(let k=0;k<6+((d*7)%5);k++){const L=[...new Set([(k+d)%10,(k*3+d)%10])].map(i=>S.products[i]).map(p=>({pid:p.id,name:p.name,rubro:p.rubro,qty:p.unit==='kg'?.5:1+(k%2),price:p.price,cost:p.cost,unit:p.unit,list:p.price}));const r=commitSale(M[k%8],false,'local',L,{recv:0,custId:M[k%8]==='fiado'?S.customers[k%2].id:''});if(r.sale){r.sale.ts=Date.now()-d*864e5-(k+1)*36e5*.45;if(d)r.sale.sessId='c0';}}
P.forEach((p,i)=>{S.products[i].stock=p[5];});S.sales.sort((a,b)=>a.ts-b.ts);const f=S.cfg.free;f.bk={last:Date.now()-36e5,mark:f.ch};save(false);}"""
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_context(viewport={'width':1280,'height':760},device_scale_factor=1.5).new_page();g.goto('file://'+R+'/app/index.html');g.wait_for_timeout(3000)
    g.fill('#w1','Almacén Don José');g.fill('#w3','387 5550000');g.fill('#w4','José');g.fill('#w5','almacén');g.check('#wok');g.screenshot(path=OUT+'/01-bienvenida.png');g.click('#wgo');g.wait_for_timeout(900);g.evaluate(SEED);g.evaluate('rerender()');g.wait_for_timeout(300)
    def shot(n,s=None):
        if s:g.evaluate("s=>{location.hash='#panel/'+s}",s);g.wait_for_timeout(900)
        g.evaluate("document.querySelectorAll('#toast div').forEach(x=>x.remove())");g.screenshot(path=f'{OUT}/{n}.png')
    cierra=lambda:g.evaluate("document.querySelectorAll('#modal-root .ov').forEach(x=>x.remove())")
    shot('02-inicio','inicio');shot('03-productos','inventario');g.evaluate("document.querySelector('[data-act=pedit]').click()");g.wait_for_timeout(500);g.fill('#pm-n','Aceite girasol 900 ml');g.fill('#pm-b','7790272001234');g.fill('#pm-c','2100');g.fill('#pm-p','38');g.fill('#pm-st','12');g.fill('#np-mi','4');g.wait_for_timeout(300);shot('04-nuevo-producto');cierra();shot('05-importar','frimp')
    g.evaluate("location.hash='#panel/vender'");g.wait_for_timeout(700);g.evaluate("['p0','p3','p6','p0'].forEach(i=>A.padd({dataset:{id:i}}))");shot('06-vender');g.evaluate('A.cobrar()');g.wait_for_timeout(400);g.fill('#rcv','15000');g.wait_for_timeout(200);shot('07-venta-ok');cierra();g.evaluate('pos.lines=[]')
    shot('08-caja','caja');g.evaluate("location.hash='#panel/arqueo'");g.wait_for_timeout(700);e=g.evaluate('arqueoCalc(openSess(),{}).expectedCash');g.fill('[data-aq=declared],[data-aq=cash]',str(e//100));g.wait_for_timeout(300);shot('09-cierre');shot('10-ventas','movpagos')
    g.evaluate("location.hash='#panel/frrep'");g.wait_for_timeout(500);g.evaluate("A.frPer({dataset:{k:'d30'}})");g.wait_for_timeout(700);shot('11-reportes');shot('12-config','frcfg');g.evaluate('A.frCopia()');g.wait_for_timeout(400);shot('13-copia');cierra();shot('14-mejorar','frfun')
    g.evaluate("S.cfg.free.bk={last:Date.now()-9*864e5,mark:0};save()");shot('16-aviso-copia','inicio');b.close()
for x in('15-pedir',):
    f=f'{OUT}/{x}.png'
    if os.path.exists(f):os.remove(f)
