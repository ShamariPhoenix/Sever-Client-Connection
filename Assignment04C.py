

import socket
import os

SYN = 'SYN'
ACK = 'ACK'
ACKSYN = 'ACK+SYN'
FIN = 'FIN'
ACKFIN = 'ACK+FIN'

CLIENT_PATH = "client_files/"


def get_from_server(server_addr, server_port, file_name, client_path):

    s = socket.socket()

    s.connect((server_addr, server_port))

    print("Connected")

    s.send(SYN.encode())

    print("Sending : " + SYN)

    msg_recv = s.recv(2048).decode()

    print("Received : " + msg_recv)

    if msg_recv != ACKSYN:

        print("Handshake failed")

        s.close()

        return

    s.send((ACK + file_name).encode())

    print("Sending : " + ACK + file_name)

    msg_recv = s.recv(2048).decode()

    print("Received : " + msg_recv)

    os.makedirs(client_path, exist_ok=True)

    with open(os.path.join(client_path, file_name), "w") as f:
        f.write(msg_recv)

    print("Write to file : " + msg_recv)

    s.send(FIN.encode())

    print("Sending : " + FIN)

    msg_recv = s.recv(2048).decode()

    print("Received : " + msg_recv)

    if msg_recv == ACKFIN:

        s.send(ACK.encode())

        print("Sending : " + ACK)

    s.close()


def main():

    get_from_server(
        "127.0.0.1",
        50000,
        "file1.txt",
        CLIENT_PATH
    )


if __name__ == "__main__":
    main()