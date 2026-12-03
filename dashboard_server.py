#!/usr/bin/env python3
"""Local server for the Dot Matrix Keychain dashboard.

Serves this folder on 127.0.0.1 and stops by itself once every dashboard tab is closed,
so the launcher's terminal window closes cleanly.
Each open tab POSTs /__alive every 10 s and sends /__bye when it closes or reloads.
"""
import functools
import http.server
import os
import sys
import threading
import time
import webbrowser

PORT = int(os.environ.get("DM_PORT", "8766"))
BYE_GRACE = 4        # seconds to wait after a tab closes (a reload reconnects within this)
STALE_AFTER = 90     # a tab that stops pinging for this long counts as closed (hidden tabs ping slowly)
NO_CLIENT_LIMIT = 300  # stop if no tab ever connects within 5 minutes

clients = {}          # id -> last ping time
lock = threading.Lock()
state = {"ever": False, "last_bye": None, "started": time.time()}


class Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass  # keep the terminal quiet

    def _client_id(self):
        q = self.path.split("?", 1)[1] if "?" in self.path else ""
        for part in q.split("&"):
            if part.startswith("id="):
                return part[3:][:40]
        return None

    def do_POST(self):
        path = self.path.split("?", 1)[0]
        cid = self._client_id()
        if path in ("/__alive", "/__bye") and cid:
            with lock:
                if path == "/__alive":
                    if cid not in clients:
                        print(f"Dashboard tab connected ({len(clients) + 1} open)", flush=True)
                    clients[cid] = time.time()
                    state["ever"] = True
                else:
                    clients.pop(cid, None)
                    state["last_bye"] = time.time()
            self.send_response(204)
            self.end_headers()
            return
        self.send_error(404)


def watchdog(server):
    while True:
        time.sleep(1)
        now = time.time()
        with lock:
            for cid, t in list(clients.items()):
                if now - t > STALE_AFTER:
                    clients.pop(cid, None)
            alive = len(clients)
            ever, last_bye = state["ever"], state["last_bye"]
        if alive:
            continue
        if ever and (last_bye is None or now - last_bye > BYE_GRACE):
            print("All dashboard tabs closed - stopping.", flush=True)
            break
        if not ever and now - state["started"] > NO_CLIENT_LIMIT:
            print("No dashboard tab connected within 5 minutes - stopping.", flush=True)
            break
    server.shutdown()


def main():
    root = os.path.dirname(os.path.abspath(__file__))
    handler = functools.partial(Handler, directory=root)
    try:
        server = http.server.ThreadingHTTPServer(("127.0.0.1", PORT), handler)
    except OSError as e:
        print(f"Couldn't start on port {PORT}: {e}", flush=True)
        return 1
    url = f"http://127.0.0.1:{PORT}/"
    print(f"Dot Matrix Keychain dashboard running at {url}", flush=True)
    print("This window closes by itself when you close the dashboard tab (or press Ctrl+C).", flush=True)
    threading.Thread(target=watchdog, args=(server,), daemon=True).start()
    if "--no-browser" not in sys.argv:
        threading.Timer(0.8, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    server.server_close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
