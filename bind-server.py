import socket
import json
import subprocess
import os


HOST = "0.0.0.0"
PORT = 9001


def start_server():
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.bind((HOST, PORT))
            s.listen(1)

            print(f"Listening on {HOST}:{PORT}")

            c, address = s.accept()

            with c, c.makefile("rb") as reader:
                print(f"Connected to {address}")

                while True:
                    message = input("Server > ").strip()

                    match message:
                        case "exit":
                            break

                        case "ping":
                            request = {
                                "operation": "ping",
                                "arguments": []
                            }
                        case "cd":
                            request = {
                                "operation": "cd",
                                "arguments": [input("Enter directory: ")]
                            }

                        case "cmd":
                            request = {
                                "operation": "cmd",
                                "arguments": [input("Enter command: ")]
                            }

                        case "echo":
                            request = {
                                "operation": "echo",
                                "arguments": [input("Enter text: ")]
                            }

                        case _:
                            print("Unknown operation")
                            continue
                    

                    c.sendall(
                        (json.dumps(request) + "\n").encode()
                    )

                    data = reader.readline()

                    if not data:
                        print("Client disconnected.")
                        break

                    response = json.loads(data.decode())
                    print(response.get("result"))

    except KeyboardInterrupt:
        print("\nServer stopped.")

    except (OSError, ValueError) as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    start_server()  
          
