import os
import socket
import threading

HOST = "127.0.0.1"
PORT = 5051


def receive(conn):
    # runs in a thread, so messages arrive even while we are typing
    while True:
        try:
            data = conn.recv(1024)
        except OSError:
            break
        if not data or data.decode() == "bye":
            print("\rClient left the chat")
            conn.close()
            os._exit(0)
        print(f"\rClient: {data.decode()}\nYou: ", end="", flush=True)


server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind((HOST, PORT))
server.listen(1)
print("Chat server waiting on port", PORT)

conn, addr = server.accept()
print("Client joined. Type bye to leave.")
threading.Thread(target=receive, args=(conn,), daemon=True).start()

while True:
    msg = input("You: ").strip()
    if msg:
        conn.sendall(msg.encode())
    if msg == "bye":
        break

conn.close()
server.close()
print("Chat ended")
