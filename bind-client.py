import socket
import json
import os
import subprocess

<<<<<<< Updated upstream
HOST = "" #Server Address
=======
HOST = "10.186.0.51"
>>>>>>> Stashed changes
PORT = 9001
CONNECT_TIMEOUT = 5.0
MAX_LINE = 1024 * 1024  # 1 MiB safety cap


def log(msg):
    print(f"[{datetime.now().strftime('%H:%M:%S')}] {msg}", flush=True)


def handle_request(request):
    if not isinstance(request, dict):
<<<<<<< Updated upstream
        return {
            "status": "error",
            "result": "Invalid request"
        }
=======
        return {"status": "error", "result": "Invalid request format"}
>>>>>>> Stashed changes

    operation = request.get("operation")
    arguments = request.get("arguments", [])

<<<<<<< Updated upstream
    match operation:
        
        case "cd":
            if isinstance(arguments, list) and len(arguments) == 1:
                try:
                    current_dir = os.getcwd()
                    os.chdir(arguments[0])
                    
                    return {
                        "status": "success",
                        "result": f"Changed directory from {current_dir} to {os.getcwd()}"
                    }
                except Exception as e:
                    return {
                        "status": "error",
                        "result": str(e)
                    }
        case "cmd":
            if isinstance(arguments, list) and len(arguments) == 1:
                try:
                    result = subprocess.run(
                        arguments[0], shell=True, capture_output=True, text=True
                    )
                    return {
                        "status": "success",
                        "result": result.stdout if result.returncode == 0 else result.stderr
                    }
                except Exception as e:
                    return {
                        "status": "error",
                        "result": str(e)
                    }  
    return {
        "status": "error",
        "result": "Unknown operation or invalid arguments"
    }
=======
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
>>>>>>> Stashed changes

def connect():
<<<<<<< Updated upstream
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.connect((HOST, PORT))
            print(f"Connected to {HOST}:{PORT}")
=======
    log(f"Attempting to connect to {HOST}:{PORT}...")
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(CONNECT_TIMEOUT)
            log("Connecting...")
            s.connect((HOST, PORT))
            log(f"✓ Connected to {HOST}:{PORT}")

            # Reset timeout: we don't want long-running commands to time out.
            s.settimeout(None)
>>>>>>> Stashed changes

            with s.makefile("rb") as reader:
                while True:
                    try:
<<<<<<< Updated upstream
                        request = json.loads(line.decode())
                        print(f"Received request: {request}")
                        response = handle_request(request)
                        print(f"Sending response: {response}")
=======
                        line = read_line(reader)
                    except ValueError as e:
                        log(f"✗ {e}")
                        break
>>>>>>> Stashed changes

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
<<<<<<< Updated upstream
                            "result": str(e)
                        }

                    s.sendall(
                        (json.dumps(response) + "\n").encode()
                    )

            print("Server disconnected.")

=======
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
>>>>>>> Stashed changes
    except KeyboardInterrupt:
        print("\nClient stopped.")

    except OSError as e:
        print(f"Connection failed: {e}")


if __name__ == "__main__":
<<<<<<< Updated upstream
    connect()
=======
    connect()
>>>>>>> Stashed changes
