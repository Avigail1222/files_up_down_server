
from http import client
import socket
import string
import os


def client_program():
    host = '127.0.0.1'
    port = 5001
    client_socket = socket.socket()
    client_socket.connect((host, port))
    print("hhh")
    client_socket.send("DOWNLOAD data.txt".encode())
    data = client_socket.recv(1024).decode()
    print(data)
    client_socket.close()

    print("hhh")
    with open(os.path.join("", "aaaa.txt"), "rb") as f:
            data = f.read()
            f.close()
    client_socket = socket.socket()
    client_socket.connect((host, port))
    client_socket.send(("UPLOAD z.txt ").encode() + data)

#print(__name__, __name__ == "__main__")
if __name__ == "__main__":
    client_program()

