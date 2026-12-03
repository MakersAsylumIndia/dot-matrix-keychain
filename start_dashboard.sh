#!/usr/bin/env bash
# Start the Dot Matrix Keychain dashboard locally (or just open it if it's already running).
# Used by the desktop launcher. The server stops by itself, and this window closes,
# once every dashboard tab is closed. Ctrl+C also stops it.
PORT=8766
URL="http://127.0.0.1:$PORT/"
cd "$(dirname "$(readlink -f "$0")")" || exit 1

if ss -ltn 2>/dev/null | grep -qE ":$PORT "; then
    echo "Dashboard already running - opening $URL"
    xdg-open "$URL" >/dev/null 2>&1 &
    sleep 2
    exit 0
fi

echo "Starting the Dot Matrix Keychain dashboard..."
echo
DM_PORT="$PORT" python3 dashboard_server.py
status=$?
if [ $status -ne 0 ]; then
    echo
    echo "The dashboard stopped with an error (code $status). Press Enter to close this window."
    read -r
fi
