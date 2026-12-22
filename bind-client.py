import socket
import json
import os
import subprocess
from datetime import datetime

HOST = "10.186.0.51"
PORT = 9001
CONNECT_TIMEOUT = 5.0
MAX_LINE = 1024 * 1024  # 1 MiB safety cap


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


def connect():
    log(f"Attempting to connect to {HOST}:{PORT}...")
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(CONNECT_TIMEOUT)
            log("Connecting...")
            s.connect((HOST, PORT))
            log(f"✓ Connected to {HOST}:{PORT}")

            # Reset timeout: we don't want long-running commands to time out.
            s.settimeout(None)

            with s.makefile("rb") as reader:
                while True:
                    try:
                        line = read_line(reader)
                    except ValueError as e:
                        log(f"✗ {e}")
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
                        log(f"✗ Failed to send response: {e}")
                        break

    except socket.timeout:
        print("\n[ERROR] ✗ Connection timed out after "
              f"{CONNECT_TIMEOUT} seconds")
        print("Possible causes:")
        print("  - Server is not running")
        print("  - Firewall blocking the connection")
        print(f"  - Server listening on different address/port (expected {HOST}:{PORT})")
    except OSError as e:
        error_msg = str(e)
        if "Connection refused" in error_msg:
            print("\n[ERROR] ✗ Connection refused")
            print("The server is not running or port is blocked.")
        else:
            print(f"\n[ERROR] ✗ Connection failed: {e}")
    except KeyboardInterrupt:
        print("\n[INFO] Client stopped by user.")


if __name__ == "__main__":
    connect()