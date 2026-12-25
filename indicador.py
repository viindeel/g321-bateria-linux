#!/usr/bin/env python3
"""Muestra en la barra de Cinnamon la bateria de ratones Logitech y de los cascos G321."""
import glob, threading
import gi
gi.require_version('Gtk', '3.0')
gi.require_version('XApp', '1.0')
from gi.repository import GLib, Gtk, XApp
from g321 import bateria

def leer(ruta):
    try:
        return open(ruta).read().strip()
    except OSError:
        return ''

def ratones():
    """Ratones Logitech con bateria que ya expone el kernel: {ruta: (nombre, %)}."""
    res = {}
    for p in glob.glob('/sys/class/power_supply/hidpp_battery_*'):
        c = leer(p + '/capacity')
        if leer(p + '/online') != '0' and c.isdigit():
            res[p] = (leer(p + '/model_name') or 'Logitech', int(c))
    return res

def crear(nombre, titulo, icono):
    i = XApp.StatusIcon()
    i.set_name(nombre)
    i.set_icon_name(icono)
    i.titulo = titulo
    menu = Gtk.Menu()
    for texto, accion in (('Actualizar', lambda *_: actualizar()),
                          ('Salir', lambda *_: Gtk.main_quit())):
        m = Gtk.MenuItem(label=texto)
        m.connect('activate', accion)
        menu.append(m)
    menu.show_all()
    i.set_secondary_menu(menu)
    return i

def pintar(icono, valor):
    icono.set_visible(valor is not None)
    if valor is not None:
        icono.set_label(f'{valor}%')
        icono.set_tooltip_text(f'{icono.titulo}: {valor}%')

iconos = {}

def refrescar(mice, cascos):
    for ruta, (nombre, valor) in mice.items():
        if ruta not in iconos:
            iconos[ruta] = crear('bateria-' + ruta[-1], nombre, 'input-mouse-symbolic')
        pintar(iconos[ruta], valor)
    for ruta, icono in iconos.items():
        if ruta not in mice:
            pintar(icono, None)
    pintar(i_cascos, cascos)

ocupado = threading.Lock()

def consultar():
    try:
        GLib.idle_add(refrescar, ratones(), bateria())
    finally:
        ocupado.release()

def actualizar():
    if ocupado.acquire(blocking=False):
        threading.Thread(target=consultar, daemon=True).start()
    return True

i_cascos = crear('bateria-cascos', 'G321', 'audio-headphones-symbolic')
i_cascos.set_visible(False)
actualizar()
GLib.timeout_add_seconds(15, actualizar)
Gtk.main()
