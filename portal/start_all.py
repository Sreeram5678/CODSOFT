"""Unified launcher for the CODSOFT Jury Demo Suite.

Starts:
- Portfolio Hub: http://localhost:8080
- Hybrid NLP Chatbot: http://localhost:8081
- Tic-Tac-Toe AI Engine: http://localhost:8082
- Hybrid Recommender: http://localhost:8083
"""

import http.server
import os
import signal
import socketserver
import subprocess
import sys
import threading
import time
import webbrowser

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PORTAL_DIR = os.path.join(ROOT_DIR, "portal")


def serve_portal(port: int = 8080) -> None:
    os.chdir(PORTAL_DIR)
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(("", port), http.server.SimpleHTTPRequestHandler) as httpd:
        httpd.serve_forever()


def main() -> None:
    python_exe = sys.executable
    procs = []

    print("=" * 64)
    print("CODSOFT Jury Demo Suite — Starting All Services")
    print("=" * 64)

    # 1. Chatbot (8081)
    procs.append(
        subprocess.Popen(
            [python_exe, "server.py", "8081"],
            cwd=os.path.join(ROOT_DIR, "chatbot-with-rule-based-responses"),
        )
    )

    # 2. Tic-Tac-Toe AI (8082)
    procs.append(
        subprocess.Popen(
            [python_exe, "-m", "uvicorn", "backend.main:app", "--host", "127.0.0.1", "--port", "8082"],
            cwd=os.path.join(ROOT_DIR, "tic-tac-toe-ai"),
        )
    )

    # 3. Hybrid Recommender (8083)
    procs.append(
        subprocess.Popen(
            [python_exe, "-m", "uvicorn", "backend.main:app", "--host", "127.0.0.1", "--port", "8083"],
            cwd=os.path.join(ROOT_DIR, "recommendation-system"),
        )
    )

    # 4. Portfolio Hub (8080)
    t = threading.Thread(target=serve_portal, args=(8080,), daemon=True)
    t.start()

    time.sleep(1.5)
    print("\nReady! Open: http://localhost:8080")
    print("  - Chatbot:     http://localhost:8081")
    print("  - Tic-Tac-Toe: http://localhost:8082")
    print("  - Recommender: http://localhost:8083")
    print("\nPress Ctrl+C to stop all services.\n")

    try:
        webbrowser.open("http://localhost:8080")
    except Exception:
        pass

    def shutdown(signum=None, frame=None):
        print("\nShutting down all demo services...")
        for p in procs:
            p.terminate()
        for p in procs:
            try:
                p.wait(timeout=3)
            except subprocess.TimeoutExpired:
                p.kill()
        sys.exit(0)

    signal.signal(signal.SIGINT, shutdown)
    signal.signal(signal.SIGTERM, shutdown)

    while True:
        time.sleep(1)


if __name__ == "__main__":
    main()
