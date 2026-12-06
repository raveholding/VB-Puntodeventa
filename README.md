# VB Punto de Venta · Edición gratuita

Punto de venta simple y gratuito de **Vincular Business**, para ofrecer en persona a comercios. Funciona **sin internet** y guarda los datos **sólo en la computadora del cliente** (no usa servidores de VB).

> Dos formas de entrega:
> - **Gratis en el navegador:** se publica en la web en `vincularbusiness.com.ar/gratis` (copia en `web/public/pdv/index.html` del repo vincular-business). Al copiarlo, actualizar esa copia.
> - **Instalado (pago único):** lo instala Vincular Business en la computadora del cliente con el instalador de `dist/`. El precio no se publica.
>
> El programa detecta solo en qué modo está: desde la web muestra el aviso de la versión navegador y ofrece «Que me lo instalen»; instalado (abierto desde el archivo) no.

## Qué incluye (v1.2 · visual del Sistema VB)
Mismo diseño que el Sistema VB (tema oscuro/claro, naranja, buscador **Ctrl+K**, chip de caja) y los módulos ordenados como en VB:
- **Gestión de caja** (F1): reúne **Vender**, **Caja** y **Cuentas corrientes**.
  - Barra de teclas **F1–F12** (Efectivo, Débito, Crédito, Cta. cte./Fiado, Nota de crédito, Reintegro, Borrar operación, SIN ARCA, Cantidad, Precio, Buscar, Cobrar).
  - **Confirmar cobro**: efectivo con importe recibido y vuelto, **pago dividido en varios medios**, fiado a cuenta corriente con límite por cliente, comprobante interno.
  - Más vendidos (últimos 30 días) y **★ Fijar**, **＋ Artículo**, productos por kilo, descuento, **tickets en espera**, `3*código`.
  - **Nota de crédito** (devolución total/parcial con reposición de stock y reintegro por caja o cuenta corriente) y **Reintegro**.
  - Caja con apertura, ingresos/egresos, cierre con arqueo, impresión del cierre.
- **Productos y stock**: Productos (alta, importar/exportar CSV, aumento por %) + Stock (ingresos, ajustes, historial de movimientos, valor del stock).
- **Ventas** (historial, reimpresión, anulación, notas de crédito del día), **Reportes** y **Configuración** (datos, ticket, PIN, apariencia, copias de seguridad).
- **Mejorá tu sistema**: «Seguís vendiendo y facturando sin luz ni internet · Tienda online conectada al stock · Club de clientes y puntos».
- Avisos de copia de seguridad, aceptación de responsabilidad, ayuda dentro del programa y manual PDF.
- **No incluye** (sólo en el Sistema VB): presupuestos, pantalla del cliente, facturación ARCA, nube, tienda online, club de clientes.
- Los datos de versiones anteriores se conservan (la app agrega los campos nuevos al abrir).

## Estructura
| Carpeta | Contenido |
|---|---|
| `app/` | El programa (`index.html`, un solo archivo) e íconos |
| `instalador/` | `INSTALAR.bat` / `instalar.ps1`, `DESINSTALAR.bat` / `desinstalar.ps1` |
| `manual/` | `manual.html`, capturas y el PDF generado |
| `herramientas/` | `capturas.py` (capturas del manual) y `armar.py` (arma el instalador) |
| `dist/` | **Instalador listo**: `VB-PuntoDeVenta-v<versión>.zip` |

## Armar una versión nueva
1. Cambiar `ver:'1.2.0'` en `app/index.html` (y la versión en `instalador/instalar.ps1`).
2. `python3 herramientas/capturas.py` (si cambió la interfaz) y `python3 herramientas/armar.py`.
3. Entregar `dist/VB-PuntoDeVenta-v<versión>.zip`.

## Cómo funciona la instalación
- Copia el programa a `%LOCALAPPDATA%\VB-PuntoDeVenta\programa` (sin permisos de administrador).
- Crea accesos en el Escritorio y el menú Inicio que abren el programa como ventana propia de Edge o Chrome (`--app`) con un perfil separado en `%LOCALAPPDATA%\VB-PuntoDeVenta\datos`. Así los datos no se borran si el cliente limpia el historial de su navegador.
- Reinstalar o actualizar conserva los datos. El desinstalador sólo borra los datos si se escribe BORRAR.

## Datos y privacidad
Todo queda en IndexedDB del perfil local. El programa no hace conexiones de red (`connect-src 'none'`). Sólo abre WhatsApp o la web de VB cuando el usuario lo pide.

## 1.4.1 · Más compacto en el celular (06/12/2026)
- En pantallas chicas: tarjetas del inicio en dos columnas, textos y botones más chicos, aviso del navegador compacto y menú inferior más angosto.

## 1.4.0 · Más funciones: lo que sumás en otros planes (06/12/2026)
- Nueva pantalla «Más funciones» en el menú: las funciones de VB Base, Crecer, Pro y Total (y NFC como extra) con su candado, filtro por plan y botón «Lo quiero» que arma el pedido por WhatsApp. Enlace desde Configuración.

## 1.3.0 · Acceso con el diseño de Vincular Business (06/12/2026)
- La pantalla del PIN es la misma que el «Acceso del equipo» de Almacén RAVE y las demos: pantalla dividida en la computadora, PIN con ojo, botón Entrar, tema claro/oscuro y pie de Vincular Business.
- La bienvenida del primer uso usa el mismo fondo y tarjeta.
