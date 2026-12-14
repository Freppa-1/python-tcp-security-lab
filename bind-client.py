import socket
import json
import os
import subprocess

HOST = "" #Server Address
PORT = 9001


def handle_request(request):
    if not isinstance(request, dict):
        return {
            "status": "error",
            "result": "Invalid request"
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
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.connect((HOST, PORT))
            print(f"Connected to {HOST}:{PORT}")

            with s.makefile("rb") as reader:
                for line in reader:
                    try:
                        request = json.loads(line.decode())
                        print(f"Received request: {request}")
                        response = handle_request(request)
                        print(f"Sending response: {response}")

                    except (ValueError, UnicodeError) as e:
                        response = {
                            "status": "error",
                            "result": str(e)
                        }

                    s.sendall(
                        (json.dumps(response) + "\n").encode()
                    )

            print("Server disconnected.")

    except KeyboardInterrupt:
        print("\nClient stopped.")

    except OSError as e:
        print(f"Connection failed: {e}")


if __name__ == "__main__":
    connect()
