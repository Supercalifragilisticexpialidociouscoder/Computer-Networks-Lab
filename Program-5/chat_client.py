import os
import socket
import threading

HOST = "127.0.0.1"
PORT = 5051


def receive(sock):
    # runs in a thread, so messages arrive even while we are typing
    while True:
        try:
            data = sock.recv(1024)
        except OSError:
            break
        if not data or data.decode() == "bye":
            print("\rServer left the chat")
            sock.close()
            os._exit(0)
        print(f"\rServer: {data.decode()}\nYou: ", end="", flush=True)


client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))
print("Joined the chat. Type bye to leave.")
threading.Thread(target=receive, args=(client,), daemon=True).start()

while True:
    msg = input("You: ").strip()
    if msg:
        client.sendall(msg.encode())
    if msg == "bye":
        break

client.close()
print("Chat ended")
