#!/bin/sh
set -e
cd "$(dirname "$0")"
D="$HOME/.local/share/bateria-perifericos"
mkdir -p "$D" "$HOME/.config/autostart"
cp g321.py indicador.py "$D/"
cat > "$HOME/.config/autostart/bateria-perifericos.desktop" <<FIN
[Desktop Entry]
Type=Application
Name=Batería de ratón y cascos
Exec=/usr/bin/python3 "$D/indicador.py"
Icon=battery
X-GNOME-Autostart-Delay=5
FIN
echo "Instalado. Arrancará en el próximo inicio de sesión, o ejecútalo ya:"
echo "  python3 $D/indicador.py &"
echo
echo "Si los cascos no aparecen, da permiso sobre el receptor y vuelve a conectarlo:"
echo "  sudo cp 70-g321.rules /etc/udev/rules.d/ && sudo udevadm control --reload-rules && sudo udevadm trigger"
