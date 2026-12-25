# Batería de los Logitech G321 LIGHTSPEED en Linux

*Battery level of the Logitech G321 LIGHTSPEED headset (046d:0b39) on Linux, shown in the taskbar next to your Logitech mouse.*

![Indicador en la barra](img/barra.png)

## Qué hace
- Muestra el % de los cascos G321 y de los ratones Logitech en la barra de tareas.
- Oculta el icono cuando el dispositivo no está disponible.
- Se actualiza cada 15 segundos.

## Probado en
Linux Mint con Cinnamon (X11), unos G321 y un MX Master 4 por Bluetooth. No se ha probado en otros equipos ni escritorios.

## Requisitos
Python 3, PyGObject, GTK 3 y XApp (`gir1.2-xapp-1.0`, incluido en Linux Mint).

## Instalación
```sh
./install.sh
```

Para leer solo los cascos desde la terminal: `python3 g321.py` (imprime `None` si no responden).

## Cómo funciona
- **Ratón:** el kernel ya publica su batería en `/sys/class/power_supply/hidpp_battery_*`.
- **Cascos:** se envía al receptor el *feature report* `24 2B 00` (67 bytes) y se lee el informe `27 2B 00 0B …`; el byte 14 es el porcentaje.

No indica si el dispositivo está cargando.

## Créditos
El protocolo del G321 no es mío:
- [g321-studio](https://github.com/gleyssonsc/g321-studio), de gleyssonsc (MIT).
- [BatteryHub](https://github.com/ferloom/Wireless-Device-Battery-Monitor/pull/107), aportación de Bacurovisk.

Proyecto no oficial, sin relación con Logitech.
