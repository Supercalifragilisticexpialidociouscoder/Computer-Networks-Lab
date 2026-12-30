import socket

HOST = "127.0.0.1"
PORT = 5050

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind((HOST, PORT))
server.listen(5)
print("Echo server started on port", PORT)

try:
    # keep running: serve one client after another
    while True:
        conn, addr = server.accept()
        print("Client connected from port", addr[1])
        count = 0
        while True:
            data = conn.recv(1024)
            if not data:            # client closed the connection
                break
            count += 1
            print(f"  [{count}] {data.decode()}")
            conn.sendall(data)      # send the same bytes back
        conn.close()
        print("Client left,", count, "messages echoed")
except KeyboardInterrupt:
    print("\nEcho server stopped")
finally:
    server.close()
