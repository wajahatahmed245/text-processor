import contextlib
import os
import socket
import sys
import threading
import webbrowser
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler


def find_free_port(preferred: int = 8000, max_tries: int = 20) -> int:
    port = preferred
    for _ in range(max_tries):
        with contextlib.closing(socket.socket(socket.AF_INET, socket.SOCK_STREAM)) as s:
            try:
                s.bind(("127.0.0.1", port))
                return port
            except OSError:
                port += 1
    raise RuntimeError("Could not find a free port")


def run_server(directory: str, port: int) -> ThreadingHTTPServer:
    os.chdir(directory)
    handler = SimpleHTTPRequestHandler
    httpd = ThreadingHTTPServer(("127.0.0.1", port), handler)
    return httpd


def main() -> None:
    project_dir = os.path.dirname(os.path.abspath(__file__))
    port = find_free_port(8000)
    httpd = run_server(project_dir, port)

    url = f"http://127.0.0.1:{port}/index.html"
    print(f"Serving {project_dir} at {url}")

    # Open browser on a separate thread to avoid blocking
    threading.Timer(0.5, lambda: webbrowser.open(url)).start()

    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down...")
    finally:
        httpd.server_close()


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)


