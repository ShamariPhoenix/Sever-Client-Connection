# Server-Client Connection

This project implements a TCP client-server file transfer application in Python using sockets.

## Features

- Client-server communication
- Three-way handshake simulation (SYN, ACK+SYN, ACK)
- File transfer from server to client
- Connection termination handshake (FIN, ACK+FIN, ACK)
- Saves received files to the client directory

## Files

- Assignment04S.py - Server program
- Assignment04C.py - Client program
- server_files/ - Files available for transfer
- client_files/ - Files received by the client

## How to Run

Start the server:

```bash
python Assignment04S.py
