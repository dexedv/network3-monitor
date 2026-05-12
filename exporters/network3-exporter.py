#!/usr/bin/env python3
"""
Network3 Edge Node Local Exporter
==================================
Checks whether the Network3 desktop app is running (process + ports).
Network3 does NOT expose meaningful local data — earnings/points are
only visible at https://network3.io.

Exposes:
- network3_process_running     gauge (1=running, 0=not)
- network3_process_count       gauge (number of network3.exe instances)
- network3_port_8080_listening gauge
- network3_port_8081_listening gauge

Start:   py network3-exporter.py
Metrics: http://localhost:9657/metrics
"""

import http.server
import socketserver
import socket
import subprocess
import sys

LISTEN_PORT = 9657
LISTEN_HOST = "0.0.0.0"


def count_process(name="network3.exe"):
    try:
        out = subprocess.check_output(
            ["tasklist", "/FI", f"IMAGENAME eq {name}", "/NH"],
            text=True, stderr=subprocess.DEVNULL, timeout=5,
        )
        return sum(1 for line in out.splitlines() if name.lower() in line.lower())
    except Exception:
        return 0


def port_listening(port, host="127.0.0.1"):
    for addr in (host, "::1"):
        try:
            family = socket.AF_INET6 if ":" in addr else socket.AF_INET
            with socket.socket(family, socket.SOCK_STREAM) as s:
                s.settimeout(0.5)
                if s.connect_ex((addr, port)) == 0:
                    return 1
        except Exception:
            pass
    return 0


def render():
    n = count_process("network3.exe")
    p8080 = port_listening(8080)
    p8081 = port_listening(8081)
    lines = [
        "# HELP network3_process_running Whether at least one network3.exe is running (1=yes, 0=no)",
        "# TYPE network3_process_running gauge",
        f"network3_process_running {1 if n > 0 else 0}",
        "# HELP network3_process_count Number of network3.exe processes",
        "# TYPE network3_process_count gauge",
        f"network3_process_count {n}",
        "# HELP network3_port_8080_listening Whether port 8080 is listening (Network3 main port)",
        "# TYPE network3_port_8080_listening gauge",
        f"network3_port_8080_listening {p8080}",
        "# HELP network3_port_8081_listening Whether port 8081 is listening",
        "# TYPE network3_port_8081_listening gauge",
        f"network3_port_8081_listening {p8081}",
        "",
    ]
    return "\n".join(lines)


class Handler(http.server.BaseHTTPRequestHandler):
    def log_message(self, fmt, *args):
        pass

    def do_GET(self):
        if self.path == "/metrics":
            body = render().encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/plain; version=0.0.4; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        self.send_response(404)
        self.end_headers()


class ThreadingServer(socketserver.ThreadingMixIn, http.server.HTTPServer):
    daemon_threads = True
    allow_reuse_address = True


def main():
    print(f"Network3 Exporter — http://localhost:{LISTEN_PORT}/metrics")
    try:
        with ThreadingServer((LISTEN_HOST, LISTEN_PORT), Handler) as httpd:
            httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")
    except OSError as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
