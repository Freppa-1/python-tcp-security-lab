import socket as s
import subprocess as sp
import os 
import cryptography  
import ssl
import secrets
import pathlib


s1=s.socket(s.AF_INET,s.SOCK_STREAM)
s1.setsockopt(s.SOL_SOCKET,s.SO_REUSEADDR, 1)
s1.bind(("0.0.0.0",9001))
s1.listen(1)
c,a=s1.accept()

while True:
    message = input("Server > ")
    c.sendall(message.encode())
    d=c.recv(4096).decode()
    d = d.replace("\r\n","")
    if d == "exit":
        break
    if d == "cd ..":
        os.chdir("..")
    if d == "transfer" or d == "Transfer":
        file_send()
    print(d)



    