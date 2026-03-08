'''
Blocking Echo Server

In the previous lesson we implemented a simple echo server.

An echo server sends back whatever message the client sends.

This version is BLOCKING: it can only handle ONE client at a time.

Take a look at the code, you will need to modify it in the next exercise!
'''

import socket

HOST = '127.0.0.1'
PORT = 5000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind((HOST, PORT))
server.listen()

print(f"Server listening on {HOST}:{PORT}")

while True:
    conn, addr = server.accept()
    print("Client connected:", addr)

    data = conn.recv(1024)

    if not data:
        conn.close()
        continue
        
    conn.sendall(data)

    conn.close()
    print("Client disconnected")