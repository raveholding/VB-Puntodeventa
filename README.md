# VB Punto de Venta · Edición gratuita

Punto de venta simple y gratuito de **Vincular Business**, para ofrecer en persona a comercios. Funciona **sin internet** y guarda los datos **sólo en la computadora del cliente** (no usa servidores de VB).

> Dos formas de entrega:
> - **Gratis en el navegador:** se publica en la web en `vincularbusiness.com.ar/gratis` (copia en `web/public/pdv/index.html` del repo vincular-business). Al copiarlo, actualizar esa copia.
> - **Instalado (pago único):** lo instala Vincular Business en la computadora del cliente con el instalador de `dist/`. El precio no se publica.
>
> El programa detecta solo en qué modo está: desde la web muestra el aviso de la versión navegador y ofrece «Que me lo instalen»; instalado (abierto desde el archivo) no.

## Qué incluye
- **Vender**: buscador y lector de códigos, productos por unidad o por kilo, importe libre, descuento, 4 formas de pago y vuelto, ticket 58/80 mm.
- **Productos**: alta, stock y mínimo, importar/exportar planilla CSV, aumento de precios por %.
- **Caja**: apertura, ingresos y retiros, cierre con arqueo y diferencia, impresión del cierre.
- **Ventas**: historial por día, reimpresión, anulación con motivo (devuelve stock), exportación.
- **Reportes**: vendido, ticket promedio, ganancia estimada, por día, por forma de pago, más vendidos y poco stock.
- **Configuración**: datos del negocio, ticket, PIN, copias de seguridad (guardar/restaurar), responsabilidad.
- **Avisos de copia de seguridad** (amarillo a los 3 días, rojo a los 7) y copia propuesta al cerrar caja.
- **Aceptación de responsabilidad** en el primer uso (queda registrada con fecha y nombre).
- **Mejorá tu sistema**: planes, pedido de mejora por WhatsApp a VB con los datos del negocio y enlaces a la web.
- **Ayuda** dentro del programa y **manual PDF**.

## Estructura
| Carpeta | Contenido |
|---|---|
| `app/` | El programa (`index.html`, un solo archivo) e íconos |
| `instalador/` | `INSTALAR.bat` / `instalar.ps1`, `DESINSTALAR.bat` / `desinstalar.ps1` |
| `manual/` | `manual.html`, capturas y el PDF generado |
| `herramientas/` | `capturas.py` (capturas del manual) y `armar.py` (arma el instalador) |
| `dist/` | **Instalador listo**: `VB-PuntoDeVenta-v<versión>.zip` |

## Armar una versión nueva
1. Cambiar `ver:'1.0.0'` en `app/index.html` (y la versión en `instalador/instalar.ps1`).
2. `python3 herramientas/capturas.py` (si cambió la interfaz) y `python3 herramientas/armar.py`.
3. Entregar `dist/VB-PuntoDeVenta-v<versión>.zip`.

## Cómo funciona la instalación
- Copia el programa a `%LOCALAPPDATA%\VB-PuntoDeVenta\programa` (sin permisos de administrador).
- Crea accesos en el Escritorio y el menú Inicio que abren el programa como ventana propia de Edge o Chrome (`--app`) con un perfil separado en `%LOCALAPPDATA%\VB-PuntoDeVenta\datos`. Así los datos no se borran si el cliente limpia el historial de su navegador.
- Reinstalar o actualizar conserva los datos. El desinstalador sólo borra los datos si se escribe BORRAR.

## Datos y privacidad
Todo queda en IndexedDB del perfil local. El programa no hace conexiones de red (`connect-src 'none'`). Sólo abre WhatsApp o la web de VB cuando el usuario lo pide.
