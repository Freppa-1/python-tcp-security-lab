import argparse
import json
import os
import platform
import socket
import subprocess
import sys
from datetime import datetime

__version__ = "1.0.0"

HOST = "10.186.0.51"
PORT = 9001
CONNECT_TIMEOUT = 5.0
MAX_LINE = 1024 * 1024  # 1 MiB safety cap
MIN_PYTHON = (3, 14)


def check_environment():
    """Verify the runtime environment; exit with a clear message and non-zero
    exit code instead of crashing later."""
    if sys.version_info < MIN_PYTHON:
        sys.exit(
            f"[ERROR] Kräver Python {MIN_PYTHON[0]}.{MIN_PYTHON[1]}+, "
            f"kör {platform.python_version()}."
        )


def log(msg):
    print(f"[{datetime.now().strftime('%H:%M:%S')}] {msg}", flush=True)


def handle_request(request):
    if not isinstance(request, dict):
        return {"status": "error", "result": "Invalid request format"}

    operation = request.get("operation")
    arguments = request.get("arguments", [])

    if not isinstance(arguments, list):
        return {"status": "error", "result": "arguments must be a list"}

    if operation == "cd":
        if len(arguments) != 1:
            return {"status": "error", "result": "cd requires exactly one argument"}
        try:
            current_dir = os.getcwd()
            os.chdir(arguments[0])
            return {
                "status": "success",
                "result": f"Changed directory from {current_dir} to {os.getcwd()}",
            }
        except Exception as e:
            return {"status": "error", "result": str(e)}

    if operation == "cmd":
        if len(arguments) != 1:
            return {"status": "error", "result": "cmd requires exactly one argument"}
        try:
            result = subprocess.run(
                arguments[0], shell=True, capture_output=True, text=True
            )
            parts = []
            if result.stdout:
                parts.append(result.stdout.rstrip())
            if result.stderr:
                parts.append(f"[stderr] {result.stderr.rstrip()}")
            return {
                "status": "success" if result.returncode == 0 else "error",
                "result": "\n".join(parts) or f"(exit code {result.returncode})",
            }
        except Exception as e:
            return {"status": "error", "result": str(e)}

    return {"status": "error", "result": f"Unknown operation: {operation!r}"}


def read_line(reader):
    """Read a newline-terminated line with a size cap."""
    line = reader.readline(MAX_LINE + 1)
    if len(line) > MAX_LINE:
        raise ValueError("Message too large")
    return line


def connect(host, port):
    log(f"Attempting to connect to {host}:{port}...")
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(CONNECT_TIMEOUT)
            log("Connecting...")
            s.connect((host, port))
            log(f"Connected to {host}:{port}")

            # Reset timeout: we don't want long-running commands to time out.
            s.settimeout(None)

            with s.makefile("rb") as reader:
                while True:
                    try:
                        line = read_line(reader)
                    except ValueError as e:
                        log(f"{e}")
                        break

                    if not line:
                        log("Server disconnected.")
                        break

                    try:
                        request = json.loads(line.decode("utf-8"))
                        log(f"Received request: {request}")
                        response = handle_request(request)
                    except (ValueError, UnicodeError) as e:
                        response = {
                            "status": "error",
                            "result": f"JSON parsing error: {e}",
                        }

                    log(f"Sending response: {response}")
                    try:
                        s.sendall((json.dumps(response) + "\n").encode("utf-8"))
                    except OSError as e:
                        log(f"Failed to send response: {e}")
                        break
        return 0

    except socket.timeout:
        print(f"\n[ERROR] Connection timed out after {CONNECT_TIMEOUT} seconds")
        print("Possible causes:")
        print("  - Server is not running")
        print("  - Firewall blocking the connection")
        print(f"  - Server listening on a different address/port (expected {host}:{port})")
        return 1
    except OSError as e:
        if "Connection refused" in str(e):
            print("\n[ERROR] Connection refused")
            print("The server is not running or the port is blocked.")
        else:
            print(f"\n[ERROR] Connection failed: {e}")
        return 1
    except KeyboardInterrupt:
        print("\n[INFO] Client stopped by user.")
        return 0


def build_parser():
    parser = argparse.ArgumentParser(
        prog="bind-client",
        description="Educational TCP lab client. Connects to the lab server and "
                    "executes predefined operations (cd, cmd) in an authorized lab.",
    )
    parser.add_argument("--version", "-v", action="version",
                        version=f"%(prog)s {__version__}")
    parser.add_argument("--host", default=os.environ.get("LAB_HOST", HOST),
                        help=f"Server address (default: {HOST} or $LAB_HOST).")
    parser.add_argument("--port", type=int, default=int(os.environ.get("LAB_PORT", PORT)),
                        help=f"Server port (default: {PORT} or $LAB_PORT).")
    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    check_environment()
    return connect(args.host, args.port)


if __name__ == "__main__":
    sys.exit(main())
