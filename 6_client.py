"""
Simple Client
(Already implemented and can be readily used!)
"""

import socket

HOST = "127.0.0.1"
PORT = 5000

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect((HOST, PORT))

print("Connected to server")
print("Type messages or type 'quit' to exit.")

while True:
    message = input("> ")

    if message.lower() == "quit":
        break

    client.sendall(message.encode())

    data = client.recv(1024)

    print("Echo:", data.decode())

client.close()
print("Disconnected")