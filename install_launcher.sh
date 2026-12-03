#!/usr/bin/env bash
# Install a "Dot Matrix Keychain" launcher (app menu + Desktop) for this folder. Linux only.
set -e
DIR="$(cd "$(dirname "$(readlink -f "$0")")" && pwd)"
chmod +x "$DIR/start_dashboard.sh" "$DIR/dashboard_server.py"
ENTRY="[Desktop Entry]
Type=Application
Version=1.5
Name=Dot Matrix Keychain
GenericName=Laser keychain dashboard
Comment=Design dot-matrix acrylic keychains and export laser DXF/SVG files
Exec=$DIR/start_dashboard.sh
Path=$DIR
Icon=$DIR/assets/dashboard_icon.svg
Terminal=true
Categories=Utility;
Keywords=laser;dxf;keychain;dot matrix;acrylic;
StartupNotify=false"
mkdir -p "$HOME/.local/share/applications"
printf '%s\n' "$ENTRY" > "$HOME/.local/share/applications/dot-matrix-keychain.desktop"
chmod +x "$HOME/.local/share/applications/dot-matrix-keychain.desktop"
DESK="$(xdg-user-dir DESKTOP 2>/dev/null || echo "$HOME/Desktop")"
if [ -d "$DESK" ]; then
    printf '%s\n' "$ENTRY" > "$DESK/dot-matrix-keychain.desktop"
    chmod +x "$DESK/dot-matrix-keychain.desktop"
fi
command -v update-desktop-database >/dev/null && update-desktop-database "$HOME/.local/share/applications" 2>/dev/null || true
echo "Installed. Look for \"Dot Matrix Keychain\" in your app menu or on your Desktop."
