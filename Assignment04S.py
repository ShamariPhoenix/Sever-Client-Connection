

import socket
import threading
import time
import sys
import traceback
import os

SYN = 'SYN'
ACK = 'ACK'
ACKSYN = 'ACK+SYN'
FIN = 'FIN'
ACKFIN = 'ACK+FIN'

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SERVER_PATH = os.path.join(BASE_DIR, "server_files")


def send_again_check(c, addr, has_received, msg):
    old_time = time.time()

    while not has_received[0]:
        if time.time() - old_time >= 10:
            try:
                c.send(msg.encode())
                print(str(addr) + ' Sending again : ' + msg)
            except:
                pass
            break


def each_connection(c, addr):

    print(str(addr) + ' Connected')

    is_finishing = False
    has_received = [False]

    while True:

        try:

            msg_recv = c.recv(2048).decode()

            if not msg_recv:
                break

            has_received[0] = True

            if msg_recv == SYN:

                print(str(addr) + ' Received : ' + msg_recv)

                c.send(ACKSYN.encode())

                print(str(addr) + ' Sending : ' + ACKSYN)

            elif msg_recv.startswith(ACK) and not is_finishing:

                print(str(addr) + ' Received : ' + msg_recv)

                file_name = msg_recv[3:]

                file_path = os.path.join(SERVER_PATH, file_name)

                print("Trying to open:", file_path)

                try:

                    with open(file_path, "r") as f:
                        file_content = f.read()

                    print(str(addr) + ' File contents read')

                except Exception as e:

                    print("FILE ERROR:", e)

                    file_content = "ERROR: FILE NOT FOUND"

                c.send(file_content.encode())

                print(str(addr) + ' Sending : ' + file_content)

                has_received[0] = False

                threading.Thread(
                    target=send_again_check,
                    args=(c, addr, has_received, file_content),
                    daemon=True
                ).start()

            elif msg_recv == FIN:

                print(str(addr) + ' Received : ' + FIN)

                c.send(ACKFIN.encode())

                print(str(addr) + ' Sending : ' + ACKFIN)

                is_finishing = True

            elif msg_recv == ACK and is_finishing:

                break

        except Exception as e:

            print("SERVER ERROR:", e)

            break

    c.close()

    print(str(addr) + ' Connection closed')


def background_job():
    time.sleep(5)


def show_threads():

    threading.Thread(
        target=background_job,
        name="BusyWorker"
    ).start()

    time.sleep(0.1)

    current_frames = sys._current_frames()

    print("Deep thread inspection:")

    for thread in threading.enumerate():

        print(f"\n--- Thread: {thread.name} (ID: {thread.ident}) ---")

        thread_frame = current_frames.get(thread.ident)

        if thread_frame:

            extracted_lines = traceback.format_stack(thread_frame)

            print("".join(extracted_lines).strip())

        else:

            print("Could not retrieve stack frame for this thread.")


def main():

    print("Current working directory:", os.getcwd())

    s = socket.socket()

    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    print("Socket successfully created")

    port = 50000

    s.bind(('', port))

    print("socket binded to %s" % port)

    s.listen(5)

    print("socket is listening")

    # Requirement #8
    show_threads()

    print("Waiting for client...")

    while True:

        c, addr = s.accept()

        threading.Thread(
            target=each_connection,
            args=(c, addr),
            daemon=True
        ).start()


if __name__ == "__main__":
    main()