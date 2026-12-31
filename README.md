# VB Punto de Venta · Edición gratuita

Punto de venta simple y gratuito de **Vincular Business**, para ofrecer en persona a comercios. Funciona **sin internet** y guarda los datos **sólo en la computadora del cliente** (no usa servidores de VB).

> Dos formas de entrega:
> - **Gratis en el navegador:** se publica en `vincularbusiness.com.ar/gratis/usar` (repo vincular-business). Sale de la misma compilación (`/tmp/free/web`).
> - **Instalado (pago único):** lo instala Vincular Business en la computadora del cliente con el instalador de `dist/`. El precio no se publica.
>
> El programa detecta solo en qué modo está: desde la web muestra el aviso de la versión navegador y ofrece «Que me lo instalen»; instalado (abierto desde el archivo) no.

## Qué incluye (versión 2.1 · 31/12/2026)
Las **mismas pantallas del Sistema VB**, armadas desde la fuente única: Vender POS, caja con arqueo y cierre, movimientos y pagos, inventario con el alta de producto completa (foto, varios códigos, margen, vencimientos, combos), importar desde Excel, cambio de precios por porcentaje, clientes con fiado, reportes, copias `.vbpv`, ingreso con correo y clave o PIN, y «Más funciones» con los planes.
- **No incluye** (con candado, sólo en el Sistema VB): factura ARCA, presupuestos, compras y proveedores, etiquetas, Club, tienda online, varias cajas y usuarios, finanzas.
- Al abrir la 2.0 por primera vez **pasa sola** los productos, ventas, clientes, fiado, cajas y cierres de la 1.0. La base anterior no se toca.

## Estructura
| Carpeta | Contenido |
|---|---|
| `app/` | El programa (`index.html`, un solo archivo) e íconos |
| `instalador/` | `INSTALAR.bat` / `instalar.ps1`, `DESINSTALAR.bat` / `desinstalar.ps1` |
| `manual/` | `manual.html`, capturas y el PDF generado |
| `herramientas/` | `capturas.py` (capturas del manual) y `armar.py` (arma el instalador) |
| `dist/` | **Instalador listo**: `VB-PuntoDeVenta-v<versión>.zip` |

## Armar una versión nueva
1. En el repo AlmacenRAVE: `sh tools/clientes/armar-free.sh /tmp/free` y copiar `/tmp/free/instalable/index.html` a `app/index.html`. **No editar `app/index.html` a mano.** La versión está en `fuente/modulos/capas/free/free-a-base.js` (`FREE.ver`).
2. `python3 herramientas/capturas.py` (si cambió la interfaz) y `python3 herramientas/armar.py`.
3. Entregar `dist/VB-PuntoDeVenta-v<versión>.zip`.

## Cómo funciona la instalación
- Copia el programa a `%LOCALAPPDATA%\VB-PuntoDeVenta\programa` (sin permisos de administrador).
- Crea accesos en el Escritorio y el menú Inicio que abren el programa como ventana propia de Edge o Chrome (`--app`) con un perfil separado en `%LOCALAPPDATA%\VB-PuntoDeVenta\datos`. Así los datos no se borran si el cliente limpia el historial de su navegador.
- Reinstalar o actualizar conserva los datos. El desinstalador sólo borra los datos si se escribe BORRAR.

## Datos y privacidad
Todo queda en IndexedDB del perfil local. El programa no hace conexiones de red (`connect-src 'none'`). Sólo abre WhatsApp o la web de VB cuando el usuario lo pide.
