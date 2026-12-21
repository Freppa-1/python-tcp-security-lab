import socket
import json
import os
import subprocess
from datetime import datetime

HOST = "10.186.0.32"  # Server Address
PORT = 9001


def handle_request(request):
    if not isinstance(request, dict):
        return {
            "status": "error",
            "result": "Invalid request format"
        }

    operation = request.get("operation")
    arguments = request.get("arguments", [])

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


def connect():
    print(f"[{datetime.now().strftime('%H:%M:%S')}] Attempting to connect to {HOST}:{PORT}...")
    
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            # Set timeout for connection attempt (5 seconds)
            s.settimeout(5.0)
            
            print(f"[{datetime.now().strftime('%H:%M:%S')}] Connecting...")
            s.connect((HOST, PORT))
            print(f"[{datetime.now().strftime('%H:%M:%S')}] ✓ Connected to {HOST}:{PORT}")

            with s.makefile("rb") as reader:
                for line in reader:
                    try:
                        request = json.loads(line.decode())
                        print(f"[{datetime.now().strftime('%H:%M:%S')}] Received request: {request}")
                        response = handle_request(request)
                        print(f"[{datetime.now().strftime('%H:%M:%S')}] Sending response: {response}")

                    except (ValueError, UnicodeError) as e:
                        response = {
                            "status": "error",
                            "result": f"JSON parsing error: {str(e)}"
                        }

                        s.sendall(
                            (json.dumps(response) + "\n").encode()
                        )

            print(f"[{datetime.now().strftime('%H:%M:%S')}] Server disconnected.")

    except socket.timeout:
        print("\n[ERROR] ✗ Connection timed out after 5 seconds")
        print("Possible causes:")
        print("  - Server is not running")
        print("  - Firewall blocking the connection")
        print(f"  - Server listening on different address/port (expected {HOST}:{PORT})")
    except OSError as e:
        error_msg = str(e)
        if "Connection refused" in error_msg:
            print("\n[ERROR] ✗ Connection refused")
            print("The server is not running or port is blocked.")
        elif "Address already in use" in error_msg:
            print(f"\n[ERROR] ✗ Could not bind to {HOST}:{PORT}")
            print("This port might be used by another client.")
        else:
            print(f"\n[ERROR] ✗ Connection failed: {e}")
    except KeyboardInterrupt:
        print("\n[INFO] Client stopped by user.")


if __name__ == "__main__":
    connect()

