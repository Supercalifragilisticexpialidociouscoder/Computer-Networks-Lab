import socket
import time

HOST = "127.0.0.1"
PORT = 5050

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))
print("Connected to echo server (type quit to stop)")

while True:
    text = input("Send: ").strip()
    if text == "":
        continue                    # nothing to send
    if text.lower() == "quit":
        break
    start = time.time()
    client.sendall(text.encode())
    reply = client.recv(1024).decode()
    ms = (time.time() - start) * 1000
    print(f"Echo: {reply}  ({ms:.2f} ms)")

client.close()
print("Connection closed")
