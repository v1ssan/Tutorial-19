"""
Threaded Echo Server

The previous server could only handle one client at a time.

Now we will use THREADS so multiple clients can connect to the server simultaneously.

Steps:

1 Complete the  function:

       handle_client(conn, addr)

   This function should:
   - print when a client connects
   - repeatedly receive data
   - echo the data back to the client
   - exit when the client disconnects
   - close the connection

3 Create the server socket:
   - bind to 127.0.0.1 on port 5000
   - start listening

4 In the main server loop:

   - accept new client connections
   - create a new thread for each client
   - the thread should run handle_client()

5 Start the thread


"""

import socket
import threading

HOST = "127.0.0.1"
PORT = 5000


def handle_client(conn, addr):
    # TODO
    pass


# TODO:
# create socket
# bind
# listen

while True:
    # TODO:
    # accept connection
    # create thread
    # start thread
    pass